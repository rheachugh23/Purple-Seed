import sys, time, numpy as np, soundfile as sf, sherpa_onnx as s
model, inp, out_voc, out_inst = sys.argv[1:5]
cfg = s.OfflineSourceSeparationConfig(
    model=s.OfflineSourceSeparationModelConfig(
        uvr=s.OfflineSourceSeparationUvrModelConfig(model=model),
        num_threads=4, debug=False, provider="cpu"))
sep = s.OfflineSourceSeparation(cfg)
x, sr = sf.read(inp, dtype="float32", always_2d=True)
t = time.time()
o = sep.process(sample_rate=sr, samples=np.ascontiguousarray(x.T))
print("took", round(time.time()-t,1), "s; stems", len(o.stems), "sr", o.sample_rate)
st = [np.stack([np.array(c.data) for c in stem.data]) if hasattr(stem,'data') else None for stem in o.stems]
for i, stem in enumerate(o.stems):
    chans = np.stack([np.asarray(c.data, dtype=np.float32) for c in stem.data])
    sf.write([out_voc, out_inst][i], chans.T, o.sample_rate, subtype="PCM_24")
    print(i, chans.shape)
