"""박자 맞춤 맛보기·본보기(16.8초). 기존 MD140 전차·MD130 전투기 3D에 glory 곡을 얹었다. python -X utf8 mil/px_beat_demo.py [--preview 초 …] → out/shots/beat_demo/"""
import importlib, os, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
from px import GOLD, CREAM, seg, in_out, W, H
def _mod(n):
    a = sys.argv; sys.argv = [f"px_md{n}.py"]
    try: return importlib.import_module(f"px_md{n}")
    finally: sys.argv = a
TK, FA = _mod(140), _mod(130)
import px_beat
px.SAFE = True
FULL = px_beat.Beat("glory"); BARS = [5, 6, 7, 8, 9, 10, 14]; bar = FULL.m["bar"]; T = round(len(BARS) * bar, 3)      # 쌓기 2 → 숨 고르기 → 터짐 3 → 끝
B = px_beat.Beat("glory", {**FULL.m, "dur": T, "drop": 3 * bar, "drops": [3 * bar], "loud": [[3 * bar, T]], "final": 6 * bar, "hits": [(round(h - b * bar + k * bar, 4), v) for k, b in enumerate(BARS) for h, v in FULL.m["hits"] if b * bar - .001 <= h < (b + 1) * bar - .001]})
def audio(path, T, sfx, silent=(), bgm="glory", vol=.78):
    sr = 44100; w = px._load(f"{px.ROOT}/audio/bgm/glory.wav"); n = int(round(bar * sr)); f = 400; o = np.zeros(n * len(BARS) + f)
    for k, b in enumerate(BARS): q = np.take(w, np.arange(b * n, (b + 1) * n + f), mode="wrap") * 1.0; q[:f] *= np.linspace(0, 1, f) if k else 1; q[-f:] *= np.linspace(1, 0, f); o[k * n:k * n + n + f] += q
    o = np.tanh(o[:int(T * sr)] * vol) * .9
    with wave.open(path, "wb") as z: z.setnchannels(1); z.setsampwidth(2); z.setframerate(sr); z.writeframes((o * 32767).astype(np.int16).tobytes())
px.audio = audio
t3, t6 = 3 * bar, 6 * bar; q = bar / 16
# (시작, 모듈, 그 편의 초 시작, 속도, 카메라 x, y, 줌 시작, 줌 끝). 터진 뒤에는 센 북(1·7·9번째 16분음표)마다 장면이 바뀐다
CUT = [(0, TK, 2.9, .5, 185, 330, 1.5, 1.35), (bar, TK, 20.5, .8, 180, 330, 1.25, 1.1), (2 * bar, FA, 6.4, .5, 190, 330, 1.0, 1.55),
       (t3, FA, 25.2, 1, 180, 330, 1.35, 1.1), (t3 + 8 * q, FA, 1.0, 1, 200, 350, 1.7, 1.5),
       (t3 + bar, TK, 1.0, 1, 190, 330, 1.25, 1.1), (t3 + bar + 8 * q, TK, 21.5, 1, 170, 340, 1.7, 1.5),
       (t3 + 2 * bar, FA, 6.0, 1, 180, 330, 1.1, 1.2), (t3 + 2 * bar + 6 * q, TK, 3.6, 1, 180, 320, 1.6, 1.5), (t3 + 2 * bar + 8 * q, FA, 11.0, 1, 190, 335, 1.5, 1.3), (t6, FA, 26.0, .7, 180, 340, 1.0, 1.15), (T, None)]
CUT = [(px_beat.fr(c[0]), *c[1:]) for c in CUT]
TKA, TKB, TKC = ((8, 225, 352, 350), [(112, 240), (250, 262), (196, 296)]), ((2, 250, 352, 440), [(300, 285), (120, 372), (200, 282)]), ((40, 240, 358, 470), [(215, 262), (250, 330), (130, 395)])     # 장면마다 (빛이 훑는 상자, 별빛 자리)
FR, FL, F2, FH = ((10, 262, 358, 380), [(262, 312), (112, 275), (335, 332)]), ((0, 262, 358, 410), [(276, 284), (340, 270), (52, 300)]), ((0, 232, 300, 432), [(180, 246), (210, 350), (60, 382)]), ((0, 250, 352, 410), [(285, 325), (62, 262), (200, 340)])
SH = [TKA, TKB, FR, FL, F2, TKA, TKB, FR, TKC, FH, FL]
def frame(t):
    i = max(k for k, c in enumerate(CUT[:-1]) if c[0] <= t + 1e-6); a, M, s0, sp, x, y, z0, z1 = CUT[i]; u = seg(t, a, CUT[i + 1][0]); u = u ** 2.2 if i == 2 else u; im = px.limit(M.ep.sc(s0)[1](s0 + (t - a) * sp), M.ep.colors)
    return B.fx(px.cam(B.shine(im, t, *SH[i]), *B.cam(lambda t: (x, y, z0 + (z1 - z0) * u))(t)), t)
if __name__ == "__main__":
    a = sys.argv; px.render_video(frame, T, "out/shots/beat_demo", "beat_demo", [], (), bgm="glory", only=[float(x) for x in a[2:]] if "--preview" in a else None); print("done", T)
