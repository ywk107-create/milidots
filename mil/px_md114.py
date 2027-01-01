"""MD114 행군 근육통은 왜 하루 뒤에 올까 (픽셀 v3, 참여형, 36.6초) → out/MD114/MD114.mp4 + contact.png
사용: python mil/px_md114.py [--preview 초 초 …]   (3D 층은 mil/assets_px_hill.py → px3/MD114)
흐름: 해 뜨는 산길을 내려가는 병사들 → 허벅지로 줌인 = 근섬유 다발(젖산은 1시간 안에 빠져나감) → 내리막에서 늘어나며 버티는 허벅지 근육
→ 근섬유가 늘어나다 작은 손상, 고치는 세포가 모여듦(91장 슬로 모션) → 앉아 쉬는 병사 + 1~3일 그래프 → 두 번째 오르막은 덜 아픔 → 다음 날 계단 앞(3D: mil/assets_px_stairs.py)
참여형(2027-01-01): 첫 장면 1 그날 밤 2 이틀 뒤 → 짧은 질문 셋 → 그래프에서 정답 2번 → 계단 앞 세 사람 + 번호 조합(아픈 곳, 내려가는 법)
가운데 장면은 옛 시각(34초판) 그대로 그리고 now()가 새 시각에 맞춘다.
사실·출처는 mil/specs/MD114.json. 근육·세포는 설명용으로 크게 그린 개략 그림. 글자는 모두 px.overlay 고정층."""
import json, math, os, sys
from functools import lru_cache
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw
import px, px_ppl as PP, px_vote as V
from px import W, H, INK, CREAM, GOLD, FB11, FB22, text, big, sign, tag, leader, chip, seg, in_out, out_cubic, in_cubic, out_back, clamp, overlay
import px_tone; px_tone.day()                                                   # 밝은 톤(사용자 확정 2026-12-25)
L = PP.setup(); K, E, O, S, XS, YS, BT, title = L.K, L.E, L.O, L.S, L.XS, L.YS, L.BT, L.title
px.SAFE = True
FPS, T, OUT, D = 30, 36.6, "out/MD114", "px3/MD114"
B0, C0, D0, E0, F0, G0, H0 = 5.2, 10.6, 13.4, 17.0, 20.8, 25.0, 29.6
anc = lru_cache(None)(lambda n: json.load(open(f"{D}/{n}_anchors.json")))
def over(im, s, dx=0, dy=0): im.paste(s, (int(round(dx)), int(round(dy))), s); return im
BLUE = PP.PM["blue"][1]
@lru_cache(64)
def back(hz, drift):
    im = L.sky(hz, 3, drift=drift, sun=(318, None)); im = L.ridge(im, hz + 6, 74, 5, (K[1], K[2], K[3]), 90); im = L.ridge(im, hz + 16, 44, 11, (K[0], K[1], K[2]), 60); im = L.smoke(im, [(x, hz + 2 + 5 * math.sin(x), 17) for x in range(-10, 380, 34)], 5, (K[2], K[3], K[3], K[4]), .55, 14)
    return L.ridge(im, hz + 40, 34, 23, (K[0], K[1], K[2]), 46, 60)
def outdoor(t, n, i, wide=0):
    a = anc(f"{n}{i:03d}"); hz = int(a["hz"][1]); im = back(hz, int(t * 4)).copy(); im = L.dust(im, t, 18, 5, 120, 330, -9, (K[4], K[5], S[1])); im = over(im, PP.seq(D, n, i, hz)); return PP.grade(L.dust(im, t, 26, 9, 330, 620, -20), PP.DAWN)
def scene_a(t): return outdoor(t, "trail", int(clamp(t * 12, 0, 63)))
def scene_h(t): return outdoor(t - H0, "trail", int(clamp((t - H0) * 12, 0, 63)))
def scene_c(t): return outdoor(t, "leg", int(clamp((t - C0) * 12, 0, 35)))
def scene_f(t): i = int(t * 8) % 16; return outdoor(t, "sit", i)
def scene_g(t): return outdoor(t, "ridge", int(clamp((t - G0) * 12, 0, 55)))

