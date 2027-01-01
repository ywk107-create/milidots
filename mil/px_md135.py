"""MD135 영점사격 (군대 공감 원리, 픽셀 v3 밝은 톤, 35.4초 참여형) → out/MD135/MD135.mp4 + contact.png
사용: python mil/px_md135.py [--still 초 … | --preview 초 …]   (3D 층은 mil/assets_px_zero.py, 첫·끝 장면은 mil/assets_px_zerofun.py(f·w) → px3/MD135)
흐름(가운데는 옛 33.8초판 시각 그대로 그리고 V.pace가 새 시각에 맞춘다): 표적 셋에 구멍이 뚫린다, 영점은 몇 번 만에?(투표, 정답 없음) → 옆에서: 곧은 조준선과 휘는 탄도 → 조준구 확대 → 두 번 가로지름·영점 → 표적지 3발·탄착군
→ 가늠쇠·가늠자 조정 → 다시 3발 → 구멍 숭숭 난 표적지를 들고 또 가던 사람 → 같은 질문 → 첫 장면. 선과 휘어짐은 크게 과장한 개략 그림."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import px
import px_tone; px_tone.day()
from px_kit3 import *
import px_vote as V, px_ppl as PP, px_tank_mat as TK; PP.setup(); TK.setup()
px.SAFE = True
D = "px3/MD135"; T = 35.4; TO = 33.8; ep = Ep("MD135", T, D, colors=32); A = ep.anc
z = lambda t, a, b, z0, z1, d=.8: z0 - (z0 - 1) * out_cubic(seg(t, a, a + d)) + (z1 - 1) * in_out(seg(t, a + d, b))

@lru_cache(None)
def backdrop(hz, seed=5):
    im = L.sky(hz, seed).copy(); im = L.ridge(im, hz, 48, 15, (K[1], K[2], K[3])); return L.ridge(im, hz, 22, 21, (K[0], K[1], K[2]), 40, 40)
def base(n):
    hz = max(100, min(470, int(A(n)["hz"][1]) + 1)); return ep.over(backdrop(hz).copy(), n, hz=hz)
def breeze(im, t, y0=250, y1=600): return L.dust(im, t, 24, 5, y0, y1, -20, (K[5], CREAM[1], E[2]))
def front(im, t, y): return L.meadow(im, t, y, 3, t * 5)

# ---------------- A) 사로의 엎드려쏴 ----------------
def hero(t):
    im = base("hero"); return front(breeze(im, t), t, 596)

# ---------------- B) 옆에서: 조준선과 탄도 ----------------
SA = A("side"); SG, MZ, TG = SA["sight"], SA["muz"], SA["tg"]; H_ = 66
def sl(u): return (SG[0] + (TG[0] - SG[0]) * u, SG[1] + (TG[1] - SG[1]) * u)
def traj(u): return (MZ[0] + (TG[0] - MZ[0]) * u, MZ[1] + (TG[1] - MZ[1]) * u - 4 * H_ * u * (1 - u))
def stroke(d, P, c, w=2):
    if len(P) > 1: d.line(P, fill=INK, width=w + 4, joint="curve"); d.line(P, fill=c, width=w, joint="curve")
def bullet(d, u):
    x, y = traj(u); x2, y2 = traj(max(0, u - .03)); d.line([x2, y2, x, y], fill=INK, width=7); d.line([x2, y2, x, y], fill=GOLD[1], width=4); d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=CREAM[2], outline=INK)
def side(t):
    im = base("side"); d = ImageDraw.Draw(im); eye = out_cubic(seg(t, 2.9, 3.8))
    if t < 5.8:                                                                                                  # 조준선
        stroke(d, [sl(0), sl(eye)], L.RED, 3); px.dotted(d, [sl(eye * q / 40) for q in range(41)], 1, CREAM[2], 4, 6, t * 30)
    elif t < 8.8:                                                                                                # 휘는 탄도
        stroke(d, [sl(0), sl(1)], L.RED, 2); u = seg(t, 6.0, 7.8) * 1.14; stroke(d, [traj(u * q / 40) for q in range(41)], GOLD[1], 3); bullet(d, min(1.14, u) if t < 7.8 else (t * .9) % 1.14)
    else:
        stroke(d, [sl(0), sl(1.12)], L.RED, 2); u = in_out(seg(t, 11.9, 13.8)) * 1.14 if t < 15 else 1.14
        stroke(d, [traj(u * q / 50) for q in range(51)], GOLD[1], 3); bullet(d, u if t < 13.8 else (t * .8) % 1.14)
        cross = next(q / 200 for q in range(1, 200) if traj(q / 200)[1] <= sl((traj(q / 200)[0] - SG[0]) / (TG[0] - SG[0]))[1])
        for k, q in enumerate((cross, 1.0)):
            if u >= q or t >= 15:
                x, y = traj(q); r = 8 + int(2 * math.sin(t * 7 + k * 2)); d.ellipse([x - r, y - r, x + r, y + r], outline=INK, width=4); d.ellipse([x - r, y - r, x + r, y + r], outline=CREAM[2], width=2)
    return front(breeze(im, t), t, 560)

# ---------------- C) 조준구 가까이 ----------------
RF = A("sight"); FR, RR, MU = RF["front"], RF["rear"], RF["muz"]
def shop(t):
    hz = 430; im = backdrop(hz, 11).copy(); g = np.clip(YS - hz, 3, None); im = put(im, L.steps(np.clip(L.fbm((XS - 180) / g * 9 + 40, 900 / g, 12) * 1.3 - .15, 0, 1), E, .6), YS >= hz); return L.meadow(im, t, 500, 9, t * 6)
def sight(t, adjust=False):
    im = shop(t); bob = int(round(2 * math.sin(t * 2.2))); im = ep.over(im, "sight", 0, bob); d = ImageDraw.Draw(im)
    fx, fy, rx, ry = FR[0], FR[1] + bob - 3, RR[0], RR[1] + bob - 3; m = (fy - ry) / (fx - rx); u = 1 if adjust else out_cubic(seg(t, 8.9, 9.7))
    x0 = max(18, rx - 40); x1 = x0 + (342 - x0) * u; stroke(d, [(x0, ry + (x0 - rx) * m), (x1, ry + (x1 - rx) * m)], L.RED, 2)
    if not adjust and t > 9.7:
        v = out_cubic(seg(t, 9.7, 10.4)); y = MU[1] + bob; stroke(d, [(MU[0] - 190, y), (MU[0] - 190 + 186 * v, y)], CREAM[2], 2)
        if t > 10.5:
            x = MU[0] - 30; yy = ry + (x - rx) * m
            for a, b, s in ((yy + 4, y - 4, 1), (y - 4, yy + 4, -1)): d.line([x, a, x, b], fill=GOLD[1], width=2); d.polygon([(x - 4, b - 6 * s), (x + 4, b - 6 * s), (x, b)], fill=GOLD[1])
    if adjust:
        for k, (x, y) in enumerate(((fx, fy), (rx, ry))):
            off = int(8 * math.sin(t * 5 + k * 1.6)); d.ellipse([x - 16, y - 14, x + 16, y + 18], outline=CREAM[2], width=2)
            for s in (-1, 1): yy = y + s * 30 + off; d.polygon([(x - 9, yy), (x + 9, yy), (x, yy + 11 * s)], fill=GOLD[1], outline=INK)
    return breeze(im, t, 200, 560)

# ---------------- D) 표적지 ----------------
TA = A("target"); C = TA["p0"]; UX = TA["p1"][0] - C[0]; UY = TA["p2"][1] - C[1]                      # UX·UY = 판의 0.24m
def at_board(a, b): return (C[0] + a * UX, C[1] + b * UY)
G1 = ((.62, .55), (1.02, .72), (.70, 1.04)); G2 = ((-.14, -.10), (.18, -.02), (-.02, .22))
def hole(d, x, y, age):
    if age < 0: return
    r = 5 + int(6 * max(0, 1 - age * 5)); d.ellipse([x - r - 2, y - r - 2, x + r + 2, y + r + 2], fill=CREAM[2], outline=INK); d.ellipse([x - r + 1, y - r + 1, x + r - 1, y + r - 1], fill=INK)
    if age < .15: px.star(d, x, y, 18)
def tri(d, P, c, t):
    for i in range(3): px.dotted(d, [(P[i][0] + (P[(i + 1) % 3][0] - P[i][0]) * q / 20, P[i][1] + (P[(i + 1) % 3][1] - P[i][1]) * q / 20) for q in range(21)], 1, c, 5, 3, t * 24)
def board(t):
    im = base("target"); d = ImageDraw.Draw(im)
    if t < 27:
        for i, p in enumerate(G1): hole(d, *at_board(*p), t - (18.5 + i * .7))
        if t >= 21.2:
            P = [at_board(*p) for p in G1]; tri(d, P, L.RED, t); cx, cy = sum(p[0] for p in P) / 3, sum(p[1] for p in P) / 3; r = 6; d.line([cx - r, cy, cx + r, cy], fill=L.RED, width=3); d.line([cx, cy - r, cx, cy + r], fill=L.RED, width=3)
            if t >= 22.2: v = out_cubic(seg(t, 22.2, 23.0)); e = (cx + (C[0] - cx) * v, cy + (C[1] - cy) * v); stroke(d, [(cx, cy), e], GOLD[1], 3)
    else:
        for p in G1: x, y = at_board(*p); d.ellipse([x - 4, y - 4, x + 4, y + 4], outline=S[1])
        for i, p in enumerate(G2): hole(d, *at_board(*p), t - (27.3 + i * .55))
        if t >= 29.0: tri(d, [at_board(*p) for p in G2], GOLD[1], t); r = 30 + 8 * math.sin(t * 6); d.ellipse([C[0] - r, C[1] - r, C[0] + r, C[1] + r], outline=GOLD[1], width=3)
    return front(breeze(im, t, 200, 600), t, 590)

c_side = lambda a, b, z0=1.12: (lambda t: (180, 345, z(t, a, b, z0, 1.04)))
ep.scenes = [(0, hero, lambda t: (196, 326, z(t, 0, 2.8, 1.16, 1.10))), (2.8, side, c_side(2.8, 8.8)), (8.8, sight, lambda t: (180, 320, z(t, 8.8, 11.8, 1.20, 1.02))),
    (11.8, side, c_side(11.8, 18.0, 1.14)), (18.0, board, lambda t: (180, 318, z(t, 18, 21, 1.02, 1.08))), (21.0, board, lambda t: (184, 308, 1.08 + .11 * in_out(seg(t, 21, 23)) + .06 * seg(t, 21, 24))),
    (24.0, lambda t: sight(t, True), lambda t: (180, 320, z(t, 24, 27, 1.16, 1.03))), (27.0, board, lambda t: (182, 320, z(t, 27, 30.4, 1.22, 1.08))),
    (30.4, hero, lambda t: (196, 326, 1.08 + .08 * seg(t, 30.4, TO)))]

# ---------------- 글자(고정층) ----------------
def card(h, t, t0, small, large, c=INK):
    if t < t0: return
    px._NUM["34,326"] = 1 + sum(t0 > q for q in (3, 6, 9, 12, 15.2, 18.2, 21.2, 24.2, 27.2, 28.89)) + (small == "표적지 들고")
    k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 192 + k], None); px.text(d, (190, 113 + k), small, INK, FB22, "mt"); px.text(d, (180, 140 + k), large, c, FB22, "mt"); V.sub(h, 180, 168 + k, f"{small} {large}")
_tag = tag
def tag(h, p, q, s_): _tag(h, p, (q[0], min(q[1], 444)), s_)
def follow(h, t, t0): px.tag(h, (22, 444 + int(8 * (1 - out_cubic(seg(t, t0, t0 + .2))))), "이런 군대 이야기는 프로필에 더")      # 영점이 잡힌 직후 1.5초
def o1(h, t): pass
def o2(h, t):
    if t < 5.8:
        card(h, t, 2.9, "눈이 보는 길", "조준선 = 직선", L.RED)
    else:
        card(h, t, 5.9, "총알이 가는 길", "탄도 = 곡선", GOLD[0])
        if t > 6.6: tag(h, ep.at(t, *traj(.5)), (150, 250), "총알")
    if t > 3.8: tag(h, ep.at(t, *sl(.7)), (190, 438), "조준선")
def o3(h, t):
    card(h, t, 8.9, "눈의 선은", "총열보다 위", GOLD[0])
    if t > 9.6: tag(h, ep.at(t, RR[0] + 46, RR[1] + (FR[1] - RR[1]) * .2 - 4), (96, 214), "조준선")
    if t > 10.3: tag(h, ep.at(t, MU[0] - 120, MU[1]), (64, 452), "총열의 선")
def o4(h, t):
    if t < 15:
        card(h, t, 11.9, "조준선을", "두 번 지난다", GOLD[0])
    else:
        card(h, t, 15.1, "정한 거리에서", "만나게 = 영점", L.RED)
        if t > 15.8: tag(h, ep.at(t, *TG), (256, 252), "표적")
    if t > 14.0: tag(h, ep.at(t, *traj(.5)), (150, 250), "탄도")
    tag(h, ep.at(t, *sl(.62)), (188, 438), "조준선")
def o5(h, t):
    card(h, t, 18.1, "25m 표적", "3발 사격", GOLD[0])
def o6(h, t):
    card(h, t, 21.1, "가운데보다", "모인 자리", L.RED)
    if t > 21.6: tag(h, ep.at(t, *at_board(.8, 1.1)), (188, 456), "탄착군")
    if t > 23.05: V.stamp(h, 96, 396, "다시!", t, 23.05); px.en_out(h, 96, 418, "다시!")
def o7(h, t):
    card(h, t, 24.1, "가늠쇠·가늠자", "옮기기", GOLD[0])
    if t > 24.6: tag(h, ep.at(t, FR[0], FR[1]), (236, 214), "가늠쇠")
    if t > 25.2: tag(h, ep.at(t, RR[0], RR[1] + 14), (40, 452), "가늠자")
def o8(h, t):
    if t < 29: card(h, t, 27.1, "다시 3발", "확인 사격", GOLD[0])
    else: card(h, t, 29.0, "탄착군이 가운데로", "영점 완료", L.RED)
    V.stamp(h, 232, 396, "영점!", t, 29.05)
    if t > 29.1: px.en_out(h, 232, 418, "영점!")
    if 28.85 < t < 30.36: follow(h, t, 28.85)
def o9(h, t): pass
ep.scenes = [(*q, o) for q, o in zip(ep.scenes, (o1, o2, o3, o4, o5, o6, o7, o8, o9))]
SFX = [(0, "whoosh_rise"), (.4, "pop_low"), (1.4, "blip"), (2.8, "whoosh_soft"), (2.9, "lock_beep"), (4.6, "blip_soft"), (5.8, "whoosh_soft"), (6.0, "zap"), (7.8, "blip"), (8.8, "whoosh_soft"), (8.9, "clank"), (9.7, "blip"), (10.5, "tick"), (11.8, "whoosh_rise"), (11.9, "zap"), (13.0, "blip"), (13.8, "coin_get"), (15.0, "pop_low"), (15.8, "lock_beep"), (17.0, "blip_soft"),
       (18.0, "whoosh_soft"), (18.5, "hit_crunch"), (19.2, "hit_crunch"), (19.9, "hit_crunch"), (21.0, "whoosh_soft"), (21.2, "blip"), (22.2, "tick"), (23.0, "pop_low"), (24.0, "whoosh_soft"), (24.6, "clank"), (25.2, "clank"), (26.0, "tick"), (26.4, "tick"), (27.0, "whoosh_soft"), (27.3, "hit_crunch"), (27.85, "hit_crunch"), (28.4, "hit_crunch"), (29.0, "coin_get"), (30.4, "whoosh_rise"), (30.5, "pop_low"), (32.0, "blip"), (33.0, "lock_beep")]
# ---------------- 참여형: 첫 장면·시각 맞추기·마지막 ----------------
SHOT = (.10, .32, .54, .80, 1.02, 1.24, 1.70, 2.20, 2.80, 3.20)                                                     # assets_px_zerofun.py의 SHOT과 같게
N1 = 3.5; N9 = 28.9; O_ = [2.8, 5.8, 8.8, 11.8, 18.0, 21.0, 24.0, 27.0, 30.4]; kk = (N9 - N1 - 3.4) / (27.0 - 2.8); N = [N1 + kk * (q - 2.8) for q in O_[:-1]] + [N9]
NB = (((.05, -.18), (-.22, .16), (.24, .20)), ((-1.15, .85), (-.80, 1.22), (-1.25, 1.30), (.12, -.15), (-.18, .10), (.20, .22)), ((-1.3, -1.2), (1.2, .7), (-.5, 1.4), (.9, -1.3), (-1.4, .3), (1.35, -.35), (.2, .9), (-.6, -.7), (1.0, 1.45), (-.1, -1.45)))
BX = (79, 169, 259)
def lay(n, i): q = f"{n}{i:03d}"; hz = max(60, min(560, int(A(q)["hz"][1]))); im = backdrop(hz).copy(); g = PP.seq(D, n, i, hz); im.paste(g, (0, 0), g); return im, A(q)
fr = lambda t, n, fps=12: max(0, min(n - 1, int(t * fps)))
def s0(t):
    """사선 뒤에서: 쏠 때마다 몸이 들썩이고 표적 셋에 구멍이 하나씩. 1은 가운데, 2는 빗나갔다 가운데, 3은 여기저기"""
    im, a = lay("f", fr(t, 48)); d = ImageDraw.Draw(im)
    for j in range(3):
        c, ux, uy = a[f"c{j}"], a[f"u{j}"][0] - a[f"c{j}"][0], a[f"d{j}"][1] - a[f"c{j}"][1]
        for (x, y), s in zip(NB[j], SHOT):
            g = t - s - .02 * j
            if g < 0: continue
            r = 2 + int(5 * max(0, 1 - g * 5)); x, y = c[0] + x * ux, c[1] + y * uy; d.ellipse([x - r - 1, y - r - 1, x + r + 1, y + r + 1], fill=L.RED, outline=INK)
            if g < .14: px.star(d, x, y, 13)
    for s in SHOT:                                                                                                # 총구 연기: 철모 너머로 피어오른다
        g = t - s
        if 0 <= g < .5: x, y = a["top"]; im = L.smoke(im, [(x + 16 * (q - 1) + 20 * g, y - 4 - 34 * g - 4 * abs(q - 1), 9 * (1 - g * 1.7)) for q in range(3)], 4, (S[1], CREAM[1], CREAM[2]), .85, 8, t)
    im = L.dust(im, t, 30, 7, 330, 560, -34, (K[5], CREAM[1], E[2])); return front(breeze(im, t), t, 600)
def o0(h, t):
    V.ask(h, t, -1, "영점 사격, 나는", "몇 번 만에?"); V.timer(h, t, .9, 3.4); hot_ = V.turn(t, .9, 3, .3)
    for i in range(3): V.badge(h, BX[i], 324, str(i + 1), t, -1, 2, "hot" if hot_ == i else "")
QT = N9 + 3.0
def sZ(t):
    im, a = lay("w", fr(t - N9, 84)); d = ImageDraw.Draw(im); u = t - N9
    if 1.9 < u < 2.9:                                                                                             # 한숨
        x, y = a["head"]; v = seg(u, 1.9, 2.9)
        for k in range(3): r = 3 + k * 2 - int(3 * v); q = (x + 52 + 30 * v + k * 9, y + 30 - 8 * v - k * 3); r > 1 and d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=CREAM[2], outline=S[1])
    return front(breeze(im, t), t, 600)
def oZ(h, t):
    if t < QT: card(h, t, N9 + .1, "표적지 들고", "또 가던 그 사람", L.RED); return
    V.ask(h, t, QT, "그 사람이 나였다면", "몇 번 만에?"); hot_ = V.turn(t, QT + .7, 3, .36)
    for i in range(3): V.badge(h, BX[i], 446, str(i + 1), t, QT + .15 + .14 * i, 2, "hot" if hot_ == i else "")
SC = ep.scenes[1:-1]; EN_ = [q[0] for q in SC[1:]] + [30.4]; NEW = lambda q: float(np.interp(q, O_, N)); MAP = [(NEW(q[0]), NEW(e), q[0], e) for q, e in zip(SC, EN_)]
ep.scenes = [(0, s0, lambda t: (180, 320, 1.0 + .05 * in_out(seg(t, 0, N1))), o0)] + [V.pace(ep, q, *m) for q, m in zip(SC, MAP)] + [(N9, sZ, lambda t: (180, 320, 1.0 + .05 * seg(t, N9, T)), oZ)]
ep.shakes = [(s, 2) for s in SHOT[:6]] + [(NEW(23.05), 2), (NEW(29.05), 3)]
OLD = SFX; SFX = [(s, "hit_crunch") for s in SHOT] + V.think(.9, 3.4) + sum([V.pacefx(OLD, *m) for m in MAP], []) + [(NEW(23.05), "buzz_down"), (NEW(29.05), "jingle_up")]
SFX += [(N9, "whoosh_soft"), (N9 + .1, "pop_low")] + [(N9 + .25 + .31 * k, "tick") for k in range(4)] + [(N9 + 1.9, "buzz_down"), (N9 + 2.75, "whoosh_soft"), (QT, "pop_8bit")] + [(QT + .7 + .36 * k, "blip_soft") for k in range(7)] + [(T - .45, "whoosh_rise")]; SFX.sort()
def frame(t):
    out = ep.frame(t); return px.dissolve(out, ep.frame(0), seg(t, T - .3, T)) if t > T - .3 else out
frame = V.cover(frame, lambda h, t: [V.badge(h, BX[i], 324, str(i + 1), k=3) for i in range(3)])
_full = frame
def frame(t):
    """표지에서만 그림을 아래로 내려 제목 판이 번호표와 얼굴을 자르지 않게(영상은 그대로)"""
    im = _full(t)
    if px.BRAND: return im
    o = im.copy(); o.paste(im, (0, 58 * im.height // px.H)); return o
if __name__ == "__main__": ep.run(SFX, "briefing")
