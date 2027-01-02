"""MD179 어뢰 한 발로 순양함이 가라앉았다고? (자랑스러운 실화, 픽셀 v3, 36.0초, 곡 blast). 3D는 mil/assets_px_oneshot.py → px3/MD179
흐름(마디 1.714초): 물기둥(0) → 물속의 크기 차이(1) → 퇴역한 표적함(2) → 1만 톤 넘는 강철(4) → 이천함(6) → 숨 고르기·몇 발?(8) → 어뢰 한 발(10) → 두 번째 터짐: 두 동강(11) → 바닷속으로(13) → 길이 비교(15)·환호(16) → 구호 셋(17) → 해 뜨는 바다(19)
지킬 것: 퇴역한 표적함·훈련을 둘째 자막에. 27분은 한 곳 확인이라 쓰지 않는다. 쏜 거리·어뢰 성능·'미국도 놀랐다'·최강·국기·함번·소리 글자 없음. 어뢰가 배를 부수는 원리는 설명하지 않는다.
사용: python -X utf8 mil/px_md179.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD179)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
from px_kit3 import *
import px_tone, px_ppl as PP, px_sci_mat as SMT; SMT.setup()
import px_vote as V, px_beat
px.SAFE = True; px_tone.plate()
SD = ((56, 70, 86), (112, 130, 144), (160, 178, 188)); L.MATC.update(hull=(.46, .52, .60), side=(.40, .52, .66), subm=(.16, .20, .26)); L.RAMP.update(hull=((56, 70, 86), (112, 130, 144), (196, 208, 210)), side=SD, subm=((20, 28, 38), (48, 62, 76), (108, 126, 138)))
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 36.0; BGM = "blast"
B = px_beat.Beat(BGM); B.mix(); ep = Ep(ID, T, D, colors=60); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
RD, NV, GR = L.RED, (46, 92, 150), (30, 116, 92)
KEYS = "abcdefghijklm"; TS = {k: px_beat.fr(B.bar(b)) for k, b in zip(KEYS, (0, 1, 2, 4, 6, 8, 10, 11, 13, 15, 16, 17, 19))}; NF = dict(a=22, b=22, c=42, d=42, e=42, f=42, g=21, h=42, i=42, j=21, k=21, l=42, m=42); TE = {k: ([*TS.values()] + [T])[i + 1] for i, k in enumerate(KEYS)}
ix = lambda n, t: max(0, min(NF[n] - 1, int((t - TS[n]) * 12.25 + 1e-6)))
# ---------------- 바다 위 ----------------
back = lru_cache(16)(lambda hz, drift, seed: L.sky(hz, seed, drift=drift))
@lru_cache(12)
def lay(n):
    """3D 한 장 → (물 자리를 뚫은 그림, 물 자리, 물 위 그림자, 물체 자리)"""
    im, cls, lit = L.toon3(D, n, bands=(.38, .74), grime=.06); a = np.array(im); s = (cls == "soil") & (a[..., 3] > 0); a[s, 3] = 0; return Image.fromarray(a), s, s & (lit < .40), a[..., 3] > 0
def sea(k, t, flow=-3, seed=3, tint=None, sun=300, far=0):
    n = K0(k, ix(k, t)); q, s, sh, m = lay(n); hz = int(clamp(A(n)["hz"][1], 1, H)); im = back(max(60, hz), int(t * 6), seed).copy()
    if far: im = L.ridge(im, hz, far, 9, (K[1], K[2], K[2]))
    im = L.ocean(im, hz, t, dx=t * flow, sun=sun, swell=1.0, shade=sh); im.paste(q, (0, 0), q)
    if tint: a = np.asarray(im).astype(float) * np.array(tint[0]) + np.array(tint[1]); im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    return im, A(n), m
def line(a, p, m): return [a[f"{p}{i:02d}"][:2] for i in range(m)]
def skirt(im, a, t, r=3.4, m=12):
    w = line(a, "wl", m); return L.foam(im, [(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + 1, r * (.8 + .4 * math.sin(i * 1.7 + t * 3))) for i, ((x0, y0), (x1, y1)) in enumerate(zip(w, w[1:])) for u in (0, .33, .66)], t)
# ---------------- 물속 ----------------
SEAB = np.array((18, 62, 104), float)
def under(k, t, surf=-40, dx=0.0, mixb=.18, seed=80):
    n = K0(k, ix(k, t)); im = Image.fromarray((np.asarray(L.deep(t, surf, seed, dx).convert("RGB")) * 1.22 + np.array((4, 16, 26))).clip(0, 255).astype(np.uint8)); q = PP.seq(D, n); a = np.array(q); m = a[..., 3] > 0; dp = np.clip((YS - 120) / 560, 0, 1)[..., None] * .22 + mixb; ca = np.clip(L.fbm((XS + YS * .35) / 15 + t * .9, YS / 11 - t * .6, 31, 3) - .56, 0, 1)[..., None] * 150 * np.clip(1 - YS / 620, 0, 1)[..., None]
    rgb = a[..., :3] * 1.22 * (1 - dp) + SEAB * dp + ca * np.array((.55, .9, 1.0)) * (a[..., :3].max(-1) > 60)[..., None]; a[..., :3] = rgb.clip(0, 255).astype(np.uint8); q = Image.fromarray(a); im.paste(q, (0, 0), q); return im, A(n), m
def trail(im, x, y, t, dx, dy, n=34, seed=3, r1=5, spread=16):
    """뒤로 흩어지는 거품 꼬리: (x, y)에서 (dx, dy) 쪽으로"""
    d = ImageDraw.Draw(im); rn = np.random.default_rng(seed).random((n, 4))
    for g in rn:
        u = (g[0] + t * 1.5) % 1; X = x + dx * u + (g[1] - .5) * spread * 2 * u; Y = y + dy * u + (g[2] - .5) * spread * 2 * u; r = 1 + r1 * g[3] * (.35 + .65 * u); d.ellipse([X - r, Y - r, X + r, Y + r], fill=(112, 190, 214) if g[3] < .5 else None, outline=(206, 238, 240)); d.point((X + 1, Y - 1), fill=(250, 252, 246))
    return im
# ---------------- 장면 ----------------
def sA(t):
    im, a, m = sea("a", t, -4, 3, sun=250); x, y = a["hit"][:2]; im = skirt(im, a, t, 4.6); u = t - TS["a"]
    im = L.spray(im, x + 46, y + 10, 30, 150, .55 + u * .62, t, 9, .30); im = L.spray(im, x - 44, y + 12, 32, 170, .50 + u * .60, t, 4, -.28); im = L.spray(im, x, y + 14, 62, 330, .62 + u * .50, t, 6)
    return L.foam(im, [(x + k * 17, y + 14 + 3 * math.sin(k + t * 7), 13 - abs(k) * .9) for k in range(-9, 10)], t, 8), m
def sB(t):
    im, a, m = under("b", t, 60); p = a["prop"]; im = trail(im, p[0], p[1], t, -70, 10, 26, 3, 3, 9); return L.airbub(im, [((j * 83) % 360, 640 - ((t * 60 + j * 71) % 640), 1 + j % 3) for j in range(18)], t), m
def sC(t):
    im, a, m = sea("c", t, -2, 6, ((.92, .98, 1.06), (0, 2, 8)), sun=60, far=16); return skirt(im, a, t, 2.6), m
def sD(t):
    im, a, m = sea("d", t, -3, 8, sun=330); return skirt(im, a, t, 6.5), m
def sE(t):
    im, a, m = under("e", t, -60, t * 30, .16); p = a["prop"]; im = trail(im, p[0], p[1], t, -60, -16, 24, 5, 3, 10); return L.airbub(im, [((j * 97) % 360, 640 - ((t * 46 + j * 67) % 640), 1 + j % 4) for j in range(20)], t), m
@lru_cache(24)
def room(n, mode):
    im = Image.new("RGB", (W, H), (40, 52, 58)); q = PP.seq(D, n); im.paste(q, (0, 0), q); a = np.asarray(im).astype(float)
    if mode: lum = a.mean(-1, keepdims=True); a = a * np.array((.90, .62, .58)) + lum * np.array((.04, .0, .04)) + np.array((2, 0, 8))      # 붉은 조명
    return Image.fromarray(a.clip(0, 255).astype(np.uint8)), np.asarray(q)[..., 3] > 0
def sF(t):
    im, m = room(K0("f", ix("f", t)), 1); a = A(K0("f", ix("f", t))); g = .5 + .5 * math.sin(t * 2.6); e = np.asarray(im).copy(); v = np.clip((np.hypot((XS - 180) / 230, (YS - 330) / 300) - .62) * 1.6, 0, 1) * (.75 + .25 * g) > BT + .05; e[v] = (e[v] * .55).astype(np.uint8); im = Image.fromarray(e); d = ImageDraw.Draw(im)
    u = (t * .8) % 1; x, y = a["hb"][0] + 58, a["hb"][1] - 24 + 52 * u * u; d.ellipse([x - 3, y - 4, x + 3, y + 4], fill=(150, 190, 226), outline=INK); return L.dust(im, t, 24, 5, 180, 620, -8, ((226, 130, 110), (180, 96, 96), (240, 190, 160))), m
def sG(t):
    im, a, m = under("g", t, 30, t * 120, .20); p, q = a["tail"], a["nose"]; dx, dy = p[0] - q[0], p[1] - q[1]; r = math.hypot(dx, dy) or 1; im = trail(im, p[0], p[1], t, dx / r * 130, dy / r * 130, 46, 7, 7, 18); return L.streaks(im, q[0], q[1], 90, 180, 16, 150, 330, int(t * 15), (Q[3], Q[2])), m
def sH(t):
    im, a, m = sea("h", t, -3, 3, sun=300); u = t - TS["h"]; x, y = a["gap"][:2]; w0, w1 = a["w0"], a["w1"]; im = L.foam(im, [(w1[0] + (w0[0] - w1[0]) * k / 26, w1[1] + (w0[1] - w1[1]) * k / 26 + 2, 4 + 2 * math.sin(k * 1.3 + t * 4)) for k in range(27)], t)
    if u < 2.6: im = L.spray(im, x + 40, y + 12, 34, 190, .42 + u * .78, t, 9, .34); im = L.spray(im, x - 40, y + 12, 34, 200, .42 + u * .74, t, 4, -.34); im = L.spray(im, x, y + 14, 58, 360, .40 + u * .66, t, 6)
    k = min(1, u / 1.2); return L.foam(im, [(x + j * (9 + 9 * k), y + 12 + 4 * math.sin(j + t * 7), 15 - abs(j) * .9) for j in range(-10, 11)], t, 8), m
def sI(t):
    im, a, m = under("i", t, -30, 0, .22, 84); 
    for j, k in enumerate(("cf", "cb")): x, y = a[k][:2]; im = trail(im, x, y, t, 26 * (1 if j else -1), -240, 46, 11 + j, 6, 26); im = L.airbub(im, [(x + 18 * math.sin(i * 2.3 + t * 2), y - ((t * 130 + i * 37) % 330), 1 + i % 5) for i in range(18)], t)
    return im, m
def sJ(t):
    im, a, m = sea("j", t, -2, 3, sun=-900); return im, m
def sK(t):
    im, m = room(K0("k", ix("k", t)), 0); return L.dust(im, t, 30, 5, 150, 620, 22, (GOLD[2], CREAM[2], L.RED)), m
PT = [px_beat.fr(B.bar(17)), px_beat.fr(B.bar(17) + .857), px_beat.fr(B.bar(18))]
def sL(t):
    n = K0("l", ix("l", t)); im, m = room(n, 0); im = im.copy(); a = A(n)
    pl = np.zeros((H, W), bool)                                                                          # 빛은 이미 걸린 철판 위에만
    for k, t0 in enumerate(PT):
        u = t - t0
        if u >= 0: (x0, y0), (x1, y1) = a[f"l{k}"][:2], a[f"r{k}"][:2]; pl |= (XS > x0 - 9) & (XS < x1 + 9) & (YS > y0 - 12) & (YS < y1 + 12)
        if 0 <= u < .4: x, y = a[f"p{k}"][:2]; im = L.debris(im, u, 26, x, y + 34, 5 + k, cols=(GOLD[2], CREAM[2], GOLD[1]))
    return L.dust(im, t, 20, 5, 150, 620, -10, (CREAM[1], S[1], CREAM[2])), pl
def sM(t):
    im, a, m = sea("m", t, -12, 5, ((1.05, .99, .94), (4, 2, 0)), sun=250); w = line(a, "wl", 12); im = L.foam(im, [(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + 1, 4.4 + .35 * i) for i, ((x0, y0), (x1, y1)) in enumerate(zip(w, w[1:])) for u in (0, .33, .66)], t); x, y = w[-1]; dx = 1 if w[-1][0] > w[0][0] else -1
    return L.foam(im, [(x + dx * 6, y - 3 - 3 * math.sin(t * 2.6), 11), (x + dx * 14, y + 3, 9), (x - dx * 8, y, 10)] + [(w[0][0] - dx * i * 11, w[0][1] + 3 + i * 1.4, 7 - i * .25) for i in range(14)], t, 3), m
FN = dict(a=sA, b=sB, c=sC, d=sD, e=sE, f=sF, g=sG, h=sH, i=sI, j=sJ, k=sK, l=sL, m=sM)
SHN = dict(a=((20, 210, 300, 470), [("top", 0, 0)]), b=((0, 200, 300, 470), [("sub", 0, 0)]), c=((20, 220, 300, 460), [("top", 0, 0), ("mid", 0, 0)]), d=((0, 200, 320, 470), [("bow", 0, 0)]), e=((10, 210, 320, 480), [("sail", 0, 0), ("bow", 0, 0)]), g=((40, 200, 330, 480), [("nose", 0, 0)]), h=((10, 200, 330, 470), [("bow", 0, 0), ("st", 0, 0)]), i=((20, 200, 320, 480), [("bf", 0, 0)]), j=((20, 200, 320, 480), [("sb", 0, 0), ("cb", 0, 0)]), l=((20, 200, 330, 480), [("l0", 0, 0), ("r1", 0, 0), ("l2", 0, 0)]), m=((10, 200, 320, 470), [("sail", 0, -30), ("bow", 0, 0)]))
def scene(k):
    def f(t):
        im, m = FN[k](t)
        if k not in SHN: return im
        box_, P = SHN[k]; a = A(K0(k, ix(k, t))); pts = [(int(clamp(a[q][0] + dx, 24, 330)), int(clamp(a[q][1] + dy, 210, 470))) for q, dx, dy in P if q in a and (k != "l" or t >= PT[int(q[1])])]
        return B.shine(im, t, (0, 190, 360, 560), pts, mask=m)          # 상자는 넉넉히, 빛은 주인공 자리(mask)에만
    return f
# ---------------- 글자(고정층) ----------------
def card(h, t, no, t0, small, large, c=INK):
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
Tc, Td, Te, Tf, Tg, Th, Ti, Tj, Tk, Tl, Tm = (TS[k] for k in "cdefghijklm")
def oA(h, t): V.ask(h, t, -1, "어뢰 한 발로", "순양함이 침몰?")
def oC(h, t): card(h, t, 1, Tc, "1999년 3월 훈련", "퇴역한 표적함", NV)
def oD(h, t): card(h, t, 2, Td, "길이는 180m 이상", "무게는 1만 톤 이상", RD)
def oE(h, t): card(h, t, 3, Te, "그 앞의 작은 잠수함", "이천함", GR)
def oF(h, t): V.ask(h, t, Tf, "순양함을 가라앉히려면", "몇 발?"); V.timer(h, t, Tf + .85, Tg - .06); w = V.turn(t, Tf + .5, 2, .6); V.badge(h, 84, 446, "1", t, Tf + .2, 2, "hot" if w == 0 else "", label="한 발"); V.badge(h, 226, 446, "2", t, Tf + .36, 2, "hot" if w == 1 else "", label="어림없다")
def oG(h, t): card(h, t, 4, Tg, "이천함이 쏜 어뢰는", "단 한 발", RD)
def oH(h, t): card(h, t, 5, Th, "정말 한 발!", "두 동강 난 선체", RD)
def oI(h, t): card(h, t, 6, Ti, "1만 톤 넘는 배가", "바닷속으로", NV)
def oJ(h, t): card(h, t, 7, Tj, "길이로 보면", "3분의 1도 안 된다", GR); t > Tj + .5 and px.tag(h, (20, 448), "자랑스러운 실화는 프로필에")
def oK(h, t): oJ(h, t)
def oL(h, t): card(h, t, 8, Tl, "한 발 쏘고 한 발 맞혀", "한 척 격침", RD)
def oM(h, t): V.ask(h, t, Tm, "이 한 발에", "한 단어만?")
OF = dict(a=oA, b=oA, c=oC, d=oD, e=oE, f=oF, g=oG, h=oH, i=oI, j=oJ, k=oK, l=oL, m=oM)
def zm(k): a, b = TS[k], TE[k]; return B.cam(lambda t: (180, 335, 1.02 + .05 * in_out(seg(t, a, b))), .55 if k in "fkl" else .8)
ep.scenes = [(TS[k], scene(k), zm(k), OF[k]) for k in KEYS]; ep.blend = .034                          # 센 북에 딱 맞춰 바뀌게 섞지 않는다
SLAM = [(Td, Td + 1.68, 172, 250, "180 m+", GOLD[2], 3), (px_beat.fr(B.bar(5)), Te - .1, 172, 250, "10,000 t+", GOLD[2], 2), (px_beat.fr(B.bar(7)), Tf - .1, 172, 250, "1,200 t", GOLD[2], 3), (Th, Th + 1.55, 172, 268, "1", GOLD[2], 6)]
SFX = [(0, "boom"), (.5, "whoosh_soft"), (TS["b"], "whoosh_rise"), (TS["b"] + .8, "radar_ping"), (Tc, "whoosh_soft"), (Tc + 1.7, "blip_soft"), (Td, "hit_crunch"), (B.bar(5), "clank"), (Te, "whoosh_soft"), (Te + .6, "radar_ping"), (B.bar(7), "clank"), (Tf, "whoosh_soft"), (Tf + .2, "pop_8bit"), (Tf + .36, "pop_8bit")] + [(Tf + .9 + .42 * k, ("radar_ping", "tick")[k % 2]) for k in range(6)] + [(Tg, "whoosh_rise"), (Tg + .5, "lock_beep"), (Tg + 1.0, "lock_beep"), (Th, "boom"), (Th + .4, "hit_crunch"), (Th + 1.7, "clank"), (Ti, "whoosh_soft"), (Ti + 1.2, "buzz_down"), (Tj, "pop_low"), (Tj + .5, "coin_get"), (Tk, "fanfare_short"), (PT[0], "clank"), (PT[1], "clank"), (PT[2], "clank"), (PT[2] + .9, "blip_soft"), (Tm, "whoosh_rise"), (Tm + .3, "jingle_up"), (Tm + 1.9, "blip_soft"), (Tm + 2.7, "blip_soft")]; SFX.sort()
def base(t):
    """그림에만 박자 효과를 주고 글자는 그 위에 또렷하게 얹는다"""
    k = [q for q in KEYS if t >= TS[q] - 1e-6][-1]; a = A(K0(k, ix(k, t))); p = a.get(dict(a="hit", h="gap", e="sail", d="bow").get(k, ""), (180, 335))
    out = B.fx(ep.shot(t), t, int(clamp(p[0], 90, 270)), int(clamp(p[1], 260, 420))); out = B.slam(out, t, SLAM) if px.BRAND else out; return px.hud(px.overlay(out, t, OF[k]) if px.BRAND else out, t, ep.caps)
def frame(t): return px.dissolve(base(t), base(0), seg(t, T - .2, T)) if t > T - .2 else base(t)       # 끝 → 첫 화면

# ---------------- 점검 도구(그대로 둔다) ----------------
def _look(t):
    try: return px.safe_view(frame(t)).resize((W, H), 0)
    except Exception as e: return f"{t}초: {type(e).__name__} {str(e)[:160]}"
def _lab(k):
    r = []; bl = Image.new("RGB", (W, H), (90, 90, 90))
    for i in range(k, int(T * 30), 4):
        try: px.overlay(bl.copy(), i / 30, ep.sc(i / 30)[3])
        except Exception as e: r.append(f"{i / 30:.2f}초 {str(e)[:120]}")
    return r
def _sheet(R, f, c=6):
    [print(r) for r in R if isinstance(r, str)]; R = [r for r in R if not isinstance(r, str)]; os.makedirs(f"out/{ID}", exist_ok=True)
    if R: s = Image.new("RGB", (366 * min(c, len(R)), 646 * -(-len(R) // c))); [s.paste(r, (i % c * 366, i // c * 646)) for i, r in enumerate(R)]; s.save(f"out/{ID}/{f}"); print(f"out/{ID}/{f}")
def _video(ts):
    import subprocess as sp
    v = f"out/{ID}/{ID}.mp4"; go = lambda *a: ["ffmpeg", "-loglevel", "error", *a, "-vf", "scale=360:640:flags=neighbor", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]; n = W * H * 3
    _sheet([Image.frombytes("RGB", (W, H), sp.run(go("-ss", str(t), "-i", v, "-frames:v", "1"), capture_output=True).stdout) for t in ts], "video.png"); p = sp.Popen(go("-i", v), stdout=sp.PIPE); B, F, k = [], [], 0
    while len(b := p.stdout.read(n)) == n:
        B = (B + [np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.int16)])[-3:]; k += 1
        if len(B) == 3: F.append((float(((np.abs(B[1] - B[0]).max(-1) > 40) & (np.abs(B[2] - B[0]).max(-1) < 12)).mean() * 100), round((k - 2) / 30, 2)))
        if min(B[-1][:, 0].max(), B[-1][:, -1].max(), B[-1][0].max(), B[-1][-1].max()) < 14: print("화면 끝이 검다:", round((k - 1) / 30, 2), "초")
    print("깜빡임 % 큰 순서(4 넘으면 그 순간을 연속 프레임으로 볼 것):", [(round(a, 1), t) for a, t in sorted(F, reverse=True)[:6]])
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor as Pool
    a = sys.argv; ts = [float(x) for x in a[2:]]
    if "--look" in a:
        with Pool(3) as p: _sheet(list(p.map(_look, ts)), "look.png")
    elif "--labels" in a:
        with Pool(4) as p: R = sum(p.map(_lab, range(4)), [])
        print(f"글자 문제 {len(R)}곳", *R[:12], sep="\n")
    elif "--video" in a: _video(ts)
    else: px.render_video(frame, T, f"out/{ID}", ID, SFX, (), bgm=BGM, only=ts if "--preview" in a else None); print("done", ID)