# ---------------- 근섬유 다발과 젖산 (5.2~10.6초) ----------------
LAC = ((150, 104, 26), (232, 176, 48), (255, 232, 150))
def scene_b(t):
    i = int(t * 10) % 32; im = PP.tissue(t); im = over(im, PP.seq(D, "fib", i)); a = anc(f"fib{i:03d}"); vx, vy = a["ves"]; rn = np.random.RandomState(4)
    for k in range(34):                                                              # 젖산 알갱이: 근섬유 사이에 떠 있다가 혈관으로 모여 빠져나간다
        x0, y0 = rn.uniform(20, 300), rn.uniform(215, 440); ph = rn.uniform(0, 6.3); go = 7.4 + k * .075; u = seg(t, go, go + .8); w = seg(t, go + .8, go + 1.5); x = x0 + 7 * math.sin(t * 1.1 + ph); y = y0 + 6 * math.cos(t * 1.4 + ph * 2); jx, jy = 60 + k * 4, vy - 52 + k * 1.3; x += (jx - x) * in_out(u); y += (jy - y) * in_out(u); x += (vx - jx) * w; y += (vy - jy) * w + 120 * max(0, w - .7)
        if w < 1: PP.ball(im, x, y, 3 + k % 3, LAC)
    for k in range(7):                                                               # 혈관 속 흐름
        u = (t * .5 + k / 7) % 1; x, y = 6 + (vx - 6) * u, vy - 86 + 86 * u ** .8; ImageDraw.Draw(im).rectangle([x - 2, y - 1, x + 2, y + 1], fill=(236, 120, 96))
    return L.dust(im, t, 30, 8, 180, 600, -12, (S[1], CREAM[1], K[4]))

# ---------------- 근섬유 손상과 회복 (13.4~20.8초) ----------------
CELLC = {(18, 46, 48): (58, 112, 98), (42, 98, 92): (112, 164, 130), (122, 172, 144): (188, 214, 164), (44, 52, 34): (46, 94, 84), (100, 110, 58): (78, 130, 106), (182, 172, 98): (104, 154, 122)}   # 고치는 세포: 옅은 연두빛 몸, 핵은 한 톤만 진하게
def scene_d(t):
    i = int(clamp((t - D0) * 12, 0, 90)); im = PP.tissue(t, 9); im = PP.grade(over(im, PP.seq(D, "tear", i)), CELLC); q = np.asarray(PP.seq(D, "tear", i)); a = (q[..., 3] > 0) & ~np.any([(q[..., :3] == c).all(-1) for c in CELLC], axis=0); hot = seg(t, E0, E0 + 2.0); cx, cy = anc(f"tear{i:03d}")["cut"]
    for k, (dx, dy, r) in enumerate(((0, 0, 92), (-112, -78, 70), (-16, 88, 66))): im = L.light_splash(im, a, cx + dx, cy + dy, r * (1 + .10 * math.sin(t * 5 + k)), L.RED, K[4], (.16 + .62 * hot) * seg(t, 15, 16))
    if D0 + 1.6 < t < E0: im = L.debris(im, (t - D0 - 1.6) % .9, 10, cx, cy, 3 + int((t - D0) / .9), (20, 70), (-200, 20), 60, .9, ((250, 238, 204), (212, 92, 70)))
    return L.dust(im, t * 1.4, 34, 8, 130, 560, -16, (S[1], CREAM[1], K[4]))

# ---------------- 카메라 ----------------
def mid(t):
    if t < B0: x, y = anc(f"trail{int(clamp(t * 12, 0, 63)):03d}")["thigh"]; u = in_cubic(seg(t, 4.2, B0)); return scene_a, 180 + (x - 180) * u, 320 + (y - 75 - 320) * u, 1 + .05 * in_out(seg(t, 0, 4.2)) + 1.3 * u, ov_a
    if t < C0: return scene_b, 190, 320, 1.7 - .7 * out_cubic(seg(t, B0, B0 + .8)) + .06 * seg(t, B0 + .8, C0), ov_b
    if t < D0: u = in_cubic(seg(t, 12.7, D0)); x, y = anc(f"leg{int(clamp((t - C0) * 12, 0, 35)):03d}")["thigh"]; return scene_c, 180 + (x - 180) * u, 320 + (y - 320) * u, 1.08 - .08 * out_cubic(seg(t, C0, C0 + .8)) + 2.6 * u, ov_c
    if t < F0: return scene_d, 180, 320, 1.5 - .5 * out_cubic(seg(t, D0, D0 + .8)) + .10 * seg(t, D0 + .8, F0), ov_d
    if t < G0: return scene_f, 185, 340, 1 + .07 * seg(t, F0, G0), ov_f
    if t < H0: return scene_g, 180, 320, 1.06 - .06 * out_cubic(seg(t, G0, G0 + 1)), ov_g
    return scene_h, 180, 320, 1.0, ov_h
