"""MD181 군대를 제비뽑기로 정한다고? (세계 군대 문화, 픽셀 v3, 37.4초 논쟁형). 3D는 mil/assets_px_lot.py → px3/MD181
흐름: 항아리에서 반쯤 나온 빨간 카드 → 2026년 4월 약 43만 명 → 검정 0일 / 빨강 2년 → 그런데 뽑기 전에 자원하면 짧으면 6개월 → 갈림길(1 자원 2 뽑기) → 1쪽: 끝이 보이는 여섯 칸 → 2쪽: 0일도 된다 → 실제로는 2만 7천여 명이 손들었다 → 이제 내 차례 → 무슨 색? → 나라면?(카드가 도는 채로 끝나 첫 장면의 빨강으로 이어진다)
지킬 것: 태국이나 태국 사람을 우습게 그리지 않는다. 쓰러지거나 다치는 장면, 성별 이야기, 왕실·종교·정치·국기·휘장 없음. 우리나라와 견주지 않는다. 기간은 학력에 따라 달라 '짧으면 6개월'. 뽑힐 확률은 동네마다 달라 말하지 않는다.
사용: python -X utf8 mil/px_md181.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD181)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
from px_kit3 import *
import px_ppl as PP; from px_food import FM; from px_wild_mat import WM; PP.PM.update(FM); PP.PM.update(WM); PP.setup()
import px_vote as V
px.SAFE = True
import px_tone; px_tone.plate()                         # 강당 그늘·한낮·늦은 볕이 섞여 day()는 부르지 않는다
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 37.4; BGM = "horizon"
ep = Ep(ID, T, D, colors=60); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps)))                                   # 한 번만 재생하는 장 번호
RD, NV, GR = L.RED, (46, 92, 150), (30, 116, 92)
T1, T2, T3, T4, T5, T6, T7, T8, T9, TQ = 3.2, 6.3, 9.8, 12.8, 16.6, 20.0, 23.4, 26.8, 29.2, 32.1
F = dict(a=(0, 40), b=(T1, 40), c=(T2, 44), d=(T3, 38), e=(T4, 48), f=(T5, 42), g=(T6, 42), h=(T7, 42), i=(T8, 30), j=(T9, 36), k=(TQ, 58)); FP = {k: 12.4 for k in F}; FP["k"] = 11.0
ix = lambda n, t: fr(t, F[n][0], F[n][1], FP[n]); tm = lambda n, i: F[n][0] + i / FP[n]
# ---------------- 하늘·빛깔 ----------------
HOT = ((74, 146, 190), (116, 184, 210), (176, 216, 214), (232, 236, 208), (255, 246, 214)); LATE = ((86, 120, 168), (150, 160, 178), (224, 188, 150), (250, 212, 148), (255, 236, 186))
@lru_cache(24)
def ssky(hz, mode):
    """더운 나라 하늘: 뭉게구름"""
    C = LATE if mode == "late" else HOT; v = np.clip(YS / max(60, hz), 0, 1.1); a = L.steps(np.clip(.06 + .66 * v ** 1.4, 0, 1), C, .5); n = L.fbm(XS / 74, YS / 30, 12); m = (n > .55) & (v < .97); a[m] = L.steps(np.clip(.52 + (n - L.fbm((XS + 6) / 74, (YS - 8) / 30, 12)) * 4 + .2 * v, 0, 1), (C[2], C[3], C[4], (255, 253, 240)), .4)[m]; im = Image.fromarray(a.astype(np.uint8))
    return L.ridge(im, hz + 6, 34, 11, ((58, 104, 96), (84, 134, 108), (122, 164, 120)) if mode != "late" else ((88, 96, 100), (122, 120, 104), (168, 150, 112)))
TINT = dict(hot=((1.02, 1.0, .96), (4, 4, 0)), late=((1.07, .97, .82), (8, 3, 0)), stage=((.97, .95, 1.0), (0, 0, 4)))
@lru_cache(40)
def shot(n, i, mode="hot"):
    a = A(K0(n, i)); hz = a.get("hz"); im = ssky(int(max(90, min(560, hz[1]))), mode).copy() if hz else Image.new("RGB", (W, H), (126, 140, 132)); c = PP.seq(D, n, have(n, i)); im.paste(c, (0, 0), c)
    m, p = TINT[mode]; a = np.asarray(im).astype(float) * np.array(m) + np.array(p); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def focus(im, x, y, rx, ry, k=(.56, .54, .66), add=(4, 4, 16)):
    """둘레를 어둡게 눌러 한곳으로 눈을 모은다(도트 무늬)"""
    m = np.hypot((XS - x) / rx, (YS - y) / ry) > 1.02 - .16 * BT; a = np.asarray(im).astype(float); a[m] = a[m] * np.array(k) + np.array(add); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def rays(im, t, x, y, k=.22):
    """천장 틈으로 드는 빛줄기"""
    o = im
    for j, (a, w) in enumerate(((-.50, .09), (-.18, .13), (.14, .07))): d = np.arctan2(XS - x, YS - y) - a - .02 * math.sin(t * .8 + j); o = L.put(o, np.clip(np.asarray(o).astype(int) + np.array((46, 38, 12)), 0, 255).astype(np.uint8), (np.abs(d) < w) & (YS > y) & (BT < k * (.75 + .25 * math.sin(t * 2 + j))))
    return o
def air(im, t, c=((255, 244, 206), CREAM[2], (220, 206, 150)), n=24): return L.dust(im, t, n, 5, 200, 620, -9, c)
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
def s1(t):
    i = ix("a", t); p = A(K0("a", i))["card"]; im = focus(shot("a", i, "stage").copy(), 170, 340, 215, 235); return air(L.streaks(im, p[0], p[1], 90, 180, 14, 44, 96, int(t * 15)) if t < .55 else im, t)
def s2(t): return air(shot("b", ix("b", t)).copy(), t)
def s3(t): return air(shot("c", ix("c", t), "late").copy(), t)
def s4(t):
    i = ix("d", t); im = shot("d", i).copy(); p = A(K0("d", i))["hand"]; u = seg(t, tm("d", 8), tm("d", 12))
    return air(rays(focus(im, 170, 340, 420 - 190 * u, 480 - 190 * u, (.66, .64, .76)), t, p[0] + 30, -60, .30 * u) if u > 0 else im, t)
def s5(t): return air(shot("e", ix("e", t), "late").copy(), t)
def s6(t): return air(shot("f", ix("f", t)).copy(), t)
def s7(t): return air(shot("g", ix("g", t), "stage").copy(), t)
def s8(t): return air(shot("h", ix("h", t), "late").copy(), t)
def s9(t): return air(focus(shot("i", ix("i", t), "stage").copy(), 180, 330, 230, 260), t)
def s10(t): return air(rays(focus(shot("j", ix("j", t), "stage").copy(), 175, 340, 190, 215), t, 230, -40, .26), t)
def s11(t): return air(focus(shot("k", ix("k", t), "stage").copy(), 180, 330, 225, 250), t)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=444): V.badge(h, 82, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="자원"); V.badge(h, 226, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="뽑기")
def o1(h, t): V.ask(h, t, -1, "군대를", "제비뽑기로 정한다고?")
PPL = lambda t: f"약 {int(43 * out_cubic(seg(t, T1 + .5, T1 + 1.7)))}만 명"
def o2(h, t):
    card(h, t, 1, T1 + .05, "2026년 4월, 태국", "약 43만 명이 모였다", RD); t > T1 + 1.0 and px.tag(h, (20, 448), "만 21세가 되는 남성이 중심")
RE = tm("c", 15)
def o3(h, t):
    card(h, t, 2, RE, "그런데 빨강이면", "2년이다", RD) if t >= RE else card(h, t, 2, T2 + .05, "검정을 뽑으면", "0일, 집에 간다", NV)
    a = A(K0("c", ix("c", t))); x, y = ep.at(t, *a["blk"][:2]); title(h, int(max(60, min(96, x))), 420, "0일", CREAM[2], 1); px.en_out(h, int(max(60, min(96, x))), 446, "0일")
    if t >= RE: title(h, 258, 420, "2년", GOLD[2], 1); px.en_out(h, 258, 446, "2년")
HU = tm("d", 9)
def o4(h, t): card(h, t, 3, HU, "뽑기 전에 자원하면", "짧으면 6개월", GR) if t >= HU else card(h, t, 3, T3 + .05, "줄을 서 있는데", "길이 하나 더 있다?", NV)
def o5(h, t): V.ask(h, t, T4 + .05, "지금 정해야 한다", "나라면 어느 쪽?"); two(h, t, V.turn(t, T4 + .9, 2, .95), T4 + .5); t > T4 + 1.3 and V.timer(h, t, T4 + 1.3, T5 - .15)
def o6(h, t): card(h, t, 4, T5 + .05, "1번 · 자원한다", "끝이 보이는 여섯 칸", GR); t > T5 + .9 and px.tag(h, (20, 448), "기간은 학력에 따라 달라요")
def o7(h, t): card(h, t, 5, T6 + .05, "2번 · 뽑는다", "0일도 2년도 된다", RD); t > T6 + .9 and px.tag(h, (20, 448), "둘레의 종이 = 24개월")
HN = T7 + 1.15
def o8(h, t):
    if t < HN: card(h, t, 6, T7 + .05, "그럼 실제로는", "몇 명이 손들었을까?", NV)
    else: card(h, t, 7, HN, "자원한 사람", "2만 7천여 명", RD); t > HN + .4 and px.tag(h, (20, 448), "2026년 필요 인원의 약 44%")
def o9(h, t): card(h, t, 8, T8 + .05, "손은 이미", "항아리 속에 있다", RD); t > T8 + .5 and px.tag(h, (20, 448), "엥 싶은 세계 군대는 프로필에")
def o10(h, t): card(h, t, 9, T9 + .05, "살짝 펴 보는데", "무슨 색일까…?", RD)
def o11(h, t): V.ask(h, t, TQ, "자원이냐 뽑기냐", "여러분 판정은?"); two(h, t, V.turn(t, TQ + .5, 2, 1.32), TQ + .2)
z_ = lambda a, b, k=.03, y=335: (lambda t: (180, y, 1.0 + k * in_out(seg(t, a, b))))
ep.scenes = [(0, s1, z_(0, T1), o1), (T1, s2, z_(T1, T2), o2), (T2, s3, z_(T2, T3, .02), o3), (T3, s4, z_(T3, T4), o4), (T4, s5, z_(T4, T5, .02), o5), (T5, s6, z_(T5, T6), o6), (T6, s7, z_(T6, T7), o7), (T7, s8, z_(T7, T8), o8), (T8, s9, z_(T8, T9), o9), (T9, s10, z_(T9, TQ), o10), (TQ, s11, z_(TQ, T, .03), o11)]
ep.shakes = [(.25, 2), (RE, 3), (HU, 2), (HN, 2)]
e_ = lambda n, i, s: (tm(n, i), s)
SFX = [(0, "whoosh_rise"), (.22, "pop_low"), (.5, "alarm_2tone"), (1.1, "tick"), (1.5, "tick"), (1.9, "blip_soft"), (2.3, "tick"), (2.7, "tick"), (T1, "whoosh_soft"), (T1 + .08, "pop_low")] + [(T1 + .5 + .12 * k, "tick") for k in range(10)] + [(T1 + 1.75, "coin_get"), (T1 + 2.3, "blip_soft"), (T1 + 2.7, "tick"),
    (T2, "whoosh_soft"), (T2 + .08, "pop_low"), (T2 + .35, "coin_get"), (T2 + .8, "blip_soft"), e_("c", 12, "whoosh_rise"), (RE, "hit_crunch"), (RE + .03, "clank"), (RE + .5, "buzz_down")] + [e_("c", 22 + 2.6 * k, "tick") for k in range(7)] + [
    (T3, "whoosh_soft"), (T3 + .08, "pop_low"), (T3 + .4, "tick"), (HU - .12, "whoosh_rise"), (HU, "coin_get"), (HU + .35, "blip_soft"), (HU + .65, "pop_8bit"), (HU + 1.0, "pop_8bit"), (HU + 1.5, "blip_soft"), (HU + 1.9, "tick"), (T4, "whoosh_soft"), (T4 + .5, "pop_8bit"), (T4 + .64, "pop_8bit")] + V.think(T4 + 1.3, T5 - .15) + [
    (T5, "whoosh_soft"), (T5 + .08, "pop_low")] + [e_("f", 6 * k + 5.5, "coin_get" if k == 5 else "pop_8bit") for k in range(6)] + [e_("f", 6 * k + 2, "blip_soft") for k in range(6)] + [(T5 + 3.05, "blip"),
    (T6, "whoosh_soft"), (T6 + .08, "pop_low")] + [(T6 + .35 + .27 * k, "tick" if k % 2 else "blip_soft") for k in range(11)] + [(T7, "whoosh_soft"), (T7 + .08, "pop_low")] + [(T7 + .35 + .13 * k, "pop_8bit" if k % 2 else "tick") for k in range(6)] + [(HN, "coin_get"), (HN + .05, "pop_low")] + [(HN + .35 + .3 * k, "blip_soft") for k in range(6)] + [
    (T8, "whoosh_soft"), (T8 + .08, "pop_low"), (T8 + .4, "whoosh_soft"), (T8 + .8, "tick"), (T8 + 1.1, "whoosh_soft"), (T8 + 1.5, "tick"), (T8 + 1.85, "whoosh_rise"), (T9, "whoosh_soft"), (T9 + .08, "buzz_down"), (T9 + .6, "tick"), e_("j", 13, "blip"), e_("j", 18, "blip"), (T9 + 1.9, "tick"), (T9 + 2.2, "tick"), (T9 + 2.5, "whoosh_rise"),
    (TQ, "whoosh_soft"), (TQ + .2, "pop_8bit"), (TQ + .34, "pop_8bit")] + [(TQ + .7 + .30 * k, "tick" if k % 2 else "blip_soft") for k in range(15)] + [(T - .35, "whoosh_rise")]; SFX.sort()
def frame(t):
    out = ep.frame(t); return px.dissolve(out, ep.frame(0), seg(t, T - .3, T)) if t > T - .3 else out     # 끝 → 첫 화면(빨간 카드)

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
