# Transcribes the talk locally: NeMo Parakeet TDT 0.6B v2 for word timings, Whisper large-v3-turbo for a text
# cross-check, both through sherpa-onnx. The audio is split at quiet points into chunks of at most 25 s.
# usage: python3 -I tools/transcribe.py <mono16k.wav> <models dir> <out prefix>
import sys, json, numpy as np, soundfile as sf, sherpa_onnx as so

wav, models, out = sys.argv[1:4]
x, sr = sf.read(wav, dtype='float32')
assert sr == 16000
hop = sr // 100  # 10 ms
rms = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(hop * 3) / (hop * 3), 'same'))[::hop] + 1e-7)

# chunk boundaries: the quietest 10 ms in the last 6 s before each 25 s limit
cuts, t = [0], 0
n = len(rms)
while n - t > 2500:
    a, b = t + 1900, t + 2500
    t = a + int(np.argmin(np.convolve(rms[a:b], np.ones(15) / 15, 'same')))
    cuts.append(t)
cuts.append(n)

def para():
    d = f'{models}/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8'
    return so.OfflineRecognizer.from_transducer(encoder=f'{d}/encoder.int8.onnx', decoder=f'{d}/decoder.int8.onnx',
        joiner=f'{d}/joiner.int8.onnx', tokens=f'{d}/tokens.txt', model_type='nemo_transducer', num_threads=4)
def whis():
    d = f'{models}/sherpa-onnx-whisper-turbo'
    return so.OfflineRecognizer.from_whisper(encoder=f'{d}/turbo-encoder.int8.onnx', decoder=f'{d}/turbo-decoder.int8.onnx',
        tokens=f'{d}/turbo-tokens.txt', language='en', task='transcribe', num_threads=4)

words, chunks = [], []
P, Wh = para(), whis()
for a, b in zip(cuts[:-1], cuts[1:]):
    seg = x[a * hop:b * hop]
    t0 = a / 100
    s = P.create_stream(); s.accept_waveform(sr, seg); P.decode_stream(s); r = s.result
    # tokens -> words: a token starting with a space (SentencePiece '▁' decoded to ' ') begins a new word
    cur = None
    for tok, ts in zip(r.tokens, r.timestamps):
        if tok.startswith(' ') or cur is None:
            if cur: words.append(cur)
            cur = {'w': tok.strip(), 'start': round(t0 + ts, 3)}
        else:
            cur['w'] += tok
    if cur: words.append(cur)
    s2 = Wh.create_stream(); s2.accept_waveform(sr, seg); Wh.decode_stream(s2)
    chunks.append({'start': t0, 'end': b / 100, 'parakeet': r.text.strip(), 'whisper': s2.result.text.strip()})
    print(f'[{t0:6.2f}-{b/100:6.2f}]\n  P: {r.text.strip()}\n  W: {s2.result.text.strip()}', flush=True)

# word end = next word's start, capped by the speech offset (level falls 18 dB under the word's peak)
for i, w in enumerate(words):
    nxt = words[i + 1]['start'] if i + 1 < len(words) else w['start'] + 1.0
    a, b = int(w['start'] * 100), int(nxt * 100)
    seg = rms[a:b]
    if len(seg) > 0:
        pk = seg.max(); above = np.where(seg > pk - 18)[0]
        w['end'] = round(min(nxt, (a + above[-1] + 2) / 100), 3)
    else:
        w['end'] = round(nxt, 3)
json.dump(words, open(f'{out}.words.json', 'w'), indent=0)
json.dump(chunks, open(f'{out}.segments.json', 'w'), indent=1)
print(len(words), 'words')
