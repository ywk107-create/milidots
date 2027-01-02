"""MD180 대대장을 부대 앞에서 막아 세웠다고? (군대 실수담, 픽셀 v3, 36.8초 의견이 갈리는 편). 3D는 mil/assets_px_gate.py → px3/MD180
흐름: 손바닥 앞에서 급정거한 대대장 → 안개 속에서 누가 뛰어온다 → 아는 얼굴이다 → 머릿속 둘(1 세운다 2 통과) → 1쪽: 닮은 사람이면? → 2쪽: 매일 아침 보는 얼굴인데? → 그런데 운동복 주머니가 비었다 → 뒤에 줄까지 → 표정을 못 읽겠다 → 여러분 판정은?
지킬 것: 경험담을 바탕으로 한 각색이라고 화면에 밝힌다. 승자를 정하지 않는다(대대장의 반응도 밝히지 않는다). 확인 절차·암구호·근무 인원·초소·무기·계급 표지·부대 이름 없음. 계급을 놀리지 않는다.
사용: python -X utf8 mil/px_md180.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD180)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
from px_kit3 import *
import px_ppl as PP; from px_food import FM; from px_wild_mat import WM; PP.PM.update(FM); PP.PM.update(WM); PP.setup()
import px_vote as V
px.SAFE = True
import px_tone; px_tone.plate()                         # 새벽 → 해 뜬 아침. day()는 부르지 않는다
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 36.8; BGM = "recon"
ep = Ep(ID, T, D, colors=60); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps)))                                   # 한 번만 재생하는 장 번호
RD, NV, GR = L.RED, (46, 92, 150), (30, 116, 92)
T1, T2, T3, T4, T5, T6, T7, T8, TQ = 3.2, 6.2, 9.1, 13.3, 17.3, 21.3, 24.4, 27.7, 31.9 - .6
F = dict(a=(0, 40), b=(T1, 38), c=(T2, 36), d=(T3, 52), e=(T4, 50), f=(T5, 50), g=(T6, 38), h=(T7, 40), i=(T8, 44), j=(TQ, 58))
ix = lambda n, t: fr(t, F[n][0], F[n][1], 12.4 if n not in "j" else 11)
tm = lambda n, i: F[n][0] + i / 12.4                                                                       # 장 번호 → 초
# ---------------- 새벽 하늘·안개·빛깔 ----------------
DUSK0 = ((62, 54, 104), (112, 84, 132), (186, 118, 138), (238, 160, 130), (252, 206, 150)); MORN = ((82, 128, 176), (128, 172, 200), (190, 206, 204), (246, 220, 176), (255, 238, 200))
@lru_cache(24)
def dsky(hz, mode):
    """새벽(보라→살구) 또는 아침 하늘과 가로로 긴 구름"""
    C = DUSK0 if mode == "dawn" else MORN; v = np.clip(YS / max(60, hz), 0, 1.1); g = np.exp(-(((XS - 320) / 200) ** 2 + ((YS - hz + 30) / 120) ** 2)); n = L.fbm(XS / 88, YS / 12, 9); a = L.steps(np.clip(.10 + .62 * v ** 1.5 + .30 * g, 0, 1), C, .55); m = (n > .57) & (v < .95); a[m] = L.steps(np.clip(.38 + .45 * v + .25 * g + (n - .57) * 2, 0, 1), C, .4)[m]; im = Image.fromarray(a.astype(np.uint8))
    return L.ridge(im, hz + 6, 46, 7, ((70, 66, 110), (104, 90, 128), (150, 116, 138)) if mode == "dawn" else ((84, 116, 122), (116, 146, 140), (160, 180, 160)))
TINT = dict(dawn=((1.02, .88, .96), (6, 2, 16)), gold=((1.05, .99, .88), (6, 4, 0)))
@lru_cache(40)
def shot(n, i, mode="dawn"):
    a = A(K0(n, i)); hz = a.get("hz"); im = dsky(int(max(90, min(560, hz[1]))), mode).copy() if hz else Image.new("RGB", (W, H), (120, 96, 70)); c = PP.seq(D, n, have(n, i)); im.paste(c, (0, 0), c)
    m, p = TINT[mode]; a = np.asarray(im).astype(float) * np.array(m) + np.array(p); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def mist(im, t, y, h, k=.5, c=(226, 186, 190), keep=None):
    """길 위를 흐르는 안개: 도트 무늬로만. keep=(x, y, r)은 비운다"""
    n = L.fbm((XS + t * 16) / 70, (YS - t * 2) / 20, 21); v = np.exp(-((YS - y) / h) ** 2) * k * (.45 + 1.1 * n)
    if keep: v = v * np.clip(np.hypot(XS - keep[0], YS - keep[1]) / keep[2] - .35, 0, 1)
    return L.put(im, c, v > BT + .05)
def air(im, t, c=((250, 214, 170), CREAM[1], (206, 150, 150)), n=22): return L.dust(im, t, n, 5, 200, 620, -14, c)
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
def s1(t):
    i = ix("a", t); im = shot("a", i).copy(); p = A(K0("a", i))["palm"]
    im = L.streaks(im, p[0] + 14, p[1], 0, 70, 16, 30, 84, int(t * 15)) if .28 < t < .8 else im
    return air(im, t)
def s2(t):
    i = ix("b", t); a = A(K0("b", i)); im = shot("b", i).copy(); hz = a["hz"][1]; u = 1 - seg(t, T1 + .6, T2); return air(mist(mist(im, t, hz + 18, 30, .26 + .50 * u, (232, 190, 188)), t * 1.6, hz + 62, 24, .18 + .25 * u, (240, 206, 196)), t)
def s3(t): return air(shot("c", ix("c", t)).copy(), t)
def s4(t):
    im = shot("d", ix("d", t)).copy(); a = np.asarray(im).astype(float); m = np.hypot((XS - 180) / 250, (YS - 330) / 190) > .88 - .16 * BT; a[m] = a[m] * (.62, .58, .74) + (8, 4, 22); return air(Image.fromarray(a.clip(0, 255).astype(np.uint8)), t)
def s5(t): return air(shot("e", ix("e", t), "gold").copy(), t)
def s6(t): return air(shot("f", ix("f", t), "gold").copy(), t)
def s7(t): return air(shot("g", ix("g", t), "gold").copy(), t)
def s8(t): return air(shot("h", ix("h", t), "gold").copy(), t)
def s9(t): return air(shot("i", ix("i", t)).copy(), t)
def s10(t): return air(shot("j", ix("j", t)).copy(), t)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=444): V.badge(h, 82, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="세운다"); V.badge(h, 226, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="통과")
ADAPT = "경험담을 바탕으로 각색"
def o1(h, t): V.ask(h, t, -1, "부대 앞에서", "대대장을 막았다고?")
def o2(h, t): card(h, t, 1, T1 + .05, "안개 낀 새벽", "누가 뛰어온다", RD); t > T1 + .5 and px.tag(h, (20, 448), ADAPT)
UP = tm("c", 13)
def o3(h, t): card(h, t, 2, UP, "잠깐, 저 얼굴", "대대장님이다!", RD) if t >= UP else card(h, t, 2, T2 + .05, "가까이 오는데", "어디서 봤더라?", NV)
def o4(h, t): card(h, t, 3, T3 + .05, "내 머릿속에서", "둘이 싸운다", RD); two(h, t, V.turn(t, T3 + 1.3, 2, 1.05), T3 + .7); t > T3 + 1.5 and V.timer(h, t, T3 + 1.5, T4 - .15)
WG = tm("e", 20)
def o5(h, t):
    if t < WG: card(h, t, 4, T4 + .05, "1번 · 세운다", "얼굴만 믿어도 돼?", RD)
    else: card(h, t, 4, WG, "1번 · 세운다", "닮은 사람이면?", RD)
FD = tm("f", 25)
def o6(h, t):
    if t < FD: card(h, t, 5, T5 + .05, "2번 · 통과", "매일 보는 얼굴인데?", GR)
    else: card(h, t, 5, FD, "2번 · 통과", "눈이 와도 그 얼굴", GR)
GP = tm("g", 8)
def o7(h, t): card(h, t, 6, GP, "그런데 운동복", "주머니가 텅 비었다", RD) if t >= GP else card(h, t, 6, T6 + .05, "그럼 보여 줄 게", "있긴 할까?", NV)
def o8(h, t): card(h, t, 7, T7 + .05, "고민하는 사이", "뒤에 줄이 생겼다", RD); t > T7 + 1.3 and px.tag(h, (20, 448), "진땀 나는 군대 이야기는 프로필에")
JY = tm("i", 22)
def o9(h, t): card(h, t, 8, JY, "칭찬일까", "꾸중일까?", RD) if t >= JY else card(h, t, 8, T8 + .05, "어색한 몇 초", "표정을 못 읽겠다", NV)
def o10(h, t): V.ask(h, t, TQ, "나라면 그때", "여러분 판정은?"); two(h, t, V.turn(t, TQ + .5, 2, 1.32), TQ + .2); 
z_ = lambda a, b, k=.03, y=335: (lambda t: (180, y, 1.0 + k * in_out(seg(t, a, b))))
ep.scenes = [(0, s1, z_(0, T1), o1), (T1, s2, z_(T1, T2), o2), (T2, s3, z_(T2, T3, .02), o3), (T3, s4, z_(T3, T4), o4), (T4, s5, z_(T4, T5), o5), (T5, s6, z_(T5, T6), o6), (T6, s7, z_(T6, T7), o7), (T7, s8, z_(T7, T8), o8), (T8, s9, z_(T8, TQ), o9), (TQ, s10, z_(TQ, T, .03), o10)]
ep.shakes = [(.36, 3), (UP, 2), (WG, 1), (GP, 2)] + [(tm("h", a), 1) for a in (10, 16, 22, 28)]
e_ = lambda n, i, s: (tm(n, i), s)
SFX = [(0, "whoosh_rise"), (.34, "clank"), (.42, "pop_low"), (.9, "buzz_down"), (1.25, "blip_soft"), (1.6, "blip_soft"), (1.95, "blip_soft"), (2.4, "tick"), (2.8, "tick"), (T1, "whoosh_soft"), (T1 + .08, "pop_low")] + [(T1 + .35 + .34 * k, "tick") for k in range(7)] + [
    (T2, "whoosh_soft"), (T2 + .1, "pop_low"), (T2 + .5, "blip_soft"), (UP, "alarm_2tone"), (UP + .04, "pop_8bit"), (UP + .6, "blip_soft"), (UP + 1.0, "tick"), (UP + 1.25, "tick"), (T3, "whoosh_soft"), (T3 + .2, "pop_8bit"), (T3 + .45, "pop_8bit")] + V.think(T3 + 1.5, T4 - .15) + [
    (T4, "whoosh_soft"), (T4 + .08, "pop_low"), (T4 + .5, "blip_soft"), (T4 + .9, "tick"), e_("e", 15, "whoosh_rise"), (WG, "pop_8bit"), (WG + .25, "coin_get"), e_("e", 28, "pop_low"), (T4 + 2.9, "blip_soft"), (T4 + 3.4, "tick"), (T5, "whoosh_soft"), (T5 + .08, "pop_low")] + [(T5 + .30 + 1.008 * k, "coin_get" if k % 2 == 0 else "blip") for k in range(4)] + [(T5 + 1.008 * k, "whoosh_soft") for k in (1, 2, 3)] + [(T5 + .7 + 1.008 * k, "tick") for k in range(3)] + [
    (T6, "whoosh_soft"), (T6 + .1, "tick"), (T6 + .3, "tick"), (GP, "pop_low"), (GP + .03, "buzz_down"), e_("g", 12, "blip"), e_("g", 16, "blip_soft"), e_("g", 21, "pop_low"), e_("g", 27, "blip_soft"), e_("g", 33, "tick"), (T7, "whoosh_soft"), (T7 + .08, "pop_low")] + [e_("h", a, "pop_8bit") for a in (3, 10, 16, 22, 28)] + [e_("h", a + 1, "clank") for a in (10, 16, 22, 28)] + [(T7 + 2.8, "blip_soft"),
    (T8, "whoosh_soft"), (T8 + .1, "pop_low"), e_("i", 7, "blip"), e_("i", 14, "buzz_down"), e_("i", 18, "tick"), (JY, "coin_get"), e_("i", 28, "buzz_down"), e_("i", 34, "blip"), e_("i", 39, "tick"), (TQ, "whoosh_soft"), (TQ + .2, "pop_8bit"), (TQ + .34, "pop_8bit")] + [(TQ + .7 + .44 * k, "blip_soft" if k % 3 else "blip") for k in range(10)] + [(T - .35, "whoosh_rise")]; SFX.sort()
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
