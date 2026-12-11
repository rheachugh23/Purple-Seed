import sys, json, numpy as np, soundfile as sf, sherpa_onnx as s
d, inp, out = sys.argv[1:4]
rec = s.OfflineRecognizer.from_transducer(encoder=f"{d}/encoder.int8.onnx", decoder=f"{d}/decoder.int8.onnx",
    joiner=f"{d}/joiner.int8.onnx", tokens=f"{d}/tokens.txt", model_type="nemo_transducer", num_threads=4)
x, sr = sf.read(inp, dtype="float32")
st = rec.create_stream(); st.accept_waveform(sr, x); rec.decode_stream(st)
r = st.result
print(r.text)
# merge tokens into words
words=[]; 
for tok, t in zip(r.tokens, r.timestamps):
    if tok.startswith(" ") or tok.startswith("▁") or not words:
        words.append({"text": tok.strip(" ▁"), "start": round(t,2)})
    else:
        words[-1]["text"] += tok
for i,w in enumerate(words):
    w["end"] = words[i+1]["start"] if i+1 < len(words) else round(len(x)/sr,2)
json.dump(words, open(out,"w"), indent=0)
print(" ".join(f"{w['text']}@{w['start']}" for w in words))
