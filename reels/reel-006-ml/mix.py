"""Reel 006 sound: original sidechained house bed (synthesised) + SFX cut from the user's pack (sfx/*.wav), under the UNCHANGED voice.
python3 -I mix.py -> audio/mix.wav (voice gain 1.0)"""
import json, os, subprocess, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 44100
TL = json.load(open(os.path.join(HERE, 'timeline.json'))); B = TL['beats']; DUR = TL['duration']
dec = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.int16).astype(np.float64) / 32768.0
vo = dec(os.path.join(HERE, TL['audio'])); N = len(vo); rng = np.random.default_rng(6)
F = lambda kind, f, x, o=2: sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def place(buf, x, at, g=1.0):
    i = int(round(at * SR)); a = max(0, i); b = min(N, i + len(x))
    if b > a: buf[a:b] += g * x[a - i:b - i]
T = lambda d: np.arange(int(d * SR)) / SR
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
S = {k[:-4]: dec(os.path.join(HERE, 'sfx', k)) for k in os.listdir(os.path.join(HERE, 'sfx')) if k.endswith('.wav')}
# ---------- music: 116 BPM house, filtered intro, full groove for the automation, lighter under the AI, full again to the end ----------
BPM = 116; bt = 60 / BPM; bar = 4 * bt
CH = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 65]]
drums, stabs, bass = (np.zeros(N) for _ in range(3))
def kick(): t = T(.35); return np.tanh(3 * np.sin(2 * np.pi * (50 * t + 120 / 28 * (1 - np.exp(-t * 28)))) * np.exp(-t * 9)) * .9
def clap(): t = T(.22); return F('band', [900, 2600], rng.standard_normal(len(t))) * (np.exp(-t * 26) + .6 * np.exp(-np.maximum(0, t - .012) * 30) * (t > .012)) * .7
def hat(o=False): t = T(.18 if o else .05); return F('high', 7500, rng.standard_normal(len(t))) * np.exp(-t * (18 if o else 80)) * .5
def ep(m, d): t = T(d); return np.sin(2 * np.pi * hz(m) * t + np.sin(2 * np.pi * hz(m) * 2 * t) * 1.4 * np.exp(-t * 6)) * np.exp(-t * 5)
def stab(ch, d=.32): x = sum(ep(m, d) for m in ch) / len(ch); x[-200:] *= np.linspace(1, 0, 200); return x
def sub(m, d): t = T(d); x = np.sin(2 * np.pi * hz(m - 24) * t) * np.minimum(1, t * 80) * np.exp(-t * 2.5); x[-300:] *= np.linspace(1, 0, 300); return x
full = lambda t: (B['import'] <= t < B['ai']) or (B['mgr'] <= t < DUR - 1.2)
light = lambda t: B['ai'] <= t < B['mgr']
for k in range(int(DUR / bt) + 1):
    t0 = k * bt; ch = CH[int(t0 / bar) % 4]
    if full(t0):
        place(drums, kick(), t0, .55)
        if k % 2: place(drums, clap(), t0, .35)
        place(drums, hat(), t0 + bt / 2 + .012, .22); place(drums, hat(), t0 + bt * .75 + .02, .09)
        if k % 4 == 3: place(drums, hat(True), t0 + bt / 2, .12)
        place(stabs, stab(ch), t0 + bt / 2, .3); place(bass, sub(ch[0], bt * .45), t0 + bt / 2, .55)
    elif light(t0):
        place(drums, hat(), t0 + bt / 2, .14); place(stabs, F('low', 1400, stab(ch, .5)), t0 + bt / 2, .24)
        if k % 2 == 0: place(bass, sub(ch[0], bt * .9), t0, .35)
    elif t0 < B['import']:
        if k % 2: place(stabs, F('low', 900, stab(ch, .5)), t0, .22)
