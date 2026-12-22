import json, subprocess, re
import os
# Accorcia le pause della voce (voce_orig.mp3 + words_orig.json -> voce.mp3 + words.json). Si lancia dalla cartella del video.
# Velocità «giusta» (regola del 22/12 di Salvatore): né troppo veloce né lenta, chiara per chi impara.
# Voce accelerata del 4% (prima 8%) e pause fino a circa 0,37 s (prima 0,32).
TEMPO = float(os.environ.get('TEMPO', '1.04'))
KEEP_AFTER, KEEP_BEFORE = 0.22, 0.15
w = json.load(open('words_orig.json'))
out = subprocess.run(['ffmpeg','-i','voce_orig.mp3','-af','silencedetect=n=-45dB:d=0.25','-f','null','-'],capture_output=True,text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
# keep segments; shorten each silence to MAXSIL
cuts = []  # (start,end) to remove
for a, b in zip(st, en):
    # 22/12: la coda delle parole (la «e» di favore) è bassa: tengo 0.22 s DOPO la fine della parola, 0.10 s prima della successiva
    if b - a > KEEP_AFTER + KEEP_BEFORE + 0.05:
        cuts.append((a + KEEP_AFTER, b - KEEP_BEFORE))
dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','voce_orig.mp3'],capture_output=True,text=True).stdout)
keep = []; p = 0
for a, b in cuts: keep.append((p, a)); p = b
keep.append((p, dur))
sel = '+'.join(f'between(t,{a:.3f},{b:.3f})' for a, b in keep)
subprocess.run(['ffmpeg','-v','error','-y','-i','voce_orig.mp3','-af',f"aselect='{sel}',asetpts=N/SR/TB,atempo={TEMPO}",'voce.mp3'],check=True)
def remap(t):
    removed = sum(min(b, max(a, t)) - a for a, b in cuts if t > a)
    return (t - removed) / TEMPO
for x in w: x[1] = round(remap(x[1]), 3); x[2] = round(remap(x[2]), 3)
json.dump(w, open('words.json','w'), ensure_ascii=False)
print(len(cuts), w[-1][2])
