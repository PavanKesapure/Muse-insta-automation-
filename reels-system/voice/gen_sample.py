import os, resource, sys, time
os.environ["NO_PROXY"] = "localhost,127.0.0.1"
os.environ["no_proxy"] = "localhost,127.0.0.1"
import torch
torch.set_num_threads(4)
torch.set_num_interop_threads(1)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
import soundfile as sf

# args: lang text out [model_dir] [t3_model] [exaggeration] [cfg_weight] [temperature]
lang, text, out = sys.argv[1], sys.argv[2], sys.argv[3]
model_dir = sys.argv[4] if len(sys.argv) > 4 else os.path.expanduser(
    "~/workspace/tools/voice/models/chatterbox-mtl-v3")
t3_model = sys.argv[5] if len(sys.argv) > 5 else "v3"
exaggeration = float(sys.argv[6]) if len(sys.argv) > 6 else 0.7
cfg_weight = float(sys.argv[7]) if len(sys.argv) > 7 else 0.5
temperature = float(sys.argv[8]) if len(sys.argv) > 8 else 0.8
t0 = time.time()
model = ChatterboxMultilingualTTS.from_local(model_dir, "cpu", t3_model=t3_model)
print(f"loaded {model_dir}/{t3_model} in {time.time()-t0:.0f}s "
      f"peakRSS={resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f}GB", flush=True)
t1 = time.time()
wav = model.generate(text, language_id=lang, exaggeration=exaggeration,
                     cfg_weight=cfg_weight, temperature=temperature)
gen = time.time() - t1
sf.write(out, wav.squeeze(0).numpy(), model.sr)
dur = wav.shape[-1] / model.sr
print(f"generated {dur:.1f}s audio in {gen:.0f}s RTF={gen/dur:.1f} "
      f"exagg={exaggeration} cfg={cfg_weight} temp={temperature} "
      f"peakRSS={resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f}GB -> {out}")