def at(t, p): _, cx, cy, z = (scene_at(t) if t >= H1 else mid(t))[:4]; x0, y0 = clamp(cx - W / z / 2, 0, W - W / z), clamp(cy - H / z / 2, 0, H - H / z); return (p[0] - x0) * z, (p[1] - y0) * z

# ---------------- 글자(고정층) ----------------
def pop(t, t0, h=26): return max(0, int(round(h * (1 - out_back(seg(t, t0, t0 + .35))))))
def ov_a0(h, t):
    if t > 4.5: return
    d = sign(h, [50, 104, 310, 188], "근육통이 가장 아픈 때"); b = big(h, (150, 156), f"24~{24 + int(48 * out_cubic(seg(t, .2, 1.4)))}" if t > .1 else "24~72", GOLD[1], scale=2); text(ImageDraw.Draw(h), (b[2] + 7, b[3] - 24), "시간 뒤", INK, FB11)
def ov_b(h, t):
    if t < B0 + .95: return V.step(h, t, B0, 1, "젖산 탓?")
    if t < 8.0: y = pop(t, B0 + .95); d = sign(h, [50, 104 + y, 310, 190 + y], "흔한 이야기"); text(d, (180, 136 + y), "젖산 때문이다?", INK, FB22, "mt"); V.sub(h, 180, 165 + y, "젖산 때문이다?")
    elif t < C0 - .1: y = pop(t, 8.0); d = sign(h, [50, 104 + y, 310, 204 + y], "젖산 정상 회복"); b = big(h, (150, 154 + y), "1", GOLD[1], scale=2); text(ImageDraw.Draw(h), (b[2] + 8, b[3] - 24), "시간 안", INK, FB22); V.sub(h, 180, 180 + y, "1시간 안")
    if 5.9 <= t < 8.8: leader(ImageDraw.Draw(h), [150, 420, 92, 462], GOLD[1]); tag(h, (58, 444), "젖산")
    if t >= 8.8: leader(ImageDraw.Draw(h), [232, 420, 214, 462], GOLD[1]); tag(h, (190, 444), "혈관")
def ov_c(h, t):
    if t > 12.9: return
    if t < C0 + .9: return V.step(h, t, C0, 2, "진짜 범인?", .9)
    y = pop(t, C0 + .9); d = sign(h, [50, 104 + y, 310, 190 + y], "진짜 원인은 내리막"); text(d, (180, 136 + y), "늘어나며 버틴다", INK, FB22, "mt"); V.sub(h, 180, 165 + y, "늘어나며 버틴다")
    if t > 11.6: x, yy = at(t, anc(f"leg{int((t - C0) * 12):03d}")["thigh"]); leader(ImageDraw.Draw(h), [x + 12, yy, 226, 236], GOLD[1]); tag(h, (196, 220), "허벅지 앞 근육")
def ov_d(h, t):
    if t < E0:
        y = pop(t, D0); d = sign(h, [50, 104 + y, 310, 190 + y], "근섬유를 확대하면"); text(d, (180, 136 + y), "아주 작은 손상", INK, FB22, "mt"); V.sub(h, 180, 165 + y, "아주 작은 손상")
        if t > 15.4: x, yy = at(t, anc(f"tear{int((t - D0) * 12):03d}")["cut"]); leader(ImageDraw.Draw(h), [x, yy + 6, 150, 452], GOLD[1]); tag(h, (118, 446), "미세 손상")
    else:
        if t < E0 + .9: return V.step(h, t, E0, 3, "왜 늦게?", .9)
        y = pop(t, E0 + .9); d = sign(h, [50, 104 + y, 310, 190 + y], "몸이 상처를 고치는 중"); text(d, (180, 136 + y), "염증 → 통증", INK, FB22, "mt"); V.sub(h, 180, 165 + y, "염증 → 통증")
        if t > 18.8: tag(h, (118, 446), "고치는 세포")