ph = (np.arange(N) / SR % bt) / bt
gm = np.array([full(x) for x in np.arange(0, N, 512) / SR]).repeat(512)[:N]
music = drums + (stabs + bass) * np.where(gm > 0, .35 + .65 * np.minimum(1, ph / .45) ** 1.5, 1.0)
# ---------- SFX from the user's pack ----------
sfx = np.zeros(N); end = lambda k, at, g: place(sfx, S[k], at - len(S[k]) / SR, g)   # place so the clip ENDS on `at`
place(sfx, S['impact2'], 0.0, .8); place(sfx, S['sub_boom'], 0.0, .6)            # 11:47 PM slam
place(sfx, S['click'], .55, .35)                                                   # moon
place(sfx, S['pop2'], B['form'], .55); place(sfx, S['click'], B['form'] + .2, .3)  # lead card + brackets
place(sfx, S['whoosh_b'], B['asleep'] - .2, .35)
end('riser_short', B['isnt'], .4); place(sfx, S['ding'], B['isnt'], .55)           # SEEAKK awake
for w in ['import', 'reassign', 'ai', 'mgr', 'logo']: place(sfx, S['whoosh_a'], B[w] - .3, .5)
for i, k in enumerate(['imp', 'assign', 'fu']): place(sfx, S['bloop'], B[k], .55); place(sfx, S['click'], B[k] + .14, .28)
tk = B['reassign'] + .3
while tk < B['next'] - .3: place(sfx, S['click'], tk, .12); tk += .5                # countdown ticks
place(sfx, S['whoosh_a'], B['next'] - .15, .5); place(sfx, S['pop'], B['next'] + .2, .5)
place(sfx, S['impact'], B['nowait'], .55)
end('riser', B['ai'] + .1, .35); place(sfx, S['ding'], B['ai'] + .45, .4)          # AI reveal
place(sfx, S['typing'][:int(1.0 * SR)], B['ask'], .25); place(sfx, S['pop2'], B['ask'] + 1.1, .4)
place(sfx, S['pop'], B['voice'] - .2, .45); place(sfx, S['typing'][:int(1.2 * SR)], B['voice'] + .3, .18)
place(sfx, S['ding'], B['does'], .5)
place(sfx, S['typing'][:int(1.1 * SR)], B['q'], .25)
for k in ['calls', 'leads', 'fus']: place(sfx, S['blips_up'][:int(.9 * SR)], B[k] - .1, .22)
place(sfx, S['whoosh_b'], B['every'] - .1, .35)
for k in ['yesterday', 'range']: place(sfx, S['click'], B[k], .45)
place(sfx, S['sub_boom'], B['logo'], .5); place(sfx, S['ding'], B['logo'] + .95, .35)
place(sfx, S['click'], B['dm'] - .1, .55); place(sfx, S['pop2'], B['dm'], .5)
# ---------- duck + master (voice untouched) ----------
env = np.sqrt(np.maximum(F('low', 6, vo ** 2), 0)); env = np.clip(env / (np.percentile(env, 95) + 1e-9), 0, 1)
speech = F('low', 3, (env > .12).astype(float)); vr = np.sqrt(np.mean(vo ** 2))
music *= vr * 10 ** (-17 / 20) / (np.sqrt(np.mean(music ** 2)) + 1e-9); music *= 10 ** (-7 * speech / 20)
sfx *= vr * 10 ** (-15 / 20) / (np.sqrt(np.mean(sfx ** 2)) + 1e-9)
fade = np.ones(N); fl = int(1.0 * SR); fade[-fl:] = np.linspace(1, 0, fl) ** 1.5
bed = np.tanh((music + sfx) * fade * 1.2) / 1.2
room = np.maximum(.97 - np.abs(vo), 0)                       # headroom left by the voice, per sample
g = np.minimum(1, room / (np.abs(bed) * 1.03 + 1e-9)); g = -F('low', 30, -g) if False else np.minimum.accumulate(g[::-1])[::-1] * 0 + np.minimum(g, 1)
g = np.convolve(g, np.ones(441) / 441, 'same'); g = np.minimum(g, np.minimum(1, room / (np.abs(bed) * 1.03 + 1e-9)))
bed *= g
st = np.stack([vo + bed * .97, vo + bed * 1.03], 1); pk = np.abs(st).max()
wavfile.write(os.path.join(HERE, 'audio/mix.wav'), SR, (np.clip(st, -1, 1) * 32767).astype(np.int16))
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
print(f'mix.wav {N / SR:.3f}s  voice {db(vo):.1f} dB  music {db(music):.1f}  sfx {db(sfx):.1f}  bed under voice {db(vo) - db(bed):.1f} dB  peak {pk:.3f}  voice peak {np.abs(vo).max():.3f}')
