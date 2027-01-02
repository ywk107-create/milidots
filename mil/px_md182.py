"""MD182 예비군복만 입으면 졸리다고? (군대 공감 원리, 픽셀 v3, 36.0초 웃긴 편). 3D는 mil/assets_px_reserve.py → px3/MD182
흐름: 군복 윗옷이 떨어지자 스르르 → 1 졸음 → 2 배고픔 → 회사에선 척척이었는데 또 스르르 → 같은 흰 가운, 다른 이름(2012) → 그림 찾기 → 다시 해 보니 효과 없음(2019) → 연구 40개 → 예비군복 실험은 못 찾음 → 끝나는 순간 전력 질주 → 몇 번?
지킬 것: 연구는 흰 가운 실험이고 예비군 조사가 아니다. 수면 원리는 설명하지 않는다(MD87·166). 훈련 내용·장소·부대 이름·군필 미필 비교·예비군 조롱 없음.
사용: python -X utf8 mil/px_md182.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD182)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
from px_kit3 import *
import px_ppl as PP; from px_food import FM; from px_wild_mat import WM; from px_reserve_mat import RM; PP.PM.update(FM); PP.PM.update(WM); PP.PM.update(RM); PP.setup()
import px_vote as V
px.SAFE = True
import px_tone; px_tone.plate()                         # 낮·실험실·노을이 섞여 day()는 부르지 않는다
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 36.0; BGM = "march"
ep = Ep(ID, T, D, colors=60); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps)))                                   # 한 번만 재생하는 장 번호
RD, NV, GR = L.RED, (46, 92, 150), (30, 116, 92)
T1, T2, T3, T4, T5, T6, T7, T8, T9, TQ = 3.2, 6.0, 8.9, 12.3, 15.2, 18.6, 22.0, 25.2, 28.4, 31.2
F_ = 12.4; HD = T3 + 26 / F_; HE = T4 + 5 / F_; GOT = T5 + 30 / F_; HG = T6 + 6 / F_; FLY = T7 + 20 / F_; ZZ = T8 + 24 / F_
ix = lambda t, t0, n: fr(t, t0, n, F_)
DUSK_ = ((1.10, .92, .78), (8, 4, 2)); SUNNY = ((1.04, 1.02, .98), (4, 4, 2))
@lru_cache(40)
def shot(n, i, mode=SUNNY):
    """3D 한 장. 창밖·하늘은 뭉게구름. mode=(곱, 더하기)로 빛깔을 물들인다"""
    a = A(K0(n, i)); hz = a.get("hz"); im = px_tone.sky(max(120, int(hz[1]) + 30), 5).convert("RGB") if hz else Image.new("RGB", (W, H), (60, 58, 40)); c = PP.seq(D, n, have(n, i)); im.paste(c, (0, 0), c)
    a = np.asarray(im).astype(float) * np.array(mode[0]) + np.array(mode[1]); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def air(im, t, c=(K[5], CREAM[1], S[1]), n=22): return L.dust(im, t, n, 5, 200, 620, -12, c)
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
HA = 3 / F_
def puff(im, x, y, u, c=((214, 206, 180), (246, 240, 220)), r0=30, r1=92, sq=.45):
    """옷이 내려앉을 때 발밑·어깨에서 퍼지는 먼지 고리(디더로 사라진다)"""
    if not 0 <= u < 1: return im
    R = np.hypot(XS - x, (YS - y) / sq); r = r0 + (r1 - r0) * out_cubic(u); w = 13 * (1 - u) + 2; im = L.put(im, c[0], (abs(R - r) < w) & (BT < .85 * (1 - u))); return L.put(im, c[1], (abs(R - r + 3) < w * .5) & (BT < .8 * (1 - u)))
def twk(im, p, t, n=7, r=86, c=(255, 246, 190), a0=180, a1=360):
    """둘레에서 반짝이는 별빛"""
    d = ImageDraw.Draw(im)
    for k in range(n):
        u = (t * 1.1 + k * .37) % 1; a = math.radians(a0 + (a1 - a0) * ((k * .618 + int(t * 1.1 + k * .37) * .31) % 1)); q = (int(p[0] + r * math.cos(a)), int(p[1] + r * math.sin(a))); l = int(6 * math.sin(math.pi * u))
        if l: d.line([q[0] - l, q[1], q[0] + l, q[1]], fill=c); d.line([q[0], q[1] - l, q[0], q[1] + l], fill=c); d.point(q, fill=(255, 255, 255))
    return im
def s1(t):
    i = ix(t, 0, 40); a = A(K0("a", i)); im = puff(shot("a", i).copy(), a["sh"][0], a["sh"][1] + 8, (t - HA) / .55, r0=40, r1=150); return air(im, t)
def s2(t): return air(shot("b", ix(t, T1, 35)).copy(), t, n=28)
def s3(t): i = ix(t, T2, 36); return twk(air(shot("c", i).copy(), t), A(K0("c", i))["head"], t, 8, 118)
def s4(t):
    i = ix(t, T3, 43); im = shot("d", i).copy(); a = A(K0("d", i))
    if t < HD - .35: im = twk(im, a["bar"], t, 4, 20, a0=0)
    return air(puff(im, a["sh"][0], a["sh"][1] + 8, (t - HD) / .55, r0=40, r1=150), t)
def s5(t):
    i = ix(t, T4, 36); im = shot("e", i).copy(); a = A(K0("e", i))
    for j in range(2): im = puff(im, a[f"c{j}"][0], a[f"c{j}"][1], (t - HE - 2 * j / F_) / .5, ((206, 220, 234), (250, 252, 250)), 24, 84)
    return air(im, t)
def s6(t):
    i = ix(t, T5, 43); im = shot("f", i).copy(); a = A(K0("f", i))
    if t >= GOT: im = twk(L.streaks(im, a["hr"][0], a["hr"][1] - 6, 0, 360, 14, 16, 34 + int(10 * math.sin(t * 20)), int(t * 12)) if t < GOT + .5 else im, a["hr"], t, 6, 34, a0=0)
    return air(im, t)
def s7(t): i = ix(t, T6, 43); a = A(K0("g", i)); return air(puff(shot("g", i).copy(), a["ch"][0], a["ch"][1], (t - HG) / .5, ((206, 220, 234), (250, 252, 250)), 34, 120), t)
def s8(t): return air(shot("h", ix(t, T7, 40)).copy(), t)
def s9(t): return air(shot("i", ix(t, T8, 40)).copy(), t)
def s10(t):
    i = ix(t, T9, 35); im = shot("j", i, DUSK_).copy(); a = A(K0("j", i)); h = a["head"]; im = L.streaks(im, h[0], h[1] + 60, 0, 360, 26, 190, 330, int(t * 15))
    return air(puff(im, a["ft"][0], a["ft"][1], (t * 3.1) % 1, ((196, 168, 136), (236, 214, 180)), 12, 60, .35), t)
def s11(t): i = ix(t, TQ, 58); return twk(air(shot("k", i).copy(), t), A(K0("k", i))["hb"], t, 6, 62)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=444): V.badge(h, 82, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="졸음"); V.badge(h, 226, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="배고픔")
def o1(h, t): V.ask(h, t, -1, "예비군복만 입으면", "졸리다고?"); two(h, t, V.turn(t, 1.9, 2, .6), 1.2)
def o2(h, t): card(h, t, 1, T1 + .05, "1번 졸음", "앉자마자 꾸벅…", NV)
def o3(h, t): card(h, t, 2, T2 + .05, "2번 배고픔", "아침 9시인데 점심?", RD)
def o4(h, t): card(h, t, 3, T3 + .05, "회사에선", "발표까지 척척", GR) if t < HD else card(h, t, 4, HD, "옷만 바꿨는데", "또 흐물흐물?!", RD)
def o5(h, t):
    card(h, t, 5, T4 + .05, "2012년 실험", "똑같은 흰 가운", NV)
    if t > T4 + 1.15: px.tag(h, (40, 448), "의사 가운"); px.tag(h, (190, 448), "화가 가운")
def o6(h, t): card(h, t, 6, T5 + .05, "이름만 다르게", "알려 줬더니?", RD) if t < GOT - .9 else card(h, t, 7, GOT - .9, "의사 가운이라 들은 쪽", "그림 찾기 승!", GR)
def o7(h, t): card(h, t, 8, T6 + .05, "2019년", "첫 실험을 다시", NV) if t < T6 + 1.6 else card(h, t, 9, T6 + 1.6, "이번엔", "효과가 없었다?!", RD)
def o8(h, t):
    if t < FLY: card(h, t, 10, T7 + .05, "연구 40개를", "모아 보니", NV)
    else: card(h, t, 11, FLY, "최근 연구들엔", "근거가 있었다!", GR); px.tag(h, (20, 448), "옛 연구는 부풀려졌을 수도")
def o9(h, t): card(h, t, 12, T8 + .05, "그럼", "예비군복 실험은?", RD) if t < ZZ else card(h, t, 13, ZZ, "찾아봤지만", "못 찾았다…", NV); px.tag(h, (20, 448), "연구원 모습은 상상도")
def o10(h, t): card(h, t, 14, T9 + .05, "끝나는 순간", "멀쩡해진다?!", RD); t > T9 + .7 and px.tag(h, (20, 448), "엉뚱한 원리는 프로필에 더")
def o11(h, t): V.ask(h, t, TQ, "입자마자 찾아오는 건", "몇 번?"); two(h, t, V.turn(t, TQ + .5, 2, 1.2), TQ + .2)
z_ = lambda a, b, k=.03, y=335: (lambda t: (180, y, 1.0 + k * in_out(seg(t, a, b))))
ep.scenes = [(0, s1, z_(0, T1), o1), (T1, s2, z_(T1, T2), o2), (T2, s3, z_(T2, T3, .02), o3), (T3, s4, z_(T3, T4), o4), (T4, s5, z_(T4, T5), o5), (T5, s6, z_(T5, T6, .02), o6), (T6, s7, z_(T6, T7), o7), (T7, s8, z_(T7, T8, .02), o8), (T8, s9, z_(T8, T9), o9), (T9, s10, z_(T9, TQ), o10), (TQ, s11, z_(TQ, T, .03), o11)]
ep.shakes = [(HA, 3), (T1 + .05, 1), (T2 + .05, 1), (HD, 3), (HE, 1), (GOT, 2), (HG, 2), (T7 + 26 / F_, 2), (T9 + .05, 2)]
q_ = lambda t0, i: t0 + i / F_
SFX = [(0, "whoosh_rise"), (HA, "pop_low"), (HA + .25, "buzz_down"), (1.2, "pop_8bit"), (1.34, "pop_8bit"), (q_(0, 23), "whoosh_soft"), (2.5, "blip_soft"), (2.9, "tick"),
    (T1, "whoosh_soft"), (T1 + .08, "pop_low"), (q_(T1, 7), "buzz_down"), (q_(T1, 12), "blip"), (q_(T1, 19), "buzz_down"), (q_(T1, 22), "blip"), (q_(T1, 31), "buzz_down"), (T2, "whoosh_soft"), (T2 + .08, "pop_low")] + [(q_(T2, 9 * k), "pop_low") for k in (1, 2, 3)] + [(T2 + .35 + .5 * k, "tick") for k in range(5)] + [(T2 + .6, "coin_get"), (T2 + 1.8, "blip_soft"),
    (T3, "whoosh_soft"), (T3 + .08, "pop_low")] + [(q_(T3, k), "blip_soft") for k in (4, 8, 12, 17)] + [(HD - .3, "whoosh_rise"), (HD, "pop_low"), (HD + .2, "buzz_down"), (HD + .55, "clank"), (HD + 1.0, "tick"), (T4, "whoosh_rise"), (HE, "pop_low"), (HE + .16, "pop_low"), (T4 + 1.15, "pop_8bit"), (T4 + 1.5, "blip"), (T4 + 2.1, "blip_soft"), (T4 + 2.6, "tick"),
    (T5, "whoosh_soft"), (T5 + .08, "pop_low")] + [(q_(T5, 7 * k), "tick") for k in (1, 2, 3, 4)] + [(GOT - .9, "pop_low"), (GOT, "coin_get"), (GOT + .5, "blip"), (T6, "whoosh_rise"), (HG, "pop_low"), (HG + .5, "blip_soft"), (HG + .9, "tick"), (T6 + 1.6, "pop_low"), (T6 + 1.75, "buzz_down"), (T6 + 2.3, "clank"), (T6 + 2.8, "blip_soft"),
    (T7, "whoosh_soft")] + [(q_(T7, 6 + 2.3 * k), "pop_low" if k % 3 == 0 else "tick") for k in range(11)] + [(FLY, "whoosh_rise"), (FLY + .5, "coin_get"), (FLY + 1.0, "blip_soft"), (T8, "whoosh_soft"), (T8 + .08, "pop_low"), (T8 + .7, "blip"), (T8 + 1.2, "blip_soft"), (T8 + 1.55, "buzz_down"), (ZZ, "pop_low"), (ZZ + .4, "buzz_down"), (ZZ + .9, "blip_soft"),
    (T9, "whoosh_rise"), (T9 + .08, "coin_get")] + [(T9 + .32 * k, "clank" if k % 2 else "tick") for k in range(1, 9)] + [(TQ, "whoosh_soft"), (TQ + .2, "pop_8bit"), (TQ + .34, "pop_8bit")] + [(TQ + .7 + .42 * k, "blip_soft" if k % 3 else "buzz_down") for k in range(9)] + [(T - .35, "whoosh_rise")]; SFX.sort()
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
