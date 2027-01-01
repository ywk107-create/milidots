"""MD139 경례의 유래 (군대 공감 원리, 픽셀 v3 밝은 톤, 41.4초 참여형) → out/MD139/MD139.mp4 + contact.png
사용: python mil/px_md139.py [--still 초 … | --preview 초 …]   (3D 층은 mil/assets_px_salute.py → px3/MD139)
참여형: 경례의 시작은 1 기사 2 로마인 3 아무도 모른다?(맞히기, 게시판에 그림 셋) → 설마다 번호표, 증거가 없어 1·2 탈락 → 3 정답 → 차례로 경례하는 병사 셋, 경례 제일 칼 같던 사람은? 가운데는 옛 39.5초판 시각 그대로 그리고 V.pace가 새 시각에 맞춘다.
옛 흐름: 1745년 병사가 모자를 벗으려는데 명령서가 펼쳐진다 → 그 전의 예의(모자 벗기) → 구겨지는 모자 → 손만 올리기 → 물음표·돌벽
→ 설: 기사의 투구 가리개 → 설: 로마의 빈손 → 액자 둘에 증거 도장 → 시작은 미상 → 우리 군 거수경례 + 1745년 병사 → 첫 장면.
지킬 것: 1745년은 기록이 남은 해이지 시작한 해가 아니다. 기사·로마 장면의 '설' 표시는 지우지 않는다."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import px
import px_tone; px_tone.day()
from px_kit3 import *
import px_vote as V, px_ppl as PP; PP.setup()
px.SAFE = True
D = "px3/MD139"; T = 41.4; TO = 39.5; ep = Ep("MD139", T, D, colors=56); A = ep.anc
z = lambda t, a, b, z0, z1: z0 + (z1 - z0) * (.55 * out_cubic(seg(t, a, a + .9)) + .45 * seg(t, a, b))
K0 = lambda n, i: f"{n}{i:03d}"
@lru_cache(None)
def backdrop(hz, seed=5): im = L.sky(hz, seed).copy(); return L.ridge(im, hz, 40, 15, (K[1], K[2], K[3]))
def lay(n, i=None):
    q = n if i is None else K0(n, i); hz = max(60, min(560, int(A(q)["hz"][1]))) if "hz" in A(q) else None; im = backdrop(hz or 330).copy(); s = PP.seq(D, n, i, hz); im.paste(s, (0, 0), s); return im
def air(im, t, y0=250, y1=600): return L.dust(im, t, 26, 5, y0, y1, -20, (K[5], CREAM[1], E[2]))
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps)))

def s1(t): return air(lay("a", fr(t, 0, 24)), t)
def s2(t): return air(lay("b", fr(t, 4, 48)), t)
def drop(im, x, y, s=1.0):
    d = ImageDraw.Draw(im); r = 6 * s; P = [(x, y - 13 * s), (x + r, y), (x - r, y)]
    d.polygon([(x, y - 16 * s), (x + r + 2, y), (x - r - 2, y)], fill=INK); d.ellipse([x - r - 2, y - r - 1, x + r + 2, y + r + 2], fill=INK); d.polygon(P, fill=(92, 164, 216)); d.ellipse([x - r, y - r + 1, x + r, y + r], fill=(92, 164, 216)); d.ellipse([x - r + 2, y - 1, x - 1, y + r - 2], fill=(222, 238, 232)); return im
def s3(t):
    i = fr(t, 8, 44); im = lay("c", i); c = A(K0("c", i))["sweat"]
    if t > 10.4: u = ((t - 10.4) * .8) % 1; drop(im, c[0] + 12, c[1] + 6 + int(26 * u * u), 1.2 if u < .8 else .8)
    return air(im, t)
def s4n(t): return air(lay("n", fr(t, 12.25, 10)), t)
def s4(t): return air(lay("d", fr(t, 13.4, 30)), t)
@lru_cache(None)
def jag(): r = (np.arange(H) + 6) // 30; rn = np.random.default_rng(4); return (rn.integers(-26, 26, 40)[r])[:, None] + ((r % 2) * 14)[:, None]
def quest(im, t, x, y, n="qs"):
    s = PP.seq(D, n, int(t * 10) % 16); im.paste(s, (int(x - 180), int(y - 320 + 4 * math.sin(t * 3))), s); return im
def s5(t):
    a, b = lay("eb"), lay("ec"); e = W + 60 - (W + 120) * in_out(seg(t, 16.9, 18.7)); X = XS + jag(); m = X > e; aa, bb = np.asarray(a.convert("RGB")), np.asarray(b.convert("RGB")); o = aa.copy(); o[m] = bb[m]
    df = (aa != bb).any(-1); edge = df & (np.abs(X - e) < 4); o[edge] = CREAM[2]; o[df & (X - e >= 4) & (X - e < 26) & (BT > .5)] = K[5]
    im = air(Image.fromarray(o), t); k = out_back(seg(t, 16.3, 16.75))
    return quest(im, t, 262, 312 - 120 * (1 - k)) if t > 16.3 else im
def s6(t): return air(lay("f", fr(t, 19.5, 24)), t)
def s6g(t): return air(lay("g", fr(t, 21.4, 26)), t)
def s7(t): return air(lay("r", fr(t, 23.5, 40)), t)
def pic(im, side, t, u):
    """액자 속 그림: 앞 장면을 같은 도트 크기로 잘라 끼운다. u=흐려짐"""
    c = A("p"); (x0, y0), (x1, y1) = c[side + "tl"], c[side + "br"]; w, h = x1 - x0, y1 - y0
    if side == "l": q = lay("g", 21 + int(1.5 + 1.5 * math.sin(t * 5))); cx, cy = 184, 330
    else: q = lay("r", 34 + int(2 + 2 * math.sin(t * 4))); cx, cy = 178, 352
    q = q.crop((cx - w // 2, cy - h // 2, cx - w // 2 + w, cy - h // 2 + h)).convert("RGB"); a = np.asarray(q).copy(); bt = BT[:h, :w]; yy, xx = np.mgrid[:h, :w]; a[((yy < 7) | (xx > w - 7)) & (bt < .6)] = E[0]
    a[bt < u * 1.02] = (208, 190, 146); im.paste(Image.fromarray(a), (x0, y0)); return im
def s8(t):
    im = lay("p"); u = in_out(seg(t, 30.0, 31.3)) * .8; im = pic(pic(im, "l", t, u), "r", t, u); return L.dust(im, t, 22, 9, 200, 560, -14, (K[5], CREAM[1], K[4]))
@lru_cache(None)
def dark():
    a = np.asarray(lay("m").convert("RGB")).astype(float) * (.30, .36, .52); return (a // 10 * 10).astype(np.uint8)
def s9(t):
    a, b = dark(), np.asarray(lay("m").convert("RGB")); e = H + 50 - (H + 100) * in_out(seg(t, 32.2, 34.6)); o = np.where((YS + BT * 46 > e)[..., None], b, a); im = Image.fromarray(o.astype(np.uint8))
    return quest(air(im, t), t, 180, 344, "q")
def s10(t):
    im = lay("k", fr(t, 35.6, 14)); v = seg(t, 37.0, 37.5)
    if v > 0: im = Image.composite(lay("kk", fr(t, 37.3, 14)).convert("RGB"), im.convert("RGB"), Image.fromarray(((BT < v) * 255).astype(np.uint8)))
    return air(im, t)

ep.scenes = [(0, s1, lambda t: (160, 330, z(t, 0, 4, 1.12, 1.03))), (4, s2, lambda t: (184, 335, z(t, 4, 8, 1.0, 1.07))), (8, s3, lambda t: (182, 385, z(t, 8, 12, 1.16, 1.06))), (12, s4n, lambda t: (182, 330, 1.02 + .08 * seg(t, 12, 13.4))),
    (13.4, s4, lambda t: (160, 335, z(t, 13.4, 16, 1.10, 1.03))), (16, s5, lambda t: (184, 330, z(t, 16, 19.5, 1.0, 1.06))), (19.5, s6, lambda t: (178 - 40 * in_cubic(seg(t, 20.4, 21.4)), 330 - 20 * in_cubic(seg(t, 20.4, 21.4)), 1.0 + .02 * seg(t, 19.5, 20.4) + .75 * in_cubic(seg(t, 20.4, 21.4)))),
    (21.4, s6g, lambda t: (182, 340, z(t, 21.4, 23.5, 1.14, 1.02))), (23.5, s7, lambda t: (180 - 14 * in_out(seg(t, 25.8, 26.8)), 335, 1.0 + .02 * seg(t, 23.5, 25.6) + .20 * in_out(seg(t, 25.8, 27.0)) + .02 * seg(t, 27, 27.5))), (27.5, s8, lambda t: (180, 335, z(t, 27.5, 31.5, 1.10, 1.0))),
    (31.5, s9, lambda t: (180, 330, 1.0 + .06 * seg(t, 31.5, 35.5))), (35.5, s10, lambda t: (182, 335, z(t, 35.5, TO, 1.13, 1.02)))]
ep.shakes = [(12.7, 3), (28.4, 3), (29.2, 3)]

# ---------------- 글자(고정층) ----------------
def card(h, t, no, t0, small, large, c=INK):
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 192 + k], None); px.text(d, (190, 113 + k), small, INK, FB22, "mt"); px.text(d, (180, 140 + k), large, c, FB22, "mt"); V.sub(h, 180, 168 + k, f"{small} {large}")
def stampbox(h, t, t0, x, y, s):
    if t < t0: return
    g = int(round(7 * (1 - out_cubic(seg(t, t0, t0 + .16))))); w = int(max(FB22.getlength(s), px.cap_w(px.en(s)))) // 2 + 9; d = ImageDraw.Draw(h); d.rectangle([x - w - g, y - 27 - g, x + w + g, y + 27 + g], fill=CREAM[2], outline=INK); d.rectangle([x - w - g + 2, y - 25 - g, x + w + g - 2, y + 25 + g], outline=L.RED, width=3); px.text(d, (x, y - 21), s, L.RED, FB22, "mt"); V.sub(h, x, y + 3, s)
num1 = lambda h, t, t0: V.badge(h, 50, 440, "1", t, t0)
num2 = lambda h, t, t0: V.badge(h, 260, 440, "2", t, t0)
def o1(h, t): card(h, t, 1, -1, "1745년 명령서", "모자 벗지 마라?", L.RED); t > 2.0 and tag(h, ep.at(t, 270, 290), (214, 214), "명령서")
def o2(h, t): card(h, t, 2, 4.1, "그 전의 예의", "모자 벗기", GOLD[0]); t > 6.2 and tag(h, ep.at(t, *(lambda q: (330, 330))(0)), (268, 214), "장교")
def o3(h, t): card(h, t, 3, 8.1, "크고 복잡한 모자", "벗기도 불편", L.RED); t > 10.0 and tag(h, ep.at(t, 124, 470), (28, 300), "풀린 장식")
def o4n(h, t): card(h, t, 4, 12.05, "1745년 명령서", "모자는 그대로", L.RED)
def o4(h, t): card(h, t, 5, 13.5, "영국 근위연대", "손만 올리기", GOLD[0])
def o5(h, t): card(h, t, 6, 16.1, "그럼 경례는", "여기서 시작?", GOLD[0])
def o6(h, t): card(h, t, 7, 19.6, "설 1 : 기사", "투구 가리개 올리기", GOLD[0]); t > 22.4 and tag(h, ep.at(t, 200, 246), (232, 206), "투구 가리개"); num1(h, t, 19.9)
def o7(h, t): card(h, t, 8, 23.6, "설 2 : 로마", "빈 오른손 들기", GOLD[0]); t > 26.2 and tag(h, ep.at(t, 124, 338), (62, 232), "빈손"); num2(h, t, 24.0)
def o8(h, t):
    card(h, t, 9, 27.6, "두 가지 설", "증거는 있을까?" if t < 28.4 else "증거가 부족", L.RED)
    c = A("p"); mx = lambda s: ep.at(t, (c[s + "tl"][0] + c[s + "br"][0]) / 2, c[s + "br"][1] - 26); a, b = mx("l"), mx("r"); stampbox(h, t, 28.4, int(a[0]), int(a[1]), "거의 없음"); stampbox(h, t, 29.2, min(250, int(b[0])), int(b[1]), "없음")
    V.badge(h, 62, 244, "1", t, 27.8, 2, "out", 28.4); V.badge(h, 240, 244, "2", t, 28.0, 2, "out", 29.2)
def o9(h, t): card(h, t, 10, 31.7, "경례의 정확한 시작", "밝혀지지 않았다", L.RED); V.badge(h, 62, 442, "3", t, 31.9, 2, "win" if t > 32.5 else "hot", 32.5); V.stamp(h, 250, 442, "정답", t, 32.55)
def o10(h, t):
    card(h, t, 11, 35.6, "지금 우리 군 기본은", "거수경례", GOLD[0])
    if 35.8 < t < 37.9: px.tag(h, (22, 444), "이런 군대 이야기는 프로필에 더")
    if t > 36.5: tag(h, ep.at(t, 112, 300), (28, 214), "우리 군")
    if t > 38.1: tag(h, ep.at(t, 262, 300), (246, 214), "1745년")
ep.scenes = [(*q, o) for q, o in zip(ep.scenes, (o1, o2, o3, o4n, o4, o5, o6, o6, o7, o8, o9, o10))]
SFX = [(0, "whoosh_rise"), (.3, "pop_low"), (.9, "whoosh_soft"), (1.4, "blip"), (1.6, "pop_low"), (2.6, "blip_soft"), (4.0, "whoosh_soft"), (4.2, "pop_low"), (5.0, "tick"), (5.4, "whoosh_rise"), (6.2, "blip_soft"), (7.0, "tick"), (8.0, "whoosh_soft"), (8.5, "clank"), (9.35, "hit_crunch"), (10.2, "hit_crunch"), (10.8, "buzz_down"), (12.0, "whoosh_soft"), (12.7, "hit_crunch"), (13.4, "whoosh_soft"), (13.9, "pop_low"), (14.8, "coin_get"), (16.0, "whoosh_soft"), (16.3, "zap"), (16.9, "whoosh_rise"), (18.5, "clank"),
       (19.5, "whoosh_soft"), (19.7, "clank"), (20.4, "whoosh_rise"), (21.7, "clank"), (22.6, "coin_get"), (23.5, "whoosh_soft"), (24.0, "tick"), (24.5, "tick"), (25.0, "whoosh_rise"), (25.8, "pop_low"), (26.3, "blip"), (27.5, "whoosh_soft"), (27.7, "blip"), (28.4, "hit_crunch"), (29.2, "hit_crunch"), (30.2, "buzz_down"), (31.5, "whoosh_soft"), (31.8, "zap"), (32.4, "whoosh_rise"), (34.4, "blip_soft"), (35.5, "whoosh_soft"), (36.2, "clank"), (37.0, "whoosh_rise"), (38.0, "coin_get"), (39.0, "blip")]
# ---------------- 참여형: 첫 장면·시각 맞추기·마지막 ----------------
N1 = 3.5; O_ = [1.2] + [q[0] for q in ep.scenes[1:]] + [TO]; N = [N1]
for q_ in (2.8, 3.2, 3.1, 1.3, 2.4, 3.1, 1.8, 2.1, 3.6, 3.6, 3.3, 3.0): N.append(round(N[-1] + q_, 3))
NZ = N[-1]; NEW = lambda q: float(np.interp(q, O_, N)); BX = (62, 164, 259); SN = (.30, .75, 1.20)                     # SN = assets_px_salutefun.py의 T0
def s0(t):
    """모자를 들썩이며 경례하는 첫 그림 그대로. 명령서는 아직 말려 있다"""
    i = int(t * 12) % 12; return air(lay("a", i if i < 7 else 12 - i), t)
@lru_cache(None)
def mini(j, k):
    """게시판에 꽂은 작은 그림 62x50: 기사·로마인·물음표(앞뒤로 살짝 움직인다)"""
    q = lay("g", (20, 22, 24)[k]) if j == 0 else lay("r", (34, 36, 38)[k]) if j == 1 else None; w, h = 62, 50
    if q is not None: cx, cy, r = ((188, 318, 1.9), (196, 322, 1.6))[j]; a, b = int(w * r), int(h * r); return q.crop((cx - a // 2, cy - b // 2, cx - a // 2 + a, cy - b // 2 + b)).resize((w, h), Image.NEAREST).convert("RGB")
    o = Image.new("RGB", (w, h), K[1]); d = ImageDraw.Draw(o)
    for x in range(-50, 70, 12): d.line([x + k * 4, 0, x + 50 + k * 4, 50], fill=K[2], width=2)
    px.big(o, (w // 2, h // 2 + 1), "?", GOLD[1], 2); return o
def picks(h, t, hot, k=2):
    for j in range(3):
        x0, y0, x1, y1 = V.badge(h, 206, 239 + 58 * j, str(j + 1), t, -1, 2, "hot" if hot == j else ""); d = ImageDraw.Draw(h); d.rectangle([x1 + 3, y0 + 4, x1 + 67, y1 + 2], fill=INK); d.rectangle([x1, y0, x1 + 64, y1 - 1], fill=GOLD[1] if hot == j else CREAM[2], outline=INK); h.paste(mini(j, (0, 1, 2, 1)[int(t * 5 + j) % 4]), (x1 + 1, y0 + 1))
def o0(h, t): V.ask(h, t, -1, "손 올리는 경례", "누가 시작했나?"); V.timer(h, t, .9, 3.4); picks(h, t, V.turn(t, .9, 3, .31))
def sZ(t): return air(lay("h", fr(t, NZ, 60)), t)
QT = NZ + 1.7
def oZ(h, t):
    if t < QT:
        card(h, t, 12, NZ + .05, "경례 제일", "칼 같던 사람", GOLD[0])
        for j in range(3):
            g = t - NZ - SN[j] - .2
            if 0 <= g < .42: x, y = ep.at(t, *A(K0("h", fr(t, NZ, 60)))[f"h{j}"]); title(h, int(max(40, min(262, x - 6))), int(y - 62 - 8 * out_cubic(seg(g, 0, .2))), "착!", GOLD[2], 1); px.en_out(h, int(max(40, min(262, x - 6))), int(y - 36 - 8 * out_cubic(seg(g, 0, .2))), "착!")
        return
    V.ask(h, t, QT, "지금 떠오른", "그 사람은?"); hot = V.turn(t, QT + .7, 3, .36)
    for j, w in enumerate(("선임", "동기", "후임")): V.badge(h, BX[j], 444, str(j + 1), t, QT + .15 + .14 * j, 2, "hot" if hot == j else ""); x, y = ep.at(t, *A(K0("h", fr(t, NZ, 60)))[f"h{j}"]); t > QT + .15 + .14 * j and px.tag(h, (int(x) - 20, int(y) - 76), w)
SC = ep.scenes; ep.scenes = [(0, s0, lambda t: (160, 330, 1.03 + .05 * in_out(seg(t, 0, N1))), o0)] + [V.pace(ep, q, N[k], N[k + 1], O_[k], O_[k + 1]) for k, q in enumerate(SC)] + [(NZ, sZ, lambda t: (164, 340, 1.0 + .05 * seg(t, NZ, T)), oZ)]
ep.shakes = [(NEW(q), k) for q, k in ep.shakes] + [(NEW(32.5), 3)] + [(NZ + q + .2, 2) for q in SN]
OLD = SFX; SFX = [(0, "whoosh_rise"), (.3, "pop_low")] + V.think(.9, 3.4) + sum([V.pacefx(OLD, N[k], N[k + 1], O_[k], O_[k + 1]) for k in range(len(SC))], []) + [(NEW(19.95), "pop_8bit"), (NEW(24.0), "pop_8bit"), (NEW(28.45), "buzz_down"), (NEW(29.25), "buzz_down")] + V.win(NEW(32.5))
SFX += [(NZ, "whoosh_soft")] + [(NZ + q + .18, "hit_crunch") for q in SN] + [(QT, "pop_low")] + [(QT + .15 + .14 * j, "pop_8bit") for j in range(3)] + [(QT + .7 + .36 * j, "blip_soft") for j in range(7)] + [(T - .45, "whoosh_rise")]; SFX.sort()
def frame(t):
    out = ep.frame(t); return px.dissolve(out, ep.frame(0), seg(t, T - .3, T)) if t > T - .3 else out
frame = V.cover(frame, lambda h, t: picks(h, 1.0, -1))
_full = frame
def frame(t):
    """표지에서만 그림을 내려 제목 판이 모자와 번호표를 자르지 않게"""
    im = _full(t)
    if px.BRAND: return im
    o = im.copy(); o.paste(im, (0, 62 * im.height // px.H)); return o
if __name__ == "__main__": ep.run(SFX, "briefing")
