"""MD177 택시 타고 전쟁터에 갔다고? (황당한 실화, 픽셀 v3, 36.6초 논쟁형). 3D는 mil/assets_px_marne.py → px3/MD177
흐름: 병사들이 삐져나온 택시 → 미터기가 돈다, 요금은 누가? → 1914년 9월 6일 파리, 길에서 택시를 세운다 → 밤 10시 광장에 모인 택시들(약 630대) → 한 대에 4~5명 → 밤길 행렬 → 택시가 전투를 뒤집었다? 아니, 대부분은 기차로 → 요금은 진짜 냈다, 약 7만 프랑 → 기사 몫은 평균 27% → 내가 기사라면 받는다/공짜?
지킬 것: 전투 승패를 택시가 갈랐다고 쓰지 않는다. 금액은 자료마다 70,012·70,102프랑이라 '약 7만'. 27%는 역사학자 설명(평균). 다치는 장면·국기·차 회사 표지·번호판·나라 비하 없음. 승자를 정하지 않는다.
사용: python -X utf8 mil/px_md177.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD177)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_night as N                                  # 밤하늘만 빌려 쓴다
from px_kit3 import *
import px_ppl as PP; from px_food import FM; from px_wild_mat import WM; PP.PM.update(FM); PP.PM.update(WM); PP.setup()
import px_vote as V
px.SAFE = True
import px_tone; px_tone.plate()                         # 밤·낮·노을이 섞여 day()는 부르지 않는다
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 36.6; BGM = "hangar"
ep = Ep(ID, T, D, colors=60); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps)))                                   # 한 번만 재생하는 장 번호
RD, NV, GR = L.RED, (46, 92, 150), (30, 116, 92)
T1, T2, T3, T4, T5, T6, T6b, T7, T8, TQ = 3.2, 6.1, 9.3, 12.5, 15.9, 18.8, 20.3, 22.6, 26.2, 30.5
ia = lambda t: fr(t, 0, 41, 12.5)
ib = lambda t: fr(t, T1, 37, 12.5)
ic = lambda t: fr(t, T2, 41, 12.5)
id_ = lambda t: fr(t, T3, 42, 12.6)
ie = lambda t: fr(t, T4, 43, 12.4)
if_ = lambda t: fr(t, T5, 38, 12.6)
ig = lambda t: fr(t, T6, 47, 12.1)
ih = lambda t: fr(t, T7, 45, 12.3)
ii = lambda t: fr(t, T8, 53, 12.2)
ij = lambda t: fr(t, TQ, 74, 12.1)
DUSK_ = ((1.10, .90, .78), (8, 4, 4)); SUNNY = ((1.04, 1.02, .98), (4, 4, 2)); WARM = ((1.06, .96, .82), (6, 3, 0)); NITE_ = ((.60, .64, .92), (4, 8, 24))
def glow(im, x, y, r, c=(96, 62, 8), k=.55):
    """등불 번짐: 도트 무늬로만 밝힌다"""
    m = np.clip(1 - np.hypot(XS - x, YS - y) / r, 0, 1) * k > BT; a = np.asarray(im).astype(float); a[m] = a[m] * .84 + np.array(c); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
@lru_cache(40)
def shot(n, i, mode=SUNNY):
    """3D 한 장. 낮·노을 하늘은 뭉게구름, 밤은 별하늘+등불. mode=(곱, 더하기)"""
    a = A(K0(n, i)); hz = a.get("hz"); ni = mode is NITE_; c = PP.seq(D, n, have(n, i)).convert("RGBA"); q = np.asarray(c).astype(float); rgb = q[..., :3]
    if ni:
        lit = (rgb[..., 0] > 228) & (rgb[..., 1] > 160) & (rgb[..., 2] < 200) & (rgb[..., 0] - rgb[..., 2] > 62)                # 등불 색은 어둡게 하지 않는다
        warm = (rgb[..., 0] - rgb[..., 2] > 42) & (rgb[..., 0] > 84); pale = rgb.min(-1) > 196; rgb = np.where(lit[..., None], rgb, np.where(pale[..., None], rgb * np.array((.84, .88, .98)), np.where(warm[..., None], rgb * np.array((.86, .74, .76)) + np.array((4, 5, 14)), rgb * np.array(mode[0]) + np.array(mode[1])))); mo = a.get("moon"); m = (int(mo[0]), int(mo[1]), 20) if mo and -40 < mo[0] < 400 and 0 < mo[1] < 640 else None; im = N.sky(m).convert("RGB").copy()
    else:
        rgb = rgb * np.array(mode[0]) + np.array(mode[1]); im = px_tone.sky(max(120, int(hz[1]) + 30), 5).convert("RGB") if hz else Image.new("RGB", (W, H), (60, 58, 40)); im = Image.fromarray((np.asarray(im).astype(float) * np.array(mode[0]) + np.array(mode[1])).clip(0, 255).astype(np.uint8))
    im.paste(Image.fromarray(rgb.clip(0, 255).astype(np.uint8)), (0, 0), Image.fromarray(q[..., 3].astype(np.uint8)))
    if ni:
        for k, v in a.items():
            if k[0] == "l" and k != "lo" and v and -30 < v[0] < 390 and 0 < v[1] < 640: big = k in ("l0", "l1") and n in "abj"; im = glow(im, v[0], v[1], 50 if big else 13, (92, 58, 6), .62 if big else .8)
    return im
def air(im, t, c=(K[5], CREAM[1], S[1]), n=22): return L.dust(im, t, n, 5, 200, 620, -12, c)
NC = ((150, 170, 214), (232, 220, 170), S[1])
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
def puff(im, t, p, s, cols, n=7):
    """바퀴 뒤 흙먼지: 도트 뭉치가 커지며 흩어진다"""
    for k in range(n):
        u = (t * 1.3 + k / n) % 1; x = p[0] + s * (6 + 44 * u) + 8 * math.sin(k * 2.3); y = p[1] - 26 * u + 6 * math.cos(k * 1.7); r = 4 + 15 * u; im = L.put(im, cols[k % len(cols)], (np.hypot(XS - x, (YS - y) * 1.25) < r) & (BT < .62 * (1 - u)))
    return im
def s1(t):
    i = ia(t); im = shot("a", i, NITE_).copy(); a = A(K0("a", i)); cs = ((118, 104, 112), (86, 82, 104), (150, 130, 122))
    return air(puff(puff(im, t, a["w0"], -1, cs), t + .4, a["w1"], 1, cs), t, NC)
def s2(t):
    i = ib(t); im = shot("b", i, NITE_).copy(); m = A(K0("b", i))["mt"]
    return air(L.streaks(im, m[0], m[1], 90, 360, 14, 74, 104, int(t * 12)) if i in (4, 5, 6, 7) else im, t, NC)
def s3(t):
    i = ic(t); im = shot("c", i).copy(); a = A(K0("c", i)); cs = ((214, 196, 160), (190, 172, 142), (236, 222, 190))
    return air(puff(puff(im, t, a["w0"], -1, cs), t + .4, a["w1"], 1, cs) if 5 < i < 24 else im, t)
def s4(t): return air(shot("d", id_(t), NITE_).copy(), t, NC)
def s5(t): return air(shot("e", ie(t), DUSK_).copy(), t)
def s6(t): return air(shot("f", if_(t), NITE_).copy(), t, NC)
def s7(t): return air(shot("g", ig(t), DUSK_).copy(), t)
def s8(t): return air(shot("h", ih(t)).copy(), t)
def s9(t): return air(shot("i", ii(t), WARM).copy(), t)
def s10(t): return air(shot("j", ij(t), NITE_).copy(), t, NC)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=444): V.badge(h, 82, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="받는다"); V.badge(h, 226, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="공짜")
def o1(h, t): V.ask(h, t, -1, "택시를 타고", "전쟁터에 갔다고?")
def o2(h, t): card(h, t, 1, T1 + .05, "그럼 이 요금은", "누가 냈을까?", RD)
def o3(h, t): card(h, t, 2, T2 + .05, "1914년 9월 6일", "택시를 몽땅 세웠다", NV); t > T2 + 1.0 and px.tag(h, (20, 448), "전선으로 보낼 차가 급했다")
def o4(h, t): card(h, t, 3, T3 + .05, "밤 10시, 파리", "택시 약 630대", RD); t > T3 + .8 and px.tag(h, (20, 448), "그림은 그중 일부")
def o5(h, t): card(h, t, 4, T4 + .05, "한 대에 병사", "4~5명이 꾸역꾸역", RD)
def o6(h, t): card(h, t, 5, T5 + .05, "3단까지 넣어도", "시속 35km쯤", NV)
def o7(h, t):
    if t < T6b: card(h, t, 6, T6 + .05, "이 택시들이", "전투를 뒤집었다?", RD)
    else: card(h, t, 7, T6b, "사실 대부분은", "기차로 갔다!", GR); t > T6b + .5 and px.tag(h, (20, 448), "택시의 몫은 아주 작았다")
def o8(h, t): card(h, t, 8, T7 + .05, "그런데 요금은", "진짜 냈다!", RD) if t < T7 + 1.5 else (card(h, t, 9, T7 + 1.5, "영수증이 무려", "약 7만 프랑", RD), px.tag(h, (20, 448), "군이 낸 돈"))
def o9(h, t):
    if t < T8 + 2.3: card(h, t, 10, T8 + .05, "그중 기사 몫은", "평균 27%", NV); t > T8 + .7 and px.tag(h, (20, 448), "역사학자의 설명")
    else: card(h, t, 11, T8 + 2.3, "100개 중에", "내 건 27개…?", RD); px.tag(h, (20, 448), "엥 싶은 실화는 프로필에")
def o10(h, t): V.ask(h, t, TQ, "내가 택시 기사라면", "요금을 받는다?"); two(h, t, V.turn(t, TQ + .5, 2, 1.5), TQ + .2)
z_ = lambda a, b, k=.03, y=335: (lambda t: (180, y, 1.0 + k * in_out(seg(t, a, b))))
ep.scenes = [(0, s1, z_(0, T1), o1), (T1, s2, z_(T1, T2), o2), (T2, s3, z_(T2, T3), o3), (T3, s4, z_(T3, T4), o4), (T4, s5, z_(T4, T5), o5), (T5, s6, z_(T5, T6), o6), (T6, s7, z_(T6, T7, .02), o7), (T7, s8, z_(T7, T8), o8), (T8, s9, z_(T8, TQ), o9), (TQ, s10, z_(TQ, T, .03), o10)]
ep.shakes = [(.25, 2), (1.5, 2), (T1 + 4 / 12.5, 2), (T2 + 12 / 12.5, 2)] + [(T4 + k / 12.4, 2) for k in (4, 10, 16, 22, 29)] + [(T6 + 16 / 12.1, 3), (T7 + .1, 2), (T8 + 2.3, 2)]
q_ = lambda t0, i, f=12.5: t0 + i / f
SFX = [(0, "whoosh_rise"), (.10, "clank")] + [(.25 + .25 * k, "clank" if k % 3 == 0 else "tick") for k in range(11)] + [(.9, "pop_8bit"), (2.0, "blip_soft"), (T1, "whoosh_soft"), (T1 + .08, "pop_low"), (q_(T1, 4), "clank")] + [(q_(T1, 7 + 2.4 * k), "tick") for k in range(12)] + [(q_(T1, 26), "buzz_down"),
    (T2, "whoosh_soft"), (T2 + .08, "pop_low"), (T2 + .3, "radar_ping"), (q_(T2, 11), "whoosh_rise"), (q_(T2, 13), "hit_crunch"), (q_(T2, 20), "blip_soft"), (q_(T2, 25), "pop_8bit"), (q_(T2, 30), "blip_soft"), (q_(T2, 35), "tick"), (T3, "whoosh_soft"), (T3 + .08, "pop_low")] + [(T3 + .35 + .21 * k, "tick" if k % 3 else "clank") for k in range(12)] + [(T3 + .5, "coin_get"),
    (T4, "whoosh_soft"), (T4 + .08, "pop_low")] + [(q_(T4, k, 12.4), "pop_8bit") for k in (4, 10, 16, 22, 29)] + [(q_(T4, k + 2, 12.4), "clank") for k in (4, 10, 16, 22, 29)] + [(T4 + 2.85, "buzz_down"), (T5, "whoosh_soft"), (T5 + .08, "pop_low")] + [(T5 + .4 + .26 * k, "tick" if k % 2 else "clank") for k in range(9)] + [(T6, "whoosh_soft"), (T6 + .08, "pop_low"), (T6 + .5, "tick"), (T6 + .7, "whoosh_rise"), (T6 + 1.1, "clank"), (T6b, "hit_crunch")] + [(T6b + .3 + .3 * k, "clank" if k % 2 else "tick") for k in range(6)] + [
    (T7, "whoosh_soft"), (T7 + .08, "pop_low")] + [(T7 + .3 + .16 * k, "tick") for k in range(7)] + [(T7 + 1.5, "coin_get")] + [(T7 + 1.75 + .22 * k, "coin_get" if k % 3 == 0 else "tick") for k in range(8)] + [(T8, "whoosh_soft"), (T8 + .08, "pop_low")] + [(T8 + .75 + .17 * k, "tick") for k in range(9)] + [(T8 + 2.3, "buzz_down"), (T8 + 2.7, "blip_soft"), (T8 + 3.1, "tick"), (T8 + 3.5, "blip_soft"), (T8 + 3.9, "tick"),
    (TQ, "whoosh_soft"), (TQ + .2, "pop_8bit"), (TQ + .34, "pop_8bit")] + [(TQ + .8 + .42 * k, "blip_soft" if k % 3 else "clank") for k in range(12)] + [(T - .35, "whoosh_rise")]; SFX.sort()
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