def ov_f(h, t):
    y = pop(t, F1); d = sign(h, [36, 104 + y, 324, 250 + y], "행군 뒤 며칠, 통증은?"); d = ImageDraw.Draw(h); x0, y0, x1, y1 = 56, 142 + y, 300, 216 + y; q = (x1 - x0) / 4; u = seg(t, 20.3, ANS); d.rectangle([x0 + q, y0 - 2, x0 + 3 * q, y1], fill=(236, 196, 120)); d.line([x0, y0 - 4, x0, y1, x1, y1], fill=INK, width=2)
    for k in range(5): d.line([x0 + q * k, y1, x0 + q * k, y1 + 3], fill=INK); s = ("끝", "1일", "2일", "3일", "4일")[k]; text(d, (x0 + q * k, y1 + 5), s, INK, FB11, "mt"); text(d, (x0 + q * k, y1 + 17), px.en(s), px.RED_EN, FB11, "mt")
    xs = np.linspace(0, 4, 90); lac = [y1 - 58 * math.exp(-(x / .06)) for x in xs]; so = [y1 - 64 * math.exp(-((x - 1.9) / (.95 if x < 1.9 else 1.05)) ** 2) * min(1, x / .3) for x in xs]; n = max(2, int(90 * u))
    for ys, c, w in ((lac, BLUE[1], 2), (so, L.RED, 3)): p = [(x0 + a * q, b) for a, b in zip(xs[:n], ys[:n])]; d.line(p, fill=c, width=w)
    text(d, (x0 + 10, y0 + 2), "젖산", BLUE[1], FB11); text(d, (x0 + 10, y0 + 14), px.en("젖산"), BLUE[1], FB11)
    if t > ANS - .5: text(d, (x0 + 2 * q, y0 + 26), "근육통", L.RED, FB11, "mt"); text(d, (x0 + 2 * q, y0 + 39), px.en("근육통"), L.RED, FB11, "mt")
    votes(h, t, F1 + .2, V.turn(t, F1 + .6, 2, .3) if t < ANS else -1, ANS)
    if t > ANS: V.stamp(h, 226, 398, "정답", t, ANS + .15)
def ov_g(h, t):
    y = pop(t, G0); d = sign(h, [40, 104 + y, 320, 200 + y], "같은 행군, 근육통 크기"); d = ImageDraw.Draw(h); [(text(d, (48, q + y), s, INK, FB11), text(d, (48, q + 13 + y), px.en(s), px.RED_EN, FB11)) for q, s in ((134, "첫 번째"), (166, "두 번째"))]; a, b = int(190 * out_cubic(seg(t, 25.4, 26.2))), int(84 * out_back(seg(t, 26.6, 27.2)))
    for yy, w, c in ((138 + y, a, (L.RED, (232, 112, 78))), (170 + y, b, (GOLD[1], GOLD[2]))):
        if w > 3: d.rectangle([106, yy, 106 + w, yy + 14], fill=INK); d.rectangle([107, yy + 1, 105 + w, yy + 13], fill=c[0]); d.line([108, yy + 3, 103 + w, yy + 3], fill=c[1], width=2)
    if t >= 27.3: text(d, (200, 166 + y), "근육이 적응", INK, FB11); text(d, (200, 179 + y), px.en("근육이 적응"), px.RED_EN, FB11)
def ov_h0(h, t):
    y = pop(t, H0); d = sign(h, [50, 104 + y, 310, 188 + y], "근육통이 가장 심한 때"); b = big(h, (150, 156 + y), "1~3", GOLD[1], scale=2); text(ImageDraw.Draw(h), (b[2] + 8, b[3] - 24), "일째", INK, FB22)

# ---------------- 참여형: 첫 질문·답·계단 앞 ----------------
Z0, F1, ANS, G1, H1, CB = 4.4, 20.0, 22.5, 24.8, 28.6, 31.9                      # 줌 끝, 그래프, 정답, 두 번째 행군, 계단, 번호 조합
def votes(h, t, t0, hot=-1, ans=99):
    for i, s in enumerate(("그날 밤", "이틀 뒤")): V.badge(h, 82 + 142 * i, 446, str(i + 1), t, t0 + i * .15, 2, ("win" if i else "out") if t > ans else "hot" if hot == i else "", ans, s)
def ov_a(h, t):
    if t < 3.5: V.ask(h, t, -1, "행군 뒤 근육통", "제일 아픈 때는?"); V.timer(h, t, 1.2, 3.4); votes(h, t, -1, V.turn(t, .7, 2, .42))
def scene_s(t): return L.dust(PP.seq(D, "stairs", int(clamp((t - H1) * 12, 0, 95))).convert("RGB"), t, 26, 9, 120, 560, -8, (CREAM[2], CREAM[1], K[5]))
def ov_s(h, t):
    a = anc(f"stairs{int(clamp((t - H1) * 12, 0, 95)):03d}")
    if t < CB: V.ask(h, t, H1 + .2, "행군 다음 날 아침", "계단 앞 목격담")
    else: V.combo(h, t, CB, [("제일 아팠던 곳은?", ["종아리", "허벅지", "어깨"]), ("계단은 어떻게?", WAYS)])
    for i, s in enumerate(WAYS): V.badge(h, (60, 164, 262)[i], 448, str(i + 1), t, H1 + .7 + i * .55, 2, "hot" if t > CB + 1 and int((t - CB - .25 - .75) / .42 + 1) % 3 == i else "")
