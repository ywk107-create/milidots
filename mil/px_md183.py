"""MD183 월급 모아 군함을 샀다고? (자랑스러운 실화, 픽셀 v3, 36.0초, 곡 glory). 3D는 mil/assets_px_payship.py → px3/MD183
흐름(마디 2.4초마다 장면 하나): 동전 물결을 탄 배 → 텅 빈 부두(1949) → 월급의 5~10% → 가족의 바느질·빨래 → $15,000 → 정부가 보태 $60,000, 네 척 → 낡은 훈련선 → 숨 고르기·녹 닦기 → 터짐(19.2초): $18,000 백두산함 → 뉴욕의 태극기 → 하와이에서 대포 → 진해 도착 → 6월 25일 → 지켜 낸 바다 → 지금도 서 있는 돛대
지킬 것: $18,000 = 백두산함 한 척값, $60,000 = 네 척을 사려고 모은 돈 전체. 전사자가 있는 배라 고르기·투표·댓글 질문·프로필 칩을 넣지 않는다. 전투·함번·부대 표지·실존 인물 얼굴 없음. 태극기는 뉴욕 장면에만. '부산을 구했다'·최초·최강 과장 없음.
사용: python -X utf8 mil/px_md183.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD183)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
from px_kit3 import *
import px_tone, px_ppl as PP, px_sci_mat as SMT; SMT.setup()
from px_food import FM; from px_wild_mat import WM; from px_reserve_mat import RM; from px_payship_mat import PSM; [PP.PM.update(q) for q in (FM, WM, RM, PSM)]; PP.setup()
import px_vote as V, px_beat
px.SAFE = True; px_tone.plate()
SD = ((56, 70, 86), (112, 130, 144), (160, 178, 188)); L.MATC.update(hull=(.46, .52, .60), side=(.40, .52, .66), subm=(.16, .20, .26)); L.RAMP.update(hull=((56, 70, 86), (112, 130, 144), (196, 208, 210)), side=SD, subm=((20, 28, 38), (48, 62, 76), (108, 126, 138)))
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 36.0; BGM = "glory"
B = px_beat.Beat(BGM); B.mix(); ep = Ep(ID, T, D, colors=60); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
RD, NV, GR = L.RED, (46, 92, 150), (30, 116, 92)
KEYS = "abcdefghijklmno"; TS = {k: px_beat.fr(B.bar(b)) for b, k in enumerate(KEYS)}; NF = {k: 29 for k in KEYS}; TE = {k: ([*TS.values()] + [T])[i + 1] for i, k in enumerate(KEYS)}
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
def daylit(im):
    """한 장만 맑은 낮 색으로"""
    a = np.asarray(im.convert("RGB")); u, v = np.unique(px._pack(a), return_inverse=True); return Image.fromarray(np.array([px_tone.bright((int(c) >> 16, int(c) >> 8 & 255, int(c) & 255)) for c in u], np.uint8)[v.reshape(-1)].reshape(a.shape))
def daysea(k, t, flow=-2, seed=5, far=0):
    """맑은 낮 바다(하와이·진해)"""
    n = K0(k, ix(k, t)); q, s, sh, m = lay(n); hz = int(clamp(A(n)["hz"][1], 1, H)); im = px_tone.sky(max(60, hz), seed, drift=t * 5).copy()
    if far: im = L.ridge(im, hz, far, 9, px_tone.FAR)
    im = daylit(L.ocean(im, hz, t, dx=t * flow, sun=-900, swell=1.0, shade=sh)); a = np.asarray(im).astype(float).copy(); w = (YS >= hz); a[w] = a[w] * np.array((.66, .94, .94)) + np.array((6, 26, 28)); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); im.paste(q, (0, 0), q); return im, A(n), m
# ---------------- 장면 ----------------
@lru_cache(24)
def room(n, mul=(1, 1, 1), add=(0, 0, 0), bg=(60, 58, 52)):
    """바다 없는 장면. hz가 있으면 하늘을 깐다"""
    a = A(n); hz = a.get("hz"); im = px_tone.sky(max(120, int(hz[1]) + 30), 5).convert("RGB") if hz else Image.new("RGB", (W, H), bg); q = PP.seq(D, n); im.paste(q, (0, 0), q); e = np.asarray(im).astype(float) * np.array(mul) + np.array(add); return Image.fromarray(e.clip(0, 255).astype(np.uint8)), np.asarray(q)[..., 3] > 0
def glow(im, t, n=26, c=(GOLD[2], CREAM[2], GOLD[1]), v=-14): return L.dust(im, t, n, 5, 190, 620, v, c)
def bowfoam(im, a, t, k=1.0, side=1):
    """뱃머리에서 갈라지는 흰 물살"""
    x, y = a["bw"][:2]; im = L.foam(im, [(x + side * 3 + j * 7 * k, y + 2 + abs(j) * 2.4 * k + 2 * math.sin(j + t * 8), (13 - abs(j) * .9) * k) for j in range(-9, 10)], t, 6); return im
@lru_cache(8)
def dawn(h, seed=4):
    """봉투 뒤 금빛 하늘"""
    g = np.clip(np.arange(H) / h, 0, 1)[:, None]; w = np.array((70, 104, 150)) * (1 - g) + np.array((246, 206, 140)) * g; e = np.repeat(w[:, None, :], W, 1); q = np.floor((e + (BT[..., None] - .5) * 22) / 22) * 22; return Image.fromarray(q.clip(0, 255).astype(np.uint8))
def sA(t):
    n = K0("a", ix("a", t)); im = dawn(330).copy(); q = PP.seq(D, n); im.paste(q, (0, 0), q); return glow(im, t, 40), np.asarray(q)[..., 3] > 0
def sB(t): im, a, m = sea("b", t, -1, 5, ((.80, .88, .98), (2, 6, 14)), sun=60); return im, m
def sC(t): im, m = room(K0("c", ix("c", t))); return glow(im.copy(), t, 18), m
def sD(t): im, m = room(K0("d", ix("d", t))); return glow(im.copy(), t, 22, ((214, 238, 246), CREAM[2], (255, 255, 255)), -18), m
def sE(t): im, m = room(K0("e", ix("e", t)), (1.04, 1.0, .92), (6, 2, 0)); return glow(im.copy(), t, 46), m
def sF(t):
    im, a, m = sea("f", t, -3, 4, sun=180); i = ix("f", t)
    for j, t0 in enumerate((-9, 7.35, 14.7, 22.0)):
        u = (t - TS["f"]) * 12.25 - t0; x, y = a[f"m{j}"][:2]
        if 0 <= u < 11 and j: im = L.spray(im, x, y + 20, 30, 120, .12 + u * .075, t, 4 + j)
        if u > 1: x, y = a[f"u{j}"][:2]; im = L.foam(im, [(x + k * 6, y + abs(k) * 2.5 + 8, 6 - abs(k) * .6) for k in range(-5, 6)], t, j)
    return im, m
COLD = ((.78, .84, .90), (4, 6, 10))
def sG(t): im, a, m = sea("g", t, -1, 7, COLD, sun=40); return skirt(im, a, t, 2.4), m
def sH(t): im, m = room(K0("h", ix("h", t)), (1.0, .97, .92), (4, 2, 0)); a = A(K0("h", ix("h", t)))["br"]; return L.dust(L.debris(im.copy(), (t * 1.9) % .5, 14, a[0], a[1], int(t * 1.9) + 3, cols=((150, 76, 40), (196, 116, 62), (110, 56, 36))), t, 26, 5, 200, 620, 16, ((196, 116, 62), (226, 170, 110), CREAM[1])), m
def sI(t):
    im, a, m = sea("i", t, -12, 3, ((1.06, 1.0, .92), (6, 2, 0)), sun=260); im = skirt(im, a, t, 6); u = t - TS["i"]; x, y = a["bw"][:2]
    if u < 1.5: im = L.spray(im, x - 26, y + 14, 44, 190, .28 + u * .62, t, 9, -.34); im = L.spray(im, x + 30, y + 14, 44, 180, .28 + u * .60, t, 4, .34)
    return bowfoam(im, a, t, 1.5), m
def sJ(t): im, m = room(K0("j", ix("j", t)), (1.0, .99, .98), (2, 2, 2)); return L.dust(im.copy(), t, 34, 5, 150, 620, 10, ((255, 255, 255), (226, 238, 246), CREAM[2])), m
def sK(t): im, a, m = daysea("k", t, -2, 3); return skirt(im, a, t, 2.8), m
def sL(t): im, a, m = daysea("l", t, -2, 6, far=30); return glow(im, t, 30, ((255, 206, 214), CREAM[2], (250, 176, 190)), 22), m
@lru_cache(2)
def stars():
    r = np.random.default_rng(7); return [(int(x * W), int(84 + y * 180), v) for x, y, v in r.random((70, 3))]
def sM(t):
    im, a, m = sea("m", t, 9, 9, sun=250); e = np.asarray(im).astype(float); lum = e.mean(-1, keepdims=True); e = (e * .62 + lum * .38) * np.array((.40, .50, .70)) + np.array((6, 11, 24)); e[m] = e[m] * 1.30 + 4; im = Image.fromarray(e.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); hz = A(K0("m", ix("m", t)))["hz"][1]
    for x, y, v in stars():
        if y < hz - 12 and not m[min(H - 1, y), min(W - 1, x)] and math.sin(t * 3 + v * 40) > -.5: d.point((x, y), fill=(206, 220, 246) if v > .4 else (150, 170, 210))
    for q in ("br",):                                                                                  # 조타실에서 새는 따뜻한 불빛
        x, y = a[q][:2]; R = np.hypot(XS - x, (YS - y - 14) * 1.3); im = L.put(im, (244, 196, 110), (R < 5)); im = L.put(im, (168, 126, 84), (R >= 5) & (R < 34) & (BT < .42 * (1 - R / 34)) & m)
    x, y = a["st"][:2]; im = L.foam(im, [(x + (j % 5 - 2) * (7 + j * .8) + 4 * math.sin(t * 4 + j), y + 6 + j * 4.2, 9 - j * .12) for j in range(34)], t, 4); return skirt(im, a, t, 3.0), m
def sN(t):
    im, a, m = sea("n", t, -7, 5, ((1.08, .98, .88), (8, 2, 0)), sun=300); im = skirt(im, a, t, 3.4); x, y = a["st"][:2]; im = L.foam(im, [(x - 4 - j * 6, y + 2 - j * 1.1 + 2 * math.sin(j + t * 4), 7 - j * .12) for j in range(26)], t, 4); return bowfoam(im, a, t, .55), m
def sO(t): im, a, m = sea("o", t, -1, 4, ((1.08, .97, .86), (8, 2, 0)), sun=170, far=14); return glow(im, t, 30), m
FN = dict(zip(KEYS, (sA, sB, sC, sD, sE, sF, sG, sH, sI, sJ, sK, sL, sM, sN, sO)))
SHN = dict(a=["gun", "br", "bow"], c=["box"], e=["pile"], f=["b0", "b1", "b2", "b3"], i=["bow", "br", "top"], j=["fe"], k=["gun", "g0"], l=["br", "top"], n=["gun", "br"], o=["top", "nest"])
def scene(k):
    def f(t):
        im, m = FN[k](t)
        if k not in SHN: return im
        a = A(K0(k, ix(k, t))); pts = [(int(clamp(a[q][0], 24, 330)), int(clamp(a[q][1], 205, 470))) for q in SHN[k] if q in a and not (k == "f" and int(q[1]) * 7.35 > (t - TS["f"]) * 12.25)]
        return B.shine(im, t, (0, 190, 360, 560), pts, mask=m)          # 빛은 주인공 자리(mask)에만
    return f
# ---------------- 글자(고정층): 묻는 카드·칩·투표는 쓰지 않는다 ----------------
def card(h, t, no, t0, small, large, c=INK):
    px._NUM["34,326"] = no; k = pop(t, t0) if t0 > 0 else 0; d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
TX = dict(a=("월급을 모아서", "군함을 샀다고?", RD), b=("1949년 우리 해군엔", "전투함이 없었다", NV), c=("장병들이 낸 돈", "월급의 5~10%", RD), d=("가족들도 나섰다", "바느질과 빨래로", GR), e=("그렇게 모은 돈", "1만 5천 달러", RD), f=("정부가 보태니", "네 척을 살 돈", GR), g=("첫 배는", "녹슨 옛 훈련선", NV), h=("승조원들이 직접", "닦고 고쳤다", GR),
    i=("우리 첫 전투함", "백두산함", RD), j=("1949년 12월 뉴욕", "태극기가 올랐다", RD), k=("1950년 3월 하와이", "대포를 얹었다", NV), l=("1950년 4월 10일", "진해에 닿다", GR), m=("76일 뒤 6월 25일", "바다로 나섰다", NV), n=("월급으로 산 배가", "그 바다를 지켰다", RD), o=("그 배의 돛대는", "지금도 진해에", GR))
def lay_(k, j):
    def f(h, t):
        card(h, t, j + 1, TS[k] + .02 if j else 0, *TX[k])
        if k == "f" and t > TS[k] + .5: px.tag(h, (20, 448), "모금 1만 5천 + 정부 4만 5천")
        if k == "i" and t > TS[k] + .5: px.tag(h, (20, 448), "백두산함 한 척 값")
    return f
OF = {k: lay_(k, j) for j, k in enumerate(KEYS)}
def zm(k): a, b = TS[k], TE[k]; return B.cam(lambda t: (180, 335, 1.02 + .05 * in_out(seg(t, a, b))), .8 if k in "iklo" else .5)
ep.scenes = [(TS[k], scene(k), zm(k), OF[k]) for k in KEYS]; ep.blend = .034                          # 센 북에 딱 맞춰 바뀌게 섞지 않는다
SLAM = [(TS["e"], TE["e"] - .1, 156, 428, "$15,000", CREAM[2], 2), (TS["f"] + .02, TE["f"] - .1, 172, 228, "$60,000", GOLD[2], 3), (TS["i"], TE["i"] - .15, 172, 238, "$18,000", GOLD[2], 3)]
SFX = [(0, "whoosh_rise"), (.1, "coin_get"), (.6, "coin_get"), (1.1, "coin_get"), (1.7, "blip_soft"), (TS["b"], "whoosh_soft"), (TS["c"], "whoosh_soft"), (TS["c"] + .4, "coin_get"), (TS["c"] + 1.65, "coin_get"), (TS["d"], "whoosh_soft"), (TS["d"] + .5, "blip_soft"), (TS["d"] + 1.3, "blip_soft"), (TS["e"], "coin_get"), (TS["e"] + .6, "coin_get"), (TS["e"] + 1.2, "coin_get"), (TS["e"] + 1.8, "coin_get"), (TS["f"], "clank"), (TS["f"] + .6, "whoosh_soft"), (TS["f"] + 1.2, "whoosh_soft"), (TS["f"] + 1.8, "whoosh_soft"), (TS["g"], "clank"), (TS["g"] + 1.2, "buzz_down")] + [(TS["h"] + .15 + .49 * j, "tick") for j in range(4)] + [(TS["h"] + 1.9, "whoosh_rise"), (TS["i"], "boom"), (TS["i"] + .05, "fanfare_short"), (TS["j"], "whoosh_soft"), (TS["j"] + 1.2, "jingle_up"), (TS["k"], "whoosh_soft"), (TS["k"] + 1.2, "hit_crunch"), (TS["l"], "fanfare_short"), (TS["m"], "whoosh_soft"), (TS["n"], "whoosh_rise"), (TS["o"], "jingle_up"), (T - .4, "coin_get")]; SFX.sort()
def base(t):
    """그림에만 박자 효과를 주고 글자는 그 위에 또렷하게 얹는다"""
    k = [q for q in KEYS if t >= TS[q] - 1e-6][-1]; a = A(K0(k, ix(k, t))); p = a.get(dict(i="bow", k="g0", l="br", n="br", o="nest", a="br").get(k, ""), (180, 335))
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
