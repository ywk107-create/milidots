"""MD119 조기 파시의 섬 연평도 (화풍 v3, 참여형, 33.8초) → out/MD119/MD119.mp4 + contact.png
사용: python mil/px_md119.py [--still 초…|--preview 초…]   (3D: mil/assets_px_fish.py + assets_px_map.py inc → px3/MD119)
흐름: 노을 뱃전에서 어린 조기 방류 → 실제 해안선 지도의 연평도 → 물속 조기 떼 9cm·2013년 → 옛 파시(상상도) 돛배 시장 → 불이 꺼지고 빈 바다 → 꽃게 → 방류 장면으로 이어짐. 글자는 고정층.
참여형(2027-01-01): 바다에 쏟은 25만 마리, 1 조기 2 꽃게?(첫 장면은 정체를 가린 알갱이) → 물속에서 정답 1번 → 짧은 질문 셋 → 물속 마지막: 밥상에 하나만. 가운데는 옛 시각(34초판)을 V.pace로."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import px; px.SAFE = True
import assets_px_map as MP
import px_ppl as PP

from px_kitb import *
import px_vote as V
import px_tone; px_tone.day()                                                   # 밝은 톤(사용자 확정 2026-12-25)
_oc = L.ocean
def _day_sea(im, hz, *a, **k):
    """낮 바다: 노을색 반짝임을 하얀 물비늘로"""
    q = np.array(_oc(im, hz, *a, **k)); s = q[max(0, int(hz)):]
    for c, n in ((K[3], L.Q[2]), (K[4], L.Q[3]), (K[5], CREAM[1])): s[(s == c).all(-1)] = n
    return Image.fromarray(q)
L.ocean = _day_sea; CL = tuple(px_tone.CLOUD[i] for i in (0, 0, 1, 2))                         # 수평선 구름도 흰색
D, T, STAMP = "px3/MD119", 33.8, 21.4; ep = K3.Ep("MD119", T, D, 56); M = lru_cache(None)(lambda n: MP.View(D, n)); A = ep.anc; YP, INC = (125.70, 37.665), (126.62, 37.46)

def scene(n, t, seed=3, sun=322, dy=0, night=False, near=(), sw=1.0, birds=True):
    hz = A(n)["hz"][1] + 1; q, sh = split(ep, n, night)
    if night: im = L.night_sky(hz, seed, drift=t * 5, moon=(292, 236, 13), t=t)
    else: im = L.sky(hz, seed, drift=t * 5, sun=(sun, None))
    im = L.cloud_row(im, hz - 24, t * 5, 30 + seed, 20, 6, 12, (K[0], K[1], K[2], S[1]) if night else CL, 30, 720, 60); im = L.ocean(im, hz, t, sun=sun if not night else 292, swell=sw, shade=np.roll(sh, dy, 0)); im = gulls(im, t) if birds and not night else im
    im.paste(q, (0, dy), q); return im
# ---------------- 방류 ----------------
FRY = lru_cache(None)(lambda w, i, f=False: mini(ep, f"fa{i:03d}", w, flip=f))
@lru_cache(None)
def MYS(w, i=0, f=False):
    """정체를 가린 작은 그림자(고르기 전)"""
    g = Image.new("RGBA", (w, w * 3 // 4)); d = ImageDraw.Draw(g); d.ellipse([0, 0, w - 1, w * 3 // 4 - 1], fill=(*L.Q[0], 255), outline=(*INK, 255)); d.rectangle([w // 3, 2, w // 3 + 2, 3], fill=(*CREAM[2], 255)); return g
def s_pour(t, t0=0.0, FRY=FRY):
    ts = step(t, 12); i = int(clamp((t - t0 - .15) / .7) * 7); bob = int(round(1.5 * math.sin(t * 1.7))); im = scene(f"pour{i:03d}", t, dy=bob); lx, ly = A(f"pour{i:03d}")["lip"]; ly += bob; y1 = 486
    im = L.foam(im, hem((0, 450 + bob), (360, 438 + bob), t, 6, 0), t, 6)
    if t - t0 > .5:                                                                                     # 물줄기와 함께 쏟아지는 치어
        a = np.array(im); u = np.clip((YS - ly) / (y1 - ly), 0, 1); cx = lx - 4 - 26 * u ** .6; wd = 6 + 12 * u; n = L.fbm((XS - cx) / 5, (YS - t * 260) / 22, 5, 3); on = (YS > ly) & (YS < y1) & (YS < ly + (t - t0 - .5) * 500) & (np.abs(XS - cx) < wd * (.55 + n * .7)); a[on] = L.steps(np.clip(n * 1.3 - .1 + (XS - cx) / 60, 0, 1), (L.Q[1], L.Q[2], L.Q[3], CREAM[2]), .5)[on]; im = Image.fromarray(a); rn = random.Random(5)
        for k in range(26):
            v = (ts * 1.5 + k / 26) % 1; X = lx - 4 - 26 * v ** .6 + rn.uniform(-10, 10) * (1 + v); Y = ly + (y1 - ly) * v ** 1.6
            if Y < ly + (t - t0 - .5) * 500: f = FRY(15 + k % 4, (k + int(ts * 12)) % 8, k % 2 == 0).rotate(-60 + 40 * math.sin(k * 2.1 + ts * 9), Image.NEAREST, expand=True); im = stick(im, f, X, Y)
        im = L.foam(im, [(lx - 30 + q * 9, y1 + abs(q) * 1.4, 10 - abs(q)) for q in range(-5, 6)], t * 2, 8); im = L.spray(im, lx - 30, y1 + 2, 20, 26, (t * 1.5) % 1 * 2, t, 4)
        for k in range(12):                                                                              # 물에 들어간 치어가 퍼져 나감
            v = (ts * .34 + k / 12) % 1; an = 150 + 240 * ((k * 5) % 12) / 12; X = lx - 30 + math.cos(math.radians(an)) * 150 * v; Y = y1 + 16 + abs(math.sin(math.radians(an))) * 90 * v; im = stick(im, FRY(20, (k + int(ts * 14)) % 8, math.cos(math.radians(an)) < 0), X, Y)
    return im
def s_hide(t): return s_pour(t, -.75, MYS)
# ---------------- 지도 ----------------
def s_map(t):
    v = M("inc"); im = v.frame(t, .5); im = pin(im, v, INC, t, CREAM[2], 14) if t > 3.2 else im; d = ImageDraw.Draw(im)
    if t > 3.4: u = out_cubic(seg(t, 3.4, 4.2)); p = [v.px(INC[0] - .12 + (YP[0] - INC[0] + .12) * i / 30, INC[1] + (YP[1] - INC[1]) * i / 30, .8 * math.sin(math.pi * i / 30)) for i in range(int(30 * u) + 1)]; [d.line(p, fill=INK, width=4) if len(p) > 1 else 0]; px.dotted(d, p, 1, GOLD[1], 5, 3, t * 14) if len(p) > 1 else 0
    return pin(im, v, YP, t, GOLD[1], 22)
# ---------------- 물속 조기 떼 ----------------
def school(im, t, n, seed, w, y0, y1, sp, k=1.0):
    rn = random.Random(seed); q = sorted((rn.uniform(.7, 1.15), rn.uniform(0, 480), rn.uniform(y0, y1), rn.random()) for _ in range(n))
    for s, x, y, ph in q: X = (x + t * sp * s) % 480 - 60; im = stick(im, wetf(max(8, int(w * s)), int(t * 11 * s + ph * 8) % 8, k), X, y + 7 * math.sin(t * 1.3 + ph * 6))
    return im
@lru_cache(None)
def wetf(w, i, k): return L.wet(FRY(w, i), k)
@lru_cache(None)
def HERO(i):
    """자 길이(9cm = 258칸)에 맞춘 어린 조기 + 비늘 결"""
    q = mini(ep, f"fa{i:03d}", 256); a = np.array(q); h, w = a.shape[:2]; Y, X = np.mgrid[0:h, 0:w]; c = a[..., :3].astype(int); m = (a[..., 3] > 0) & (c.sum(-1) > 150) & (X < w * .80) & (X > w * .17); s = (((X + (Y // 4 % 2) * 4) % 8 == 0) & (Y % 4 < 3)) | ((Y % 4 == 3) & ((X + (Y // 4 % 2) * 4) % 8 < 3)); a[m & s, :3] = (c[m & s] * .74).astype(np.uint8); hi = m & np.roll(s, 1, 1) & ~s & (Y < h * .5); a[hi, :3] = np.clip(c[hi] * 1.18 + 8, 0, 255).astype(np.uint8); return L.wet(Image.fromarray(a), .16)
def s_fish(t):
    im = L.deep(t, 40, dx=t * 24); im = school(im, t, 34, 3, 24, 230, 560, 22, .75); im = school(im, t, 18, 8, 46, 240, 560, 38, .5); q = HERO(int(t * 9) % 8); u = out_cubic(seg(t, 5.1, 6.2)); im = stick(im, q, 163 - 260 * (1 - u) + 1.5 * math.sin(t * .9), 338 + 5 * math.sin(t * 1.4)); im = L.bubbles(im, t, 60, 560, 210, 12, 14, 5, 34); im = L.bubbles(im, t, 300, 600, 190, 12, 14, 7, 30); return school(im, t, 5, 12, 88, 520, 610, 66, .35)
# ---------------- 파시(상상도) ----------------
def glow(im, n, t, k=0):                                                                          # 밝은 톤(낮)이라 등불 빛무리는 끔
    q, mk, cls, _ = ep.spr(n, grime=.07); lm = cls == "lamp"
    if k > 0:
        from scipy.ndimage import distance_transform_edt as edt
        if n not in _G: _G[n] = edt(~(lm & mk))
        g = np.clip(1 - _G[n] / 15, 0, 1) * k * (.6 + .12 * math.sin(t * 5)); im = put(im, K[4], (g > BT + .12) & ~lm); im = put(im, K[5], (g > BT + .5) & ~lm)
    return im
_G = {}
def fishrain(im, t): return im
def s_pasi(t): b = int(round(1.4 * math.sin(t * 1.5))); im = scene("pasi", t, 5, dy=b); im = L.foam(im, [(q * 32, 500 + 4 * math.sin(q + t), 4) for q in range(12)], t, 9, dens=.6); im = glow(im, "pasi", t); return L.dust(im, t, 20, 6, 220, 480, -10, (K[5], K[4]))
def s_trade(t):
    k = (t - 17.6) * 1.1 % 1.6; i = int(clamp(k if k < 1 else 1 - (k - 1) / .6) * 5); n = f"trade{i:03d}"; b = int(round(1.4 * math.sin(t * 1.5))); im = scene(n, t, 5, dy=b); im = glow(im, "trade000", t); im = L.foam(im, [(118 + q * 14, 520 + 3 * math.sin(q + t * 2), 5) for q in range(10)], t, 9, dens=.7); return L.dust(im, t, 20, 6, 200, 480, -10, (K[5], K[4]))
def s_gone(t):
    """배들이 하나씩 사라지고 텅 빈 바다"""
    u = seg(t, 24.1, 26.0); hz = A("pasi")["hz"][1] + 1; q, sh = split(ep, "pasi"); im = scene("pasi", t, 5, near=(), sw=.8, birds=False); e = L.ocean(L.cloud_row(L.sky(hz, 5, drift=t * 5), hz - 24, t * 5, 35, 20, 6, 12, CL, 30, 720, 60), hz, t, sun=292, swell=.8)
    n = L.fbm(XS / 26, YS / 26, 9, 3); m = (u * 1.5 - .25 + (YS < 300) * .0 > n + (BT - .5) * .12); a = np.array(im); a[m] = np.asarray(e)[m]; im = Image.fromarray(a)
    if u > .6: s = mini(ep, split(ep, "lone")[0], 78); X = 206 - (t - 24) * 9; im = stick(im, s, X, hz + 34 - s.height / 2 + 1.2 * math.sin(t * 2)); im = L.foam(im, hem((X - 38, hz + 33), (X + 40, hz + 33), t, 2.4, 0, 4), t, 4)
    return im
# ---------------- 꽃게 ----------------
CRABC = {(34, 42, 32): (40, 48, 66), (82, 92, 50): (98, 98, 92), (156, 150, 84): (178, 158, 122), (92, 24, 30): (84, 26, 62), (176, 54, 48): (168, 50, 88), (238, 128, 92): (236, 128, 136)}   # 꽃게: 등딱지 푸른 갈색, 집게 끝 자주
def s_crab(t):
    q, _, cls, lit = ep.spr("crab", grime=.10); q = PP.grade(q, CRABC); im = L.sky(120, 3, drift=t * 5).copy(); im = L.ocean(im, 60, t, y1=220); im.paste(q, (0, 0), q); g = (cls == "wood") & (L.flow(t * 24, 24, 8, 5, 3) > .60) & (BT < .45); im = put(im, L.Q[3], g); x, y = A("crab")["crab"]
    im = L.airbub(im, [(x - 22 + (k * 13) % 44 + 2 * math.sin(t * 4 + k), y + 18 - ((t * 11 + k * 5) % 16), 1 + k % 3) for k in range(9)], t); return L.dust(im, t, 26, 9, 150, 620, -26, (CREAM[2], L.Q[3], K[5]))

def c_pour(t): return 188, 330, 1.10 - .06 * out_cubic(seg(t, 0, 1)) + .05 * seg(t, 1, 2.6)
def c_map(t): u = in_out(seg(t, 3.9, 5.2)); x, y = M("inc").px(*YP); return 180 + (x - 180) * u * .6, 330 + (y - 330) * u * .5, 1.25 - .2 * out_cubic(seg(t, 2.6, 3.3)) + .55 * u
def c_fish(t): return 180, 330, 1.16 - .16 * out_cubic(seg(t, 5.2, 6.2)) + .06 * seg(t, 8, 11)
def c_pasi(t): return 180 + 26 * math.sin((t - 11) * .35), 330, 1.22 + .10 * seg(t, 11, 17.6)
def c_trade(t): return 176, 330, 1.12 - .08 * out_cubic(seg(t, 17.6, 18.6)) + .07 * seg(t, 18.6, 24)
def c_gone(t): return 180, 330, 1.06 + .06 * seg(t, 24, 27)
def c_crab(t): return 180, 340, 1.30 - .26 * out_cubic(seg(t, 27, 28.2)) + .04 * seg(t, 28.2, 29.6)
def c_end(t): return 188, 330, 1.12 - .08 * seg(t, 29.6, T)
def o_pour(h, t): title(h, 180, 112, "섬 앞바다에 어린 조기", CREAM[1], 1); n = int(round(25 * out_cubic(seg(t, .1, 1.2)))); title(h, 180, 142, f"{n}만 마리", GOLD[1], 2)
def o_map(h, t): lines(h, t, 2.7, "인천 옹진군", "연평도", GOLD[1]); v = M("inc"); K3.tag(h, ep.at(t, *v.px(*YP, .2)), (40, 412), "연평도(위치 표시)"); K3.tag(h, ep.at(t, *v.px(*INC, .2)), (232, 250), "인천") if t < 4.0 else 0
def o_fish(h, t):
    if t < 8:
        title(h, 180, 112, "어린 참조기 길이", CREAM[1], 1); r = title(h, 160, 142, str(int(round(9 * out_cubic(seg(t, 6.4, 7.4))))), GOLD[1], 3, w=3); title(h, r[2] + 44, r[3] - 26, "cm 안팎", CREAM[2], 1); px.en_out(h, 180, r[3] + 6, "어린 참조기 길이")
        if t > 6.3:
            d = ImageDraw.Draw(h); u = out_cubic(seg(t, 6.3, 7.4)); x0, x1 = 34, 34 + 258 * u; y = 446
            for w, c in ((5, INK), (1, GOLD[1])): d.line([x0, y, x1, y], fill=c, width=w); [d.line([x0 + 258 * k / 9, y - (8 if k % 9 == 0 else 4), x0 + 258 * k / 9, y], fill=c, width=w) for k in range(10) if k / 9 <= u + .01]
    else: title(h, 180, 112, "해마다 이어 온 방류", CREAM[1], 1); r = title(h, 160, 142, str(2000 + int(round(13 * out_cubic(seg(t, 8, 8.8))))), GOLD[1], 2); title(h, r[2] + 28, r[3] - 24, "년부터", CREAM[2], 1); px.en_out(h, 180, r[3] + 6, "해마다 이어 온 방류")
def o_pasi(h, t):
    if t < 14.4: lines(h, t, 11.1, "목표는 다시 살리기", "조기 파시", GOLD[1])
    else: lines(h, t, 14.5, "고기 떼 따라 선 시장", "바다 위 시장", CREAM[2])
    px.tag(h, (18, 446), "옛 파시 상상도")
def o_trade(h, t):
    if t < STAMP: lines(h, t, 17.7, "봄 조기철이면", "전국에서", CREAM[2])
    else: lines(h, t, STAMP, "우리나라에서", "가장 큰 파시", GOLD[1])
    px.tag(h, (18, 446), "옛 파시 상상도")
def o_gone(h, t): lines(h, t, 24.2, "조기가 사라지자", "파시도 끊겼다", K[4])
def o_crab(h, t): lines(h, t, 27.1, "지금 섬의 큰 벌이는", "꽃게잡이", GOLD[1])
# ---------------- 참여형 ----------------
ANS, N = 6.9, dict(mp=3.2, fs=5.6, pa=12.2, pb=15.2, ta=18.2, tb=21.2, go=23.8, cr=26.4, en=28.9); TWO = ("조기", "꽃게")
@lru_cache(None)
def CRAB(w=136):
    """꽃게만 오려 낸 그림"""
    q, mk, cls, _ = ep.spr("crab", grime=.10); q = PP.grade(q, CRABC); a = np.array(q); m = mk & (YS > 262) & (YS < 486) & (XS > 30) & (XS < 330) & ~np.isin(cls, ("wood", "mustard", "gun", "asph"))
    from scipy.ndimage import label, binary_dilation
    ink = (a[..., :3] == INK).all(-1); run = np.ones_like(ink); [np.logical_and(run, np.roll(ink, k, 1), out=run) for k in range(12)]; bar = np.zeros_like(ink); [np.logical_or(bar, np.roll(run, -k, 1), out=bar) for k in range(12)]; mk = mk & ~(bar & (YS < 330)); m = binary_dilation(m & mk) & mk; lb, n = label(m); m = lb == np.argmax(np.bincount(lb[lb > 0])) if n else m; a[~m, 3] = 0; ys, xs = np.where(m); q = Image.fromarray(a).crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); return q.resize((w, int(q.height * w / q.width)), Image.NEAREST)
def s_last(t):
    im = L.deep(t, 40, dx=t * 24); im = school(im, t, 30, 3, 24, 230, 560, 22, .75); im = school(im, t, 14, 8, 46, 440, 600, 38, .5); f = HERO(int(t * 9) % 8); f = f.resize((150, int(f.height * 150 / f.width)), Image.NEAREST); im = stick(im, f, 88 + 3 * math.sin(t * .9), 322 + 7 * math.sin(t * 1.6)); im = stick(im, CRAB(128), 226 + 4 * math.sin(t * 1.3), 332 + 4 * math.sin(t * 2.3)); im = L.bubbles(im, t, 226, 470, 210, 12, 14, 7, 30); return L.bubbles(im, t, 60, 560, 210, 12, 14, 5, 34)
def s_who(t):
    """답 전: 물고기 떼가 까만 그림자로만 보인다"""
    q = t - .4; im = s_fish(q)
    if t >= ANS: return im
    a = np.array(im); m = (a != np.asarray(L.deep(q, 40, dx=q * 24))).any(-1); a[m] = np.where((BT[m] < .18)[:, None], K[0], INK); return Image.fromarray(a)
def two(h, t, t0, hot, y=440, on=False): [V.badge(h, 84 + 138 * i, y + 4 * math.sin(t * 1.8 + i), str(i + 1), t, t0 + i * .15, 2, ("out" if i else "win") if on else "hot" if hot == i else "", ANS + .12 * i, s) for i, s in enumerate(TWO)]
def o_hide(h, t): V.ask(h, t, -1, "바다에 25만 마리를", "쏟았다, 정체는?"); V.timer(h, t, 1.1, 3.1); [V.badge(h, 82, 376 + 56 * i, str(i + 1), t, -1, 2, "hot" if V.turn(t, .8, 2, .42) == i else "", 0, s) for i, s in enumerate(TWO)]
def o_mapb(h, t): o_map(h, t); t > 3.5 and px.tag(h, (20, 447), "보너스: 연평도는 섬이 몇 개? 답은 댓글")
def o_ans(h, t):
    if t < 8.3:
        if t < ANS: lines(h, t, N["fs"] + .1, "물속에서 정체 확인", "정체는?", CREAM[2])
        else: lines(h, t, ANS, "정답은 1번, 어린", "참조기", GOLD[1]); V.stamp(h, 84, 394, "정답", t, ANS + .15)
        two(h, t, N["fs"] + .1, V.turn(t, N["fs"] + .2, 2, .2), 446, t > ANS)
    elif t < 10.3: o_fish(h, t - 2.0) if t < 10 else o_fish(h, 7.99)
    else: o_fish(h, t - 2.3)
def o_pa(h, t): V.step(h, t, 11.0, 1, "왜 풀었나?", 1.0); t >= 12.1 and lines(h, t, 12.1, "목표는 다시 살리기", "조기 파시", GOLD[1]); px.tag(h, (18, 446), "옛 파시 상상도")
def o_pb(h, t): V.step(h, t, 14.4, 2, "파시가 뭐야?", 1.0); t >= 15.4 and lines(h, t, 15.4, "고기 떼 따라 선 시장", "바다 위 시장", CREAM[2]); px.tag(h, (18, 446), "옛 파시 상상도")
def o_go(h, t): V.step(h, t, 24, 3, "왜 끊겼나?", 1.0); t >= 25.05 and lines(h, t, 25.05, "조기가 사라지자", "파시도 끊겼다", K[4])
def o_last(h, t): V.ask(h, t, N["en"] + .15, "오늘 밥상에 하나만", "몇 번?"); two(h, t, N["en"] + .6, V.turn(t, N["en"] + 1.2, 2, .7))
P = lambda fn, cam, o, n0, n1, o0, o1: V.pace(ep, (0, fn, cam, o), n0, n1, o0, o1)
ep.scenes = [(0, s_hide, c_pour, o_hide), P(s_map, c_map, o_mapb, N["mp"], N["fs"], 2.6, 5.2), (N["fs"], s_who, lambda t: c_fish(t - .4), o_ans), P(s_pasi, c_pasi, o_pa, N["pa"], N["pb"], 11, 14.4), P(s_pasi, c_pasi, o_pb, N["pb"], N["ta"], 14.4, 17.6), P(s_trade, c_trade, o_trade, N["ta"], N["tb"], 17.6, STAMP), P(s_trade, c_trade, o_trade, N["tb"], N["go"], STAMP, 24), P(s_gone, c_gone, o_go, N["go"], N["cr"], 24, 27), P(s_crab, c_crab, o_crab, N["cr"], N["en"], 27, 29.6), (N["en"], s_last, lambda t: (180, 330, 1.14 - .12 * out_cubic(seg(t, N["en"], N["en"] + 1)) + .04 * seg(t, 30, T)), o_last)]
ep.shakes = [(ANS, 2), (N["tb"], 3)]; CAPS = ep.caps; _f = ep.frame
def _fr(t): return _f(t)
frame = ep.frame = V.cover(_fr, lambda h, t: [V.badge(h, 86 + 142 * i, 424, str(i + 1), k=3, label=s) for i, s in enumerate(TWO)])
OLD = [(0.0, "whoosh_soft"), (0.05, "pop_low")] + [(0.2 + i * 0.1, "tick") for i in range(10)] + [(1.2, "clank"), (2.6, "blip"), (3.4, "blip_soft"), (3.6, "blip"), (4.0, "blip_soft"), (4.2, "whoosh_rise"),
       (5.2, "pop_low"), (5.4, "whoosh_soft"), (6.0, "pop_8bit")] + [(6.6 + i * 0.09, "tick") for i in range(9)] + [(7.4, "coin_get"),
       (8.0, "pop_low")] + [(8.05 + i * 0.06, "tick") for i in range(13)] + [(8.8, "clank"), (9.6, "blip"), (10.8, "whoosh_soft"), (11.0, "pop_low"),
       (14.4, "pop_low"), (15.0, "pop_8bit"), (15.0, "whoosh_soft"), (17.6, "blip"), (17.8, "whoosh_soft"), (18.4, "whoosh_soft"), (19.0, "whoosh_soft"), (STAMP, "hit_crunch"), (STAMP + 0.02, "boom"),
       (23.8, "whoosh_soft"), (24.0, "pop_low"), (24.6, "buzz_down"), (26.8, "whoosh_soft"), (27.0, "pop_low"), (27.4, "clank"), (27.6, "pop_8bit"), (29.6, "whoosh_soft"), (30.2, "pop_low"), (30.7, "jingle_up"), (31.2, "blip")]
F = lambda n0, n1, o0, o1: V.pacefx(OLD, n0, n1, o0, o1)
SFX = [(0, "whoosh_soft"), (.05, "pop_low"), (.4, "blip"), (.8, "blip")] + V.think(1.1, 3.1) + F(3.2, 5.6, 2.6, 5.2) + [(5.6, "whoosh_soft"), (5.7, "pop_low"), (6.1, "tick"), (6.4, "tick"), (6.65, "tick")] + V.win(ANS) + V.out(ANS + .15) + [(8.3, "pop_low")] + [(8.6 + i * .09, "tick") for i in range(9)] + [(9.5, "coin_get"), (10.3, "pop_low")] + [(10.35 + i * .06, "tick") for i in range(13)] + [(11.3, "blip"), (11.9, "whoosh_soft"), (12.2, "pop_low"), (13.2, "pop_low"), (14.2, "blip_soft"), (15.2, "pop_low"), (16.2, "pop_low"), (17.2, "pop_8bit")] + F(18.2, 23.8, 17.6, 24) + [(23.8, "pop_low"), (24.5, "buzz_down"), (24.75, "pop_low"), (25.8, "whoosh_soft")] + F(26.4, 28.9, 27, 29.6) + [(28.9, "whoosh_soft"), (29.05, "pop_low"), (29.5, "blip"), (29.65, "blip")] + [(30.1 + i * .7, "blip_soft") for i in range(5)] + [(33.4, "whoosh_rise")]
if __name__ == "__main__": ep.run(SFX, "ocean")