WAYS = ["거꾸로", "앉아서", "난간"]
def scene_at(t):
    """새 시각 → (그림 함수, 카메라, 글자, 그 장면의 시각)"""
    if t < Z0: x, y = anc(f"trail{int(clamp(t * 12, 0, 63)):03d}")["thigh"]; u = in_cubic(seg(t, 3.5, Z0)); return scene_a, 180 + (x - 180) * u, 320 + (y - 75 - 320) * u, 1 + .05 * in_out(seg(t, 0, 3.5)) + 1.3 * u, ov_a, t
    if t < F1: return (*mid(t + .8), t + .8)
    if t < G1: return scene_f, 185, 340, 1 + .07 * seg(t, F1, G1), ov_f, t
    if t < H1: return (*mid(t + .2), t + .2)
    return scene_s, 180, 330, 1.12 - .12 * out_cubic(seg(t, H1, H1 + .9)) + .03 * seg(t, H1 + 1, T), ov_s, t

# ---------------- 타임라인 ----------------
CAPS = [(b["t"][0], b["t"][1], b["caption"], b["hl"]) for b in json.load(open(f"{px.ROOT}/mil/specs/MD114.json", encoding="utf-8"))["beats"]]
STEPS = [(round(a + i * 7 / 12, 2), "tick") for a, b in ((0.1, 3.4), (G1 + .1, H1 - .4)) for i in range(int((b - a) * 12 / 7))]
OLD = [(B0, "pop_low"), (B0 + .95, "pop_low"), (6.8, "pop_8bit"), (7.4, "whoosh_soft"), (8.0, "pop_low"), (8.8, "blip"), (10.2, "coin_get"), (C0, "pop_low"), (C0 + .9, "pop_low"), (11.7, "pop_8bit"), (12.7, "whoosh_rise"), (D0, "pop_low"), (14.9, "hit_crunch"), (15.4, "blip"), (16.3, "blip_soft"),
       (E0, "pop_low"), (E0 + .9, "pop_low"), (18.8, "blip"), (19.6, "pop_8bit")]
SFX = STEPS + [(0.0, "whoosh_soft"), (.05, "pop_low"), (.4, "blip"), (.82, "blip")] + V.think(1.2, 3.4) + [(3.5, "whoosh_rise")] + V.later(OLD, -.8, 0, 99) + [(F1, "whoosh_soft"), (F1 + .1, "pop_low")] + [(20.4 + i * .22, "tick") for i in range(9)] + V.win(ANS) + V.out(ANS + .15) + [(G1, "whoosh_soft"), (25.2, "pop_low"), (26.4, "coin_get"), (27.1, "blip"), (H1, "whoosh_soft"), (H1 + .2, "pop_low")] + [(H1 + .7 + i * .55, "blip") for i in range(3)] + [(H1 + .45 + i, "clank") for i in range(3)] + V.combofx(CB, 2, T)
BOUNDS = [(b - .3, b) for b in (C0 - .8, F1, G1, H1)]
def frame(t):
    fn, cx, cy, z, ov, o = scene_at(t); out = px.cam(px.limit(fn(o), 56), cx, cy, z)
    for a, b in BOUNDS:
        if a <= t < b: g, ncx, ncy, nz, _, q = scene_at(b + .001); out = px.dissolve(out, px.cam(px.limit(g(q), 56), ncx, ncy, nz), seg(t, a, b))
    out = px.shake(out, t, [(14.1, 3), (ANS, 2)]); out = overlay(out, t, lambda h, _: ov(h, o)); return px.hud(out, t, CAPS)
frame = V.cover(frame, lambda h, t: [V.badge(h, 104, y, str(i + 1), k=3, label=s) for i, (y, s) in enumerate(((330, "그날 밤"), (416, "이틀 뒤")))])

if __name__ == "__main__":
    if "--preview" in sys.argv: px.render_video(frame, T, OUT, "MD114", SFX, (), only=[float(x) for x in sys.argv[sys.argv.index("--preview") + 1:]] or [.5, 4.9, 6.5, 9, 11.8, 13.3, 14.6, 16, 18, 20, 23.5, 27, 32])
    else: px.render_video(frame, T, OUT, "MD114", SFX, (), bgm="lab"); print("done")
