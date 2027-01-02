"""MD176 엄마 전화에 관등성명을 댔다고? (군대 공감 원리, 픽셀 v3, 36.6초 논쟁형). 3D는 mil/assets_px_habit.py → px3/MD176
흐름: 소파에서 튀어 올라 차렷 → 엄마는 밥 먹었냐고 물었을 뿐 → 입이 먼저 나갔다 → 풀밭에 나는 길(18~254일) → 영화관의 일주일 된 팝콘 → 회의실에선 덜 먹는다(장소가 신호) → 울리는 벨 → 친구와 발맞춤(56번 중 26번) → 거리에선 약 6% → 더 민망한 건?
지킬 것: 연구는 일반인 대상이라고 밝힌다. 군인 조사처럼 쓰지 않는다. 계급 조롱·혼나는 장면·부대 이름·군필 미필 비교·질병 연결 없음. 승자를 정하지 않는다.
사용: python -X utf8 mil/px_md176.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD176)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_night as N                                  # 영화관만 어두운 톤
from px_kit3 import *
import px_ppl as PP; from px_food import FM; from px_wild_mat import WM; PP.PM.update(FM); PP.PM.update(WM); PP.setup()
import px_vote as V
px.SAFE = True
import px_tone; px_tone.plate()                         # 낮·영화관·노을이 섞여 day()는 부르지 않는다
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 36.6; BGM = "lab"
ep = Ep(ID, T, D, colors=60); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps)))                                   # 한 번만 재생하는 장 번호
RD, NV, GR = L.RED, (46, 92, 150), (30, 116, 92)
T1, T2, T3, T3b, T4, T4b, T5, T6, T7, T7b, T8, TQ = 3.2, 6.6, 10.0, 11.9, 14.2, 16.2, 18.2, 21.0, 24.2, 26.2, 28.4, 31.8
ia = lambda t: fr(t, 0, 40, 12.5)
ib = lambda t: fr(t, T1, 42, 12.4)
ic = lambda t: fr(t, T2, 42, 12.4)
id_ = lambda t: fr(t, T3, 52, 12.4)
ie = lambda t: fr(t, T4, 50, 12.5)
if_ = lambda t: fr(t, T5, 34, 12.2)
ig = lambda t: fr(t, T6, 40, 12.5)
ih = lambda t: fr(t, T7, 52, 12.4)
ii = lambda t: fr(t, T8, 42, 12.4)
ij = lambda t: fr(t, TQ, 58, 12.1)
DUSK_ = ((1.10, .92, .78), (8, 4, 2)); SUNNY = ((1.04, 1.02, .98), (4, 4, 2))
@lru_cache(40)
def shot(n, i, mode=SUNNY):
    """3D 한 장. 창밖·하늘은 뭉게구름. mode=(곱, 더하기)로 빛깔을 물들인다"""
    a = A(K0(n, i)); hz = a.get("hz"); im = px_tone.sky(max(120, int(hz[1]) + 30), 5).convert("RGB") if hz else Image.new("RGB", (W, H), (60, 58, 40)); c = PP.seq(D, n, have(n, i)); im.paste(c, (0, 0), c)
    a = np.asarray(im).astype(float) * np.array(mode[0]) + np.array(mode[1]); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
@lru_cache(40)
def dark(n, i): return N.scene(D, K0(n, i), soft=True).convert("RGB")
def air(im, t, c=(K[5], CREAM[1], S[1]), n=22): return L.dust(im, t, n, 5, 200, 620, -12, c)
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
def s1(t): return air(shot("a", ia(t)).copy(), t)
OOP = T1 + 23 / 12.4
def s2(t):
    i = ib(t); im = shot("b", i).copy(); a = A(K0("b", i)); x, y = a["ph"][:2]
    if i < 22 and i % 5 < 3: im = L.streaks(im, x - 6, y, 180, 70, 14, 30, 74, int(t * 15))                 # 전화기에서 터져 나오는 목소리
    d = ImageDraw.Draw(im); px_, py_ = a["pot"][:2]
    for k in range(7): u = (t * .7 + k / 7) % 1; r = 3 + int(5 * u); q = (px_ + 12 * math.sin(5 * u + k * 2), py_ - 66 * u); m = (np.hypot(XS - q[0], YS - q[1]) < r + 3) & (np.hypot(XS - a["head"][0], YS - a["head"][1]) > 88) & (BT < .7 * (1 - u)); im = L.put(im, (250, 246, 226), m)
    return air(im, t)
def s3(t):
    i = ic(t); im = shot("c", i).copy(); m = A(K0("c", i))["mouth"]
    return air(L.streaks(im, m[0], m[1], 90, 180, 16, 96, 150, int(t * 15)) if i < 21 and i % 4 < 2 else im, t)
def s4(t): return air(shot("d", id_(t)).copy(), t, ((250, 246, 220), (236, 226, 150), K[5]), 30)
def s5(t):
    i = ie(t); im = dark("e", i).copy(); p = A(K0("e", i))["pj"]; f = .22 + .05 * math.sin(t * 17) + .04 * math.sin(t * 7.3)
    return L.dust(N.beam(im, [(p[0] - 8, p[1]), (p[0] + 8, p[1]), (-60, 640), (-60, 250)], f), t, 34, 5, 150, 560, -10, ((196, 206, 226), (236, 232, 206), (150, 160, 196)))
def s6(t): return air(shot("f", if_(t)).copy(), t)
def s7(t):
    i = ig(t); im = shot("g", i).copy(); p = A(K0("g", i))["ph"]
    if i % 10 < 7:
        u = (i % 10 + (t * 12.5) % 1) / 7
        for k in (0, .33, .66): r = 26 + 58 * ((u + k) % 1); R = np.hypot((XS - p[0]), (YS - p[1]) * 1.5); im = L.put(im, (255, 232, 130), (abs(R - r) < 2.2) & (BT < 1 - ((u + k) % 1)))
    return air(im, t)
def s8(t): return air(shot("h", ih(t), DUSK_).copy(), t)
def s9(t): return air(shot("i", ii(t)).copy(), t)
def s10(t): return air(shot("j", ij(t)).copy(), t)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=444): V.badge(h, 82, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="전화"); V.badge(h, 226, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="걸음")
def o1(h, t): V.ask(h, t, -1, "엄마 전화에", "관등성명을 댔다고?")
def o2(h, t): card(h, t, 1, OOP, "엄마 왈", "밥은 먹었니…?", GR) if t >= OOP else card(h, t, 1, T1 + .05, "네! 상병!", "밀·리·도·트!", RD)
MO_ = T2 + 22 / 12.4
def o3(h, t): card(h, t, 2, MO_, "아차!", "엄마였지…", NV) if t >= MO_ else card(h, t, 2, T2 + .05, "머리는 아직인데", "입이 먼저 출발!", RD)
def o4(h, t):
    if t < T3b: card(h, t, 3, T3 + .05, "자꾸 걸으면", "풀밭에도 길이 난다", GR); return
    card(h, t, 4, T3b, "습관이 자리 잡기까지", "18일~254일", RD); t > T3b + .4 and px.tag(h, (20, 448), "일반인 습관 연구, 254일은 추정")
def o5(h, t):
    if t < T4b: card(h, t, 5, T4 + .05, "일주일 된", "눅눅한 팝콘을?", RD)
    else: card(h, t, 5, T4b, "늘 먹던 사람은", "똑같이 먹었다!", RD)
    if t > T4 + .7: px.tag(h, (20, 448), "늘 먹던 사람"); px.tag(h, (170, 448), "어쩌다 먹는 사람")
def o6(h, t): card(h, t, 6, T5 + .05, "회의실에서 주니", "확 덜 먹었다", NV); t > T5 + .7 and px.tag(h, (20, 448), "맛보다 장소가 먼저였다")
RG = T6 + 1.5
def o7(h, t):
    if t < RG: card(h, t, 7, T6 + .05, "습관을 깨운 건", "익숙한 신호", GR)
    else: card(h, t, 8, RG, "그럼 내 몸엔", "이 벨소리가?", RD); px.tag(h, (20, 448), "엥 싶은 원리는 프로필에")
def o8(h, t):
    if t < T7b: card(h, t, 9, T7 + .05, "친구랑 걷는데", "발이 착착 맞는다?", RD)
    else: card(h, t, 10, T7b, "시킨 적 없는데도", "56번 중 26번", GR); t > T7b + .4 and px.tag(h, (20, 448), "14쌍이 나란히 걸은 실험")
def o9(h, t): card(h, t, 11, T8 + .05, "그런데 실제 거리에선", "약 6%만 발맞춤", RD); t > T8 + 1.1 and px.tag(h, (20, 448), "17쌍 중 1쌍꼴(계산값)")
def o10(h, t): V.ask(h, t, TQ, "휴가 나와서", "더 민망한 건?"); two(h, t, V.turn(t, TQ + .5, 2, 1.2), TQ + .2)
z_ = lambda a, b, k=.03, y=335: (lambda t: (180, y, 1.0 + k * in_out(seg(t, a, b))))
ep.scenes = [(0, s1, z_(0, T1), o1), (T1, s2, z_(T1, T2), o2), (T2, s3, z_(T2, T3, .02), o3), (T3, s4, z_(T3, T4), o4), (T4, s5, z_(T4, T5), o5), (T5, s6, z_(T5, T6), o6), (T6, s7, z_(T6, T7), o7), (T7, s8, z_(T7, T8), o8), (T8, s9, z_(T8, TQ), o9), (TQ, s10, z_(TQ, T, .03), o10)]
ep.shakes = [(4.5 / 12.5, 3), (T1 + .05, 2), (T2 + .1, 2), (MO_, 2), (T6 + 29 / 12.5, 2), (T7 + 15 / 12.4, 1), (T7 + 35 / 12.4, 1)]
q_ = lambda t0, i, f=12.4: t0 + i / f
SFX = [(0, "whoosh_rise"), (.12, "radar_ping"), (4.6 / 12.5, "clank")] + [(q_(0, k, 12.5), "pop_8bit") for k in (8, 13, 18, 23, 28)] + [(q_(0, 31, 12.5), "buzz_down"), (2.9, "tick"),
    (T1, "whoosh_soft"), (T1 + .08, "pop_low")] + [(q_(T1, k), "clank") for k in (5, 10, 15, 20)] + [(OOP, "pop_low"), (OOP + .3, "blip_soft"), (OOP + .8, "coin_get"), (T2, "whoosh_soft"), (T2 + .08, "pop_low")] + [(q_(T2, k), "pop_8bit") for k in (4, 8, 12, 16, 20)] + [(MO_, "hit_crunch"), (MO_ + .4, "blip_soft"), (MO_ + .75, "clank"), (MO_ + 1.1, "blip_soft"),
    (T3, "whoosh_soft"), (T3 + .08, "pop_low")] + [(T3 + .45 + .28 * k, "tick") for k in range(12)] + [(T3b, "whoosh_rise"), (T3b + .1, "coin_get"), (T4, "whoosh_soft"), (T4 + .08, "pop_low"), (q_(T4, 7, 12.5), "blip_soft"), (q_(T4, 13, 12.5), "buzz_down")] + [(q_(T4, 3 + 8 * k, 12.5), "tick") for k in range(6)] + [(T4b, "pop_low"), (T4b + .3, "whoosh_soft"), (T4b + .9, "blip"),
    (T5, "whoosh_soft"), (T5 + .08, "pop_low"), (T5 + .3, "tick"), (T5 + .7, "buzz_down"), (T5 + 1.25, "whoosh_soft"), (T5 + 1.55, "clank"), (T5 + 2.1, "blip_soft"), (T6, "whoosh_soft"), (T6 + .1, "radar_ping"), (T6 + .5, "blip_soft"), (T6 + .9, "radar_ping"), (RG, "pop_low"), (T6 + 1.7, "radar_ping"), (q_(T6, 28, 12.5), "whoosh_rise"), (q_(T6, 31, 12.5), "clank"), (T6 + 2.8, "radar_ping"),
    (T7, "whoosh_soft"), (T7 + .08, "pop_low")] + [(T7 + .25 + .524 * k, "clank" if k % 2 else "tick") for k in range(8)] + [(q_(T7, 11), "whoosh_rise"), (T7b, "coin_get"), (q_(T7, 24), "pop_8bit"), (q_(T7, 31), "whoosh_rise"), (T8, "whoosh_soft"), (T8 + .08, "pop_low"), (T8 + .5, "blip_soft"), (q_(T8, 12), "coin_get"), (T8 + 1.5, "blip"), (T8 + 2.0, "tick"), (T8 + 2.5, "tick"), (T8 + 3.0, "blip_soft"),
    (TQ, "whoosh_soft"), (TQ + .2, "pop_8bit"), (TQ + .34, "pop_8bit")] + [(TQ + .7 + .42 * k, "blip_soft" if k % 3 else "radar_ping") for k in range(9)] + [(T - .35, "whoosh_rise")]; SFX.sort()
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
