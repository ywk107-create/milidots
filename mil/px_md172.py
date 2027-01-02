"""MD172 치약으로 바닥을 닦는다고? (군대 공감 원리, 픽셀 v3 밝은 톤, 36.0초 논쟁형). 3D는 mil/assets_px_brush.py → px3/MD172
흐름: 거대한 치약 튜브 위에서 콩콩 → 1번 치약파 솔 셋의 거품 물결 → 연마제 단면 → 거품은 누가? 세정 성분 → 젖은 바닥 미끌! 받아 주기 → 코팅 바닥 흠집 → 2번 물걸레파 → 거울 바닥 완성? 누가 밟았다 → 대청소 최강은?
젖은 바닥: 바닥 아래에서 뒤집어 찍은 r샷을 위아래로 뒤집어 floorw 바닥색 위에만 얹는다(정확한 거울상). 젖은 범위·흠집은 바닥 좌표(앵커 w0~w3)로 계산한다.
지킬 것: 시키는 사람·벌·계급 조롱·부대 이름·상표 없음. 바닥 청소 효과는 단정하지 않는다. 승자를 정하지 않는다.
사용: python -X utf8 mil/px_md172.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD172)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_tone; px_tone.day()
from px_kit3 import *
import px_ppl as PP
FW = ((88, 108, 112), (150, 172, 164), (214, 226, 206)); PP.PM.update(floorw=((.50, .72, .58), FW), wall=((.52, .50, .44), ((120, 110, 98), (186, 172, 142), (232, 220, 188)))); PP.setup()
import px_vote as V
px.SAFE = True
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 36.0; BGM = "march"
ep = Ep(ID, T, D, colors=56); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
z = lambda t, a, b, z0, z1: z0 + (z1 - z0) * (.55 * out_cubic(seg(t, a, a + .9)) + .45 * seg(t, a, b))   # 처음 빠르고 끝까지 조금씩 움직이는 줌
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps)))                                   # 한 번만 재생하는 장 번호
@lru_cache(2)
def sky(): return L.sky(560).convert("RGB")
@lru_cache(40)
def cut(n, i): return PP.seq(D, n, have(n, i))
def homo(a):
    """화면 칸 → 바닥 좌표(X 앞, Y 오른쪽) 3x3"""
    M = []
    for (X, Y), q in zip(((0, -1), (0, 1), (2, 1), (2, -1)), ("w0", "w1", "w2", "w3")): x, y = a[q][:2]; M += [[x, y, 1, 0, 0, 0, -X * x, -X * y, -X], [0, 0, 0, x, y, 1, -Y * x, -Y * y, -Y]]
    return np.linalg.svd(np.array(M, float))[2][-1].reshape(3, 3)
def ground(a):
    h = homo(a); w = h[2, 0] * L.XS + h[2, 1] * L.YS + h[2, 2]; w = np.where(np.abs(w) < 1e-9, 1e-9, w); return (h[0, 0] * L.XS + h[0, 1] * L.YS + h[0, 2]) / w, (h[1, 0] * L.XS + h[1, 1] * L.YS + h[1, 2]) / w
MIX = dict(a=.70, b=.55, d=.6, e=.74, f=.86, g=.80, h=.86, i=.74)
@lru_cache(40)
def shot(n, i):
    """낮 장면 한 장 + 젖은 바닥의 정확한 반사"""
    im = sky().copy(); c = cut(n, i); im.paste(c, (0, 0), c)
    if n == "c": return im
    a = np.asarray(im).astype(np.float32).copy(); q = np.asarray(c); fl = np.zeros((H, W), bool)
    for col in FW: fl |= (q[..., :3] == col).all(-1) & (q[..., 3] > 127)
    X, Y = ground(A(K0(n, i))); N_ = L.fbm(X * 1.7 + 9, Y * 1.7, 11, 4)
    wet = np.clip((N_ - .36) * 9, 0, 1) if n in "abe" else np.ones((H, W)); hz = None
    if n == "g":
        p = A(K0(n, i))["mop"]; mx = -.9 + 1.55 * min(1, i / 40) + .72; wet = np.clip((mx - X + .10 * np.sin(Y * 9)) * 5, 0, 1) * .9 + .1 * (N_ > .55)
    if n == "i": wet = np.where(Y > .15, 1, np.clip((N_ - .38) * 9, 0, 1))
    rip = np.rint(1.4 * np.sin(L.YS * .55 + i * .9) * (.35 if n in "fgh" else 1)).astype(int); xs = L.XS.astype(int); k = MIX[n]; kk = np.full((H, W), k, np.float32); sc = np.zeros((H, W), bool)
    if n == "f":                                                                                        # 오른쪽 절반은 흠집: 반사가 부서지고 잔금이 희게 빛난다
        e = np.clip((Y - .03 + .06 * (N_ - .5)) * 14, 0, 1); rip = rip + np.rint(e * 15 * (L.fbm(X * 9, Y * 9, 4, 3) - .5)).astype(int); kk = k - .46 * e
        for j, (g, s) in enumerate(((.5, 11), (-.7, 9), (1.9, 12), (.1, 7))): v = (X * math.cos(g) + Y * math.sin(g)) * s + .5 * L.fbm(X * 3, Y * 3, 20 + j, 3); u = L.fbm(X * 2.2 + j * 7, Y * 2.2, 30 + j, 3); sc |= (np.abs((v % 1) - .5) < .030) & (u > .52)
        sc &= e > .5
    r = Image.new("RGB", (W, H), (214, 236, 240)); rc = cut("r" + n, i).transpose(Image.FLIP_TOP_BOTTOM); r.paste(rc, (0, 0), rc); R = np.asarray(r).astype(np.float32)[L.YS.astype(int), np.clip(xs + rip, 0, W - 1)]
    m = fl & (wet > L.BT); o = R * kk[..., None] + a * (1 - kk[..., None]) + np.array((6, 12, 16)); a[m] = o[m]
    if n in "abegi": ed = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1)) & fl & np.roll(fl, 2, 0) & np.roll(fl, -2, 0) & (wet < .9); a[ed] = a[ed] * .35 + np.array((236, 248, 244)) * .65
    a[fl & sc] = (244, 246, 230); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def spark(d, x, y, r, c=CREAM[2]):
    r = int(r)
    if r > 0: d.line([x - r, y, x + r, y], fill=c); d.line([x, y - r, x, y + r], fill=c); d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=(255, 255, 246))
def sparks(im, t, n, box, seed=3, r=6):
    d = ImageDraw.Draw(im); rn = random.Random(seed)
    for k in range(n): x, y, ph, sp = rn.randint(box[0], box[2]), rn.randint(box[1], box[3]), rn.random(), rn.uniform(.7, 1.3); u = (t * sp + ph) % 1; spark(d, x, y, r * math.sin(math.pi * min(1, u / .45))) if u < .45 else None
    return im
def bubs(im, t, n=12, seed=4, y0=560, y1=190):
    """떠다니는 비눗방울: 테두리 + 반짝 점"""
    d = ImageDraw.Draw(im); rn = random.Random(seed)
    for k in range(n):
        sp, ph, r, x = rn.uniform(.16, .30), rn.random(), rn.choice((3, 4, 6, 8)), rn.uniform(10, 350); u = (t * sp + ph) % 1; x += 9 * math.sin(t * 2 + k); y = y0 + (y1 - y0) * u
        if u > .94: [d.point((x + r * 1.5 * math.cos(a), y + r * 1.5 * math.sin(a)), fill=CREAM[2]) for a in (j * .785 for j in range(8))]; continue
        d.ellipse([x - r, y - r, x + r, y + r], outline=(150, 206, 222)); d.arc([x - r, y - r, x + r, y + r], 190, 300, fill=(250, 252, 246)); d.point((x - r * .4, y - r * .4), fill=(255, 255, 250))
    return im
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
NV = (46, 92, 150)
T1, T2, T3, T3b, T4, T5, T6, T7, T7b, T8, TQ = 3.4, 6.8, 10.7, 12.4, 14.1, 17.8, 21.6, 25.3, 27.3, 29.7, 32.3
ix = lambda t, t0, n, fps=12.2: fr(t, t0, n, fps)
def ii(t): x = (t - T8) * 12; return fr(t, T8, 62, 12) if x < 52 and t < T - .9 else max(0, min(61, int(51 + (t - (T - .9)) * 12))) if t > T - .9 else int(26 + (x - 52) % 26)     # 마지막엔 치약이 화면 쪽으로 쭉
def s1(t): return bubs(shot("a", ix(t, 0, 42)).copy(), t, 9)
def s2(t): return bubs(shot("b", ix(t, T1, 42)).copy(), t, 12, 7)
def s3(t):
    im = shot("c", ix(t, T2, 48)).copy(); a = A(K0("c", ix(t, T2, 48))); return sparks(im, t, 7, (20, int(a["c0"][1]) - 40, max(24, int(a["fr"][0]) - 60), int(a["c0"][1]) - 4), 3, 7) if a["fr"][0] > 90 else im
def s4(t): return bubs(shot("d", ix(t, T3, 42)).copy(), t, 20, 9, 600, 150)
def s5(t):
    i = ix(t, T4, 46, 12.4); im = shot("e", i).copy(); d = ImageDraw.Draw(im); x, y = A(K0("e", i))["ft"][:2]
    if 3 < i < 28: [d.line([x - 16 - 9 * k - (i * 7 + k * 5) % 14, y + 4 + 3 * k, x - 40 - 16 * k - (i * 11) % 18, y + 4 + 3 * k], fill=(236, 250, 250), width=1 + k % 2) for k in range(4)]; L.foam(im, [(x - 6, y + 4, 5), (x + 8, y + 5, 4)], t, 3)
    return bubs(im, t, 6, 5)
def s6(t): i = ix(t, T5, 46); return sparks(shot("f", i).copy(), t, 6, (20, 380, 150, 470), 8, 8)
def s7(t): i = ix(t, T6, 46, 12.4); im = bubs(shot("g", i).copy(), t, 8, 6); return sparks(im, t, int(8 * i / 46), (40, 250, 300, 380), 12, 6)
def s8(t):
    i = ix(t, T7, 54, 12.3); im = shot("h", i).copy(); return sparks(im, t, 10 if i < 22 else 3, (30, 400, 290, 478), 4, 9)
def s9(t): return bubs(shot("i", ii(t)).copy(), t, 8, 11)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=448): V.badge(h, 78, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="치약"); V.badge(h, 220, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="물걸레")
def o1(h, t): V.ask(h, t, -1, "치약으로 바닥을", "닦는다고?")
def o2(h, t): card(h, t, 1, T1 + .05, "1 치약파: 쭉 짜고", "거품으로 쓱쓱!", L.RED)
def o3(h, t): card(h, t, 2, T2 + .05, "치약 속 연마제가", "때를 떼어 낸다", INK); t > T2 + .7 and px.tag(h, (20, 446), "이 닦을 때의 원리")
def o4(h, t):
    if t < T3b: card(h, t, 3, T3 + .05, "그럼 이 거품은", "누가 만들까?", INK)
    else: card(h, t, 4, T3b, "정답은 향이 아니라", "세정 성분!", NV)
def o5(h, t):
    card(h, t, 5, T4 + .05, "그런데 젖은 바닥은", "미끌미끌!", L.RED)
    if T4 + .35 < t < T4 + 1.5: title(h, 92, 404 - int(8 * math.sin(t * 9)), "미끌!", GOLD[2], 1); px.en_out(h, 92, 432, "미끌!")
def o6(h, t): card(h, t, 6, T5 + .05, "코팅된 바닥이라면", "흠집 날 수도!", L.RED)
def o7(h, t): card(h, t, 7, T6 + .05, "2 물걸레파: 헹구고", "싹 닦아야 끝!", NV); t > T6 + 1.7 and px.tag(h, (20, 446), "웃픈 군대 이야기는 프로필에")
def o8(h, t):
    if t < T7b: card(h, t, 8, T7 + .05, "드디어 완성!", "얼굴이 비친다", GOLD[0])
    else: card(h, t, 9, T7b, "앗, 누가 밟았다!", "처음부터 다시?", L.RED)
def o9(h, t):
    if t < TQ: k = int(t >= T8 + 1.3); card(h, t, 10 + k, T8 + .05 + 1.25 * k, *(("1 치약", "거품도 향도 최고!", L.RED), ("2 물걸레", "마무리는 결국 나!", NV))[k]); two(h, t, k, T8 + .25); return
    V.ask(h, t, TQ, "여러분이 뽑는", "대청소 최강은?"); two(h, t, V.turn(t, TQ + .5, 2, .36))
ep.scenes = [(0, s1, lambda t: (180, 340, 1.0 + .03 * seg(t, 0, T1)), o1), (T1, s2, lambda t: (180, 340, 1.0 + .03 * in_out(seg(t, T1, T2))), o2), (T2, s3, lambda t: (180, 340, 1.0 + .04 * in_out(seg(t, T2, T3))), o3), (T3, s4, lambda t: (180, 340, 1.0 + .04 * in_out(seg(t, T3b - .1, T3b + .4))), o4),
    (T4, s5, lambda t: (180, 340, 1.0 + .03 * in_out(seg(t, T4, T5))), o5), (T5, s6, lambda t: (180, 340, 1.0 + .04 * in_out(seg(t, T5, T6))), o6), (T6, s7, lambda t: (180, 340, 1.0 + .03 * in_out(seg(t, T6, T7))), o7), (T7, s8, lambda t: (180, 340, 1.0 + .05 * in_out(seg(t, T7b - .1, T7b + .4))), o8), (T8, s9, lambda t: (180, 340, 1.0 + .03 * in_out(seg(t, T8, T))), o9)]
LAND = [(10.5 * (k + .70)) / 12.2 for k in range(4) if 10.5 * (k + .70) / 12.2 < T1]
ep.shakes = [(x, 2) for x in LAND[:2]] + [(T4 + 27 / 12.4, 2), (T7b, 2)]
SFX = [(0, "whoosh_rise"), (.15, "pop_low")] + [q for x in LAND for q in ((x, "hit_crunch"), (x + .06, "buzz_down"), (x + .30, "whoosh_rise"))] + [(T1, "whoosh_soft"), (T1 + .1, "pop_low")] + [(T1 + .3 + 13 / 12.2 / 2 * k, "whoosh_soft" if k % 2 else "tick") for k in range(6)] + [(T1 + .5 + .37 * k, "pop_8bit" if k % 3 else "blip_soft") for k in range(8)] + [
    (T2, "whoosh_rise"), (T2 + .1, "pop_low"), (T2 + .7, "pop_8bit")] + [(T2 + .35 + 9.5 / 12.2 / 2 * k, "whoosh_soft" if k % 2 else "tick") for k in range(9)] + [(T2 + .9 + .5 * k, "blip_soft") for k in range(5)] + [(T2 + 3.3, "jingle_up"), (T3, "whoosh_soft"), (T3 + .1, "pop_low"), (T3 + .5, "blip_soft"), (T3 + .8, "pop_8bit"), (T3 + 1.15, "blip_soft"), (T3b, "coin_get"), (T3b + .15, "whoosh_rise"), (T3b + .6, "pop_8bit"), (T3b + 1.0, "blip_soft"), (T3b + 1.35, "pop_8bit"),
    (T4, "whoosh_rise"), (T4 + .1, "pop_low"), (T4 + .4, "buzz_down"), (T4 + .8, "whoosh_soft"), (T4 + 1.25, "zap"), (T4 + 1.7, "whoosh_soft"), (T4 + 27 / 12.4, "hit_crunch"), (T4 + 2.5, "jingle_up"), (T4 + 3.1, "blip_soft"), (T4 + 3.4, "pop_8bit"), (T5, "whoosh_soft"), (T5 + .1, "pop_low"), (T5 + .6, "coin_get"), (T5 + 1.1, "blip_soft"), (T5 + 1.5, "tick"), (T5 + 1.8, "zap"), (T5 + 2.2, "buzz_down"), (T5 + 2.8, "blip_soft"), (T5 + 3.3, "tick"),
    (T6, "whoosh_rise"), (T6 + .1, "pop_low")] + [(T6 + .3 + 7.5 / 12.4 * k, "whoosh_soft") for k in range(6)] + [(T6 + .5 + .42 * k, "pop_8bit" if k % 2 else "blip_soft") for k in range(7)] + [(T6 + 1.72, "coin_get"), (T7, "jingle_up"), (T7 + .1, "pop_low"), (T7 + .6, "coin_get")] + [(T7 + (8 + 3.67 * k) / 12.3, "tick" if k % 2 else "pop_low") for k in range(12)] + [(T7b, "hit_crunch"), (T7b + .1, "buzz_down"), (T7b + 1.4, "buzz_down"), (T7b + 1.9, "blip_soft"),
    (T8, "whoosh_soft"), (T8 + .1, "pop_low"), (T8 + .3, "pop_8bit"), (T8 + .8, "blip_soft"), (T8 + 1.3, "pop_low"), (T8 + 1.8, "whoosh_soft"), (T8 + 2.2, "blip_soft"), (TQ, "pop_low"), (TQ + .15, "pop_8bit")] + [(TQ + .5 + .36 * k, "blip_soft") for k in range(8)] + [(T - .8, "whoosh_rise"), (T - .25, "pop_8bit")]; SFX.sort()
def frame(t):
    out = ep.frame(t); return px.dissolve(out, ep.frame(0), seg(t, T - .3, T)) if t > T - .3 else out     # 끝 → 첫 화면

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
