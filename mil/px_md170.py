"""MD170 전역했는데 또 입대하라고? (군대 공감 원리, 픽셀 v3, 34.2초 논쟁형). 3D는 mil/assets_px_redream.py → px3/MD170
흐름: 거울 속 군복 입은 내가 나를 끌고 간다 → 1번 꿈: 보급품이 또 쌓인다 → 휴, 꿈이었다 → 2번 꿈: 뜯어도 뜯어도 D-1 → 290명 조사(군대 꿈 60.7%, 그중 또 불려 간 꿈 59.7%) → 이미 붙은 시험을 또 치는 꿈과 닮음 → 프로이트는 위로로 풀었다(해석일 뿐) → 두 꿈의 근거 → 더 무서운 꿈은?
지킬 것: 59.7%는 군대 꿈을 꾼 사람 가운데의 비율, 튀르키예 조사임을 밝힌다. 병·외상과 연결하지 않는다. 통지서 양식을 그리지 않는다. 승자를 정하지 않는다.
사용: python -X utf8 mil/px_md170.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD170)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_night as N                                  # 달빛 밤. 낮 장면이 섞여 밝은 톤 day()는 부르지 않는다
from px_kit3 import *
import px_ppl as PP; PP.setup()
import px_vote as V
px.SAFE = True
import px_tone; px_tone.plate()
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 34.2; BGM = "lab"
ep = Ep(ID, T, D, colors=56); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
z = lambda t, a, b, z0, z1: z0 + (z1 - z0) * (.55 * out_cubic(seg(t, a, a + .9)) + .45 * seg(t, a, b))   # 처음 빠르고 끝까지 조금씩 움직이는 줌
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps)))                                   # 한 번만 재생하는 장 번호
WARM, GOLD_, AMB = ((1.06, .99, .90), (4, 2, 0)), ((1.10, .98, .80), (8, 2, -4)), ((1.10, .96, .76), (4, 0, -4))      # 저녁 방 · 노을 · 오후 교실
@lru_cache(40)
def shot(n, i, mode):
    """3D 한 장. mode: n=달빛 밤, 그 밖은 낮 색에 빛깔(곱, 더하기)을 물들인다"""
    q = K0(n, i); a = A(q); mo = a.get("moon")
    if mode == "n": return N.scene(D, q, moon=(int(mo[0]), int(mo[1]), 20) if mo else None, soft=True).convert("RGB")
    im = Image.new("RGB", (W, H), (244, 196, 112)); c = PP.seq(D, n, have(n, i)); im.paste(c, (0, 0), c)
    if mode: a = np.asarray(im).astype(float) * np.array(mode[0]) + np.array(mode[1]); im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    return im
def room(n, i, t, mode="n"): return L.dust(shot(n, i, mode).copy(), t, 22, 5, 200, 620, -12, (K[5], CREAM[1], S[1]))
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
NV = (46, 92, 150)
T1, T2, T3, T4, T4b, T5, T6, T6b, T7, TQ = 3.3, 6.7, 9.4, 13.8, 16.3, 18.4, 21.8, 24.2, 26.2, 30.2
ia = lambda t: fr(t, 0, 40, 12.2)
ib = lambda t: fr(t, T1, 42, 12.5)
ic = lambda t: fr(t, T2, 32, 12)
id_ = lambda t: fr(t, T3, 54, 12.4)
ie = lambda t: fr(t, T4, 56, 12.3)
if_ = lambda t: fr(t, T5, 42, 12.5)
ig = lambda t: fr(t, T6, 52, 12)
ih = lambda t: fr(t, T7, 96, 12)
def s1(t): return room("a", ia(t), t, WARM)
def s2(t): return room("b", ib(t), t, None)
def s3(t): return room("c", ic(t), t)
def s4(t): return room("d", id_(t), t, GOLD_)
def s5(t): return room("e", ie(t), t)
def s6(t): return room("f", if_(t), t, AMB)
def s7(t): return room("g", ig(t), t, GOLD_)
def s8(t): return room("h", ih(t), t)
# ---------------- 글자(고정층) ----------------
TEAR = [6, 15, 19, 22, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53]
def two(h, t, hot=-1, t0=-9, y=446): V.badge(h, 72, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="또 입대"); V.badge(h, 220, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="안 끝남")
def o1(h, t): V.ask(h, t, -1, "전역했는데", "또 입대하라고?")
def o2(h, t): card(h, t, 1, T1 + .05, "1번 꿈: 다녀왔는데", "전부 처음부터", L.RED)
def o3(h, t):
    q = T2 + 1.75
    if t < q: card(h, t, 2, T2 + .25, "휴… 꿈이었다", "진짜 전역했다", NV) if t > T2 + .25 else None
    else: card(h, t, 2, q, "스르르…", "다시 잠들면?", INK)
def o4(h, t):
    card(h, t, 3, T3 + .05, "2번 꿈: 뜯고 또 뜯어도", "내일이 안 온다", L.RED); n = sum(id_(t) >= a for a in TEAR)
    if n: title(h, 196, 424, str(n), GOLD[2], 3); px.tag(h, (232, 440), "장째")
def o5(h, t):
    if t < T4b: card(h, t, 4, T4 + .05, "군대 꿈을 꿔 봤다", "290명 중 60.7%", NV)
    else: card(h, t, 5, T4b, "그중 또 불려 갔다", "59.7%", L.RED)
    t > T4 + .5 and px.tag(h, (20, 446), "튀르키예 논문"); t > T4 + .9 and px.tag(h, (178, 446), "20명으로 그림")
FL = T5 + 14 / 12.5
def o6(h, t):
    card(h, t, 6, T5 + .05, "이미 붙은 시험을", "꿈에서 또 친다?", INK)
    if FL <= t < FL + .8: title(h, 84, 372, "흐물…", GOLD[2], 1); px.en_out(h, 84, 397, "흐물…")
BP = T6 + 21 / 12
def o7(h, t):
    if t < T6b: card(h, t, 7, T6 + .05, "프로이트의 해석은", "그때도 해냈잖아!", GOLD[0])
    else: card(h, t, 8, T6b, "그런데 이건 해석일 뿐", "정답은 아직 없다", INK); t > T6b + .3 and px.tag(h, (22, 446), "웃픈 군대 이야기는 프로필에")
def o8(h, t):
    if t < TQ:
        k = int(t >= T7 + 2.0); card(h, t, 9 + k, T7 + .05 + 1.95 * k, *(("1 또 입대하는 꿈", "전부 처음부터", NV), ("2 전역이 안 오는 꿈", "끝이 안 보인다", L.RED))[k]); two(h, t, k, T7 + .3); return
    V.ask(h, t, TQ, "둘 중에 하나라면", "더 무서운 꿈은?"); two(h, t, V.turn(t, TQ + .5, 2, .36))
ep.scenes = [(0, s1, lambda t: (180, 335, 1.0 + .03 * seg(t, 0, T1)), o1), (T1, s2, lambda t: (180, 340, 1.0 + .03 * in_out(seg(t, T1, T2))), o2), (T2, s3, lambda t: (180, 335, 1.0 + .04 * in_out(seg(t, T2, T3))), o3), (T3, s4, lambda t: (180, 335, 1.0 + .03 * seg(t, T3, T4)), o4),
    (T4, s5, lambda t: (180, 335, 1.0 + .04 * in_out(seg(t, T4b - .1, T4b + .4))), o5), (T5, s6, lambda t: (180, 340, 1.0 + .03 * in_out(seg(t, T5, T6))), o6), (T6, s7, lambda t: (180, 335, 1.0 + .04 * in_out(seg(t, BP - .1, BP + .2))), o7), (T7, s8, lambda t: (180, 335, 1.0 + .03 * in_out(seg(t, T7, T))), o8)]
ep.shakes = [(24 / 12.2, 2), (T1 + 32 / 12.5, 3), (BP, 2)]
b_ = lambda i: T1 + i / 12.5
d_ = lambda i: T3 + i / 12.4
e_ = lambda i: T4 + i / 12.3
SFX = [(0, "whoosh_rise"), (.2, "pop_low"), (.9, "blip_soft"), (15 / 12.2, "whoosh_soft"), (20 / 12.2, "clank"), (24 / 12.2, "hit_crunch"), (24 / 12.2 + .1, "whoosh_rise"), (2.75, "buzz_down"), (T1, "whoosh_soft"), (T1 + .1, "pop_low")] + [(b_(a + 3), "pop_8bit" if j % 2 else "pop_low") for j, a in enumerate((2, 7, 11, 15, 19, 23))] + [(b_(27), "whoosh_soft"), (b_(32), "hit_crunch"), (b_(32) + .05, "clank"), (b_(37), "buzz_down"),
    (T2, "whoosh_rise"), (T2 + .27, "pop_low"), (T2 + .8, "blip_soft"), (T2 + 1.2, "blip_soft"), (T2 + 1.75, "pop_low"), (T2 + 2.2, "buzz_down"), (T3, "whoosh_soft"), (T3 + .1, "pop_low"), (d_(11), "blip_soft")] + [(d_(a), "whoosh_soft" if j < 4 else "tick" if j % 2 else "blip") for j, a in enumerate(TEAR)] + [(T4, "whoosh_soft"), (T4 + .05, "pop_low")] + [(e_(3 + 1.35 * k * 1.0), "pop_8bit" if k % 3 == 0 else "tick") for k in range(12)] + [(e_(24), "blip_soft"), (T4b, "pop_low")] + [(e_(31 + 2.2 * r), "blip" if r % 2 else "pop_8bit") for r in range(7)] + [(e_(50), "coin_get"),
    (T5, "whoosh_soft"), (T5 + .1, "pop_low"), (T5 + .6, "tick"), (T5 + .85, "tick"), (FL, "buzz_down")] + [(T5 + (a + 4) / 12.5, "whoosh_soft" if j % 2 else "tick") for j, a in enumerate(range(20, 40, 3))] + [(T6, "whoosh_soft"), (T6 + .1, "pop_low"), (T6 + .7, "blip_soft"), (T6 + 1.15, "blip_soft"), (BP, "clank"), (BP + .06, "jingle_up"), (T6b, "pop_low"), (T6b + .35, "coin_get"), (T6b + .75, "pop_8bit"), (T6b + 1.2, "blip_soft"), (T6b + 1.6, "blip_soft"),
    (T7, "whoosh_soft"), (T7 + .1, "pop_low"), (T7 + .35, "pop_8bit"), (T7 + .5, "pop_8bit"), (T7 + .9, "clank"), (T7 + 1.4, "blip_soft"), (T7 + 2.0, "pop_low"), (T7 + 2.4, "whoosh_soft"), (T7 + 2.9, "tick"), (T7 + 3.4, "blip_soft"), (TQ, "pop_low"), (TQ + .15, "pop_8bit")] + [(TQ + .5 + .36 * k, "blip_soft") for k in range(7)] + [(T7 + 82 / 12, "zap"), (T - .35, "whoosh_rise")]; SFX.sort()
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
