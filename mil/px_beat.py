"""북소리에 화면을 맞추는 도구(2027-01-02, '자랑스러운 실화'용). 본보기: mil/px_beat_demo.py
곡 3개(audio/epic.py): glory(100박, 터짐 19.2초) surge(120박·대북과 징, 18.0초) rise(80박·벅차게, 18.0초). 셋 다 36.0초 = 영상 한 편 길이
쓰는 법:
  B = px_beat.Beat("glory"); B.mix()                       # mix: 이 곡은 크게 튼다(기본 배경음악은 작다). 편 파일 맨 위에서 한 번
  장면 바뀌는 때 = B.bar(n)(n번째 마디 시작) · B.drop(터지는 순간) → 자막 beats의 t도 이 값으로 적는다
  카메라: B.cam(lambda t: (180, 335, 1.05))                # 북마다 화면이 쿵 다가온다
  frame(t): out = ep.frame(t) 뒤에 → out = B.fx(out, t, 가운데 x, y)      # 흔들림·충격 고리·번쩍(터진 뒤 마디 첫 박에만)
            out = B.slam(out, t, [(떨어지는 초, 사라지는 초, x, y, 글자, 색, 배율), …])   # 큰 글자가 정확히 그 순간 쾅 내려앉는다
지킬 것: 번쩍임은 1초에 한 번을 넘지 않는다(눈 보호). 조용한 앞부분에서는 저절로 약하다. 터지기 전까지 아껴야 터질 때 세다. 그날의 기록에는 쓰지 않는다"""
import functools, json, math, random
import numpy as np
from PIL import Image, ImageDraw
import px, px_look as L
from px import W, H, S, BT, CREAM, GOLD, INK
fr = lambda t: round(t * 30) / 30
YY, XX = np.mgrid[0:H, 0:W]

class Beat:
    def __init__(s, name, m=None):
        s.name = name; m = m or json.load(open(f"{px.ROOT}/audio/bgm/{name}.json")); s.m = m; s.hits = [(fr(t), v) for t, v in m["hits"]]; s.drop = m.get("drop", 0); s.dur = m["dur"]; s.final = m.get("final", s.dur)
    def bar(s, n): return round(n * s.m["bar"], 3)
    def mix(s, vol=.78): px.audio = functools.partial(px.audio, vol=vol)
    def env(s, t, k=9.0, lo=0.0): return max([v * math.exp(-k * (t - h)) for h, v in s.hits if 0 <= t - h + 1e-6 < .6 and v >= lo] or [0])
    def last(s, t, lo): return max([(h, v) for h, v in s.hits if h <= t + 1e-6 and v >= lo] or [(-9, 0)])
    def cam(s, f, amp=.075): return lambda t: (lambda q: (q[0], q[1], q[2] + amp * s.env(t)))(f(t))
    def fx(s, out, t, x=180, y=340, ring=True, flash=True):
        h, v = s.last(t, .75); d = t - h; n = int(round(d * 30)); big = h >= s.drop - .01
        if ring and big and 0 <= d < .5:                                                        # 충격 고리: 점무늬로 밝히며 퍼진다
            r = 30 + 620 * (1 - (1 - d / .5) ** 2); m = np.clip(1 - np.abs(np.hypot(XX - x, (YY - y) * 1.15) - r) / (26 - 30 * d), 0, 1) * (1 - d / .5) * .8 > BT; out = s._dots(out, m, CREAM[2], .62)
        first = any(abs(h - s.bar(k)) < .02 for k in range(40)) and v >= .95
        if flash and big and first and n < 3: out = s._dots(out, BT < (.42, .22, .08)[n], CREAM[2], .8)
        h, v = s.last(t, .55); n = int(round((t - h) * 30))
        if n < 7:                                                                               # 흔들림: 세기에 비례해 세로로 쿵, 빠르게 잦아든다
            a = v * (7 if h >= s.drop - .01 else 3.2) * (1 - n / 7) ** 1.5; rn = random.Random(int(h * 100)); dy, dx = int(round(a * (-1) ** n)), int(round(a * .6 * rn.choice((-1, 1)) * (-1) ** (n // 2)))
            if dx or dy: g = np.asarray(out); g = g[np.clip(np.arange(H * S) - dy * S, 0, H * S - 1)][:, np.clip(np.arange(W * S) - dx * S, 0, W * S - 1)]; out = Image.fromarray(g)
        return out
    @staticmethod
    def _dots(out, m, c, k):
        m = np.repeat(np.repeat(m, S, 0), S, 1); a = np.asarray(out).astype(np.int16).copy(); a[m] = (a[m] * (1 - k) + np.array(c[:3]) * k).astype(np.int16); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
    def slam(s, out, t, items):
        """글자: 큰 크기로 나타나 4프레임 만에 제 크기로 쾅. 내려앉는 프레임이 북 시각과 같다"""
        for it in items:
            t0, t1, x, y, txt, c, sc = (*it, GOLD[2], 3)[:7] if len(it) >= 7 else (*it, *((GOLD[2], 3)[len(it) - 5:])); t0 = fr(t0); n = int(round((t - t0) * 30))
            if n < -4 or t >= t1: continue
            z = {-4: 3, -3: 2, -2: 1, -1: 1}.get(n, 0); h = Image.new("RGB", (W, H), (255, 0, 255)); hh = 22 * (sc + z); ky = {0: 5, 1: -3, 2: 2}.get(n, 0) if n >= 0 else -8 * (-n - 1)
            if n < -2:                                                                           # 내려오는 중에는 외곽선만 비치는 그림자 글자
                L.title(h, x, y - hh // 2 + ky, txt, CREAM[0], sc + z, w=1); out = px.stamp(out, h, False); continue
            if 0 <= n < 7:                                                                       # 부딪힌 자리에서 튀는 먼지
                rn = random.Random(int(t0 * 90)); d = ImageDraw.Draw(h); w = int(px.FB22.getlength(txt) * sc / 2)
                for _ in range(34):
                    sx = rn.choice((-1, 1)); q = rn.uniform(.3, 1); X = x + sx * (w * rn.uniform(.6, 1) + 70 * q * (n + 1) / 7); Y = y + hh / 2 - 26 * q * math.sin(math.pi * (n + 1) / 8) + rn.uniform(-4, 8); r = rn.choice((1, 1, 2)); d.rectangle([X - r, Y - r, X + r, Y + r - 1], fill=rn.choice((CREAM[2], CREAM[1], GOLD[1])))
                out = px.stamp(out, h, False); h = Image.new("RGB", (W, H), (255, 0, 255))
            ex = 1 if s.env(t, 16, .8) > .55 and n > 5 else 0                                    # 머무는 동안에도 센 북마다 살짝 들썩인다
            L.title(h, x, y - hh // 2 + ky - 2 * ex, txt, CREAM[2] if n in (0, 1) else c, sc + z); out = px.stamp(out, h, n >= 3)
        return out
