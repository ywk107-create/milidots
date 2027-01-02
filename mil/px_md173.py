"""MD173 비둘기가 미사일을 조종한다고? (픽셀 v3, 36.2초 논쟁형). 3D는 mil/assets_px_pigeon.py → px3/MD173
흐름: 화면 너머에서 콕콕 쪼는 조종사 → 구름 위 글라이더의 유리 코에 비둘기 → 쪼면 낟알, 쪼는 자리가 방향 → 한 마리가 나비에 한눈팔면? 세 마리 다수결 → 북·나팔에도 콕콕 → 시범은 훌륭, 그런데 웃음 → 취소, 짐 싸는 비둘기 → 6년 뒤에도 콕 → 내가 결정한다면?
지킬 것: 실전에 쓰이지 않았음을 밝힌다. 비둘기가 다치는 장면·사람과 도시 표적·장치의 자세한 구조·국기를 그리지 않는다. 승자를 정하지 않는다.
사용: python -X utf8 mil/px_md173.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD173)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
from px_kit3 import *
import px_ppl as PP
PP.PM.update(pgray=((.30, .34, .50), ((54, 62, 88), (112, 124, 152), (184, 196, 210))), plum=((.42, .10, .42), ((66, 34, 74), (128, 70, 128), (200, 140, 186))), winb=((.35, .95, .25), ((60, 150, 70), (120, 220, 100), (214, 255, 170)))); PP.setup()
import px_vote as V
px.SAFE = True
import px_tone; px_tone.plate()
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 36.2; BGM = "horizon"
ep = Ep(ID, T, D, colors=56); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
z = lambda t, a, b, z0, z1: z0 + (z1 - z0) * (.55 * out_cubic(seg(t, a, a + .9)) + .45 * seg(t, a, b))   # 처음 빠르고 끝까지 조금씩 움직이는 줌
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps)))                                   # 한 번만 재생하는 장 번호
@lru_cache(4)
def dusk(hz, sx, seed=3): return L.sky(hz, seed, (sx, None)).convert("RGB")
@lru_cache(40)
def cut(n, i): return PP.seq(D, n, have(n, i))
@lru_cache(40)
def inn(n, i, mode):
    """실내 한 장: 창밖까지 3D. mode=(곱, 더하기) 빛깔"""
    im = Image.new("RGB", (W, H), (60, 52, 66)); c = cut(n, i); im.paste(c, (0, 0), c); a = np.asarray(im).astype(float) * np.array(mode[0]) + np.array(mode[1]); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
DAY, LAMP, COOL, EVE = ((1.06, 1.02, .94), (6, 4, 0)), ((1.12, 1.0, .82), (8, 4, -2)), ((.98, 1.04, 1.06), (4, 6, 8)), ((1.12, .96, .84), (8, 0, 2))
def air(im, t, n=20): return L.dust(im.copy(), t, n, 5, 190, 600, -10, (K[5], CREAM[1], S[1]))
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
NV = (46, 92, 150)
T1, T2, T2b, T3, T3b, T4, T5, T5b, T6, T7, T7b, T8, TQ = 3.4, 6.8, 9.0, 11.0, 13.3, 15.2, 18.6, 20.9, 22.8, 26.2, 28.2, 30.0, 32.6
ia = lambda t: fr(t, 0, 42, 12.3)
ib = lambda t: fr(t, T1, 42, 12.3)
ic = lambda t: fr(t, T2, 52, 12.3)
id_ = lambda t: fr(t, T3, 52, 12.3)
ie = lambda t: fr(t, T4, 42, 12.3)
if_ = lambda t: fr(t, T5, 52, 12.3)
ig = lambda t: fr(t, T6, 42, 12.3)
ih = lambda t: fr(t, T7, 46, 12.1)
def ii(t): x = (t - T8) * 12; return fr(t, T8, 62, 12) if x < 52 and t < T - .9 else max(0, min(61, int(51 + (t - (T - .9)) * 12))) if t > T - .9 else int(26 + (x - 52) % 26)     # 끝까지 움직이다가 마지막에 화면 쪽으로 콕
def s1(t):
    im = L.cloudsea(dusk(470, 250).copy(), 430, t * 60, seed=20, near=False); c = cut("a", ia(t)); im = im.convert("RGB"); im.paste(c, (0, 0), c); return im
def s2(t):
    u = t - T1; im = L.cloudsea(dusk(420, 300).copy(), 400, 300 + u * 110, seed=20).convert("RGB"); c = cut("b", ib(t)); im.paste(c, (0, int(4 * math.sin(u * 2.2))), c); d = ImageDraw.Draw(im)
    for k in range(9): y = 215 + (k * 53) % 330; x = W + 60 - ((u * (420 + 60 * (k % 3)) + k * 97) % (W + 160)); d.line([x, y, x + 26 + 9 * (k % 4), y - 3], fill=CREAM[2] if k % 2 else K[5], width=1)     # 스쳐 가는 바람
    return im
def s3(t): return air(inn("c", ic(t), DAY), t)
def s4(t): return air(inn("d", id_(t), COOL), t)
def s5(t): return air(inn("e", ie(t), LAMP), t, 34)
def s6(t): return air(inn("f", if_(t), DAY), t)
def s7(t):
    u = t - T6; im = L.cloudsea(dusk(470, 120, 5).copy(), 440, 90 + u * 9, seed=31, near=False).convert("RGB"); c = cut("g", ig(t)); im.paste(c, (0, 0), c); return L.dust(im, t, 30, 8, 220, 600, -14, (K[5], GOLD[2], CREAM[1]))
def s8(t): return air(inn("h", ih(t), EVE), t)
def s9(t): return air(inn("i", ii(t), LAMP), t)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=448): V.badge(h, 78, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="맡긴다"); V.badge(h, 222, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="못 맡긴다")
def o1(h, t): V.ask(h, t, -1, "비둘기가 미사일을", "조종한다고?")
def o2(h, t): card(h, t, 1, T1 + .05, "1940년대, 진짜로", "시험한 계획", L.RED); t > T1 + .6 and px.tag(h, (20, 446), "미국 · 스키너 연구팀")
def o3(h, t):
    if t < T2b: card(h, t, 2, T2 + .05, "표적을 콕 쪼면", "낟알이 또르르!", INK)
    else: card(h, t, 3, T2b, "쪼는 자리가", "곧 가는 방향!", NV)
def o4(h, t):
    if t < T3b: card(h, t, 4, T3 + .05, "한 마리가 나비에", "한눈팔면?", INK)
    else: card(h, t, 5, T3b, "둘만 맞으면 간다", "세 마리의 다수결!", NV)
def o5(h, t): card(h, t, 6, T4 + .05, "시끄럽고 흔들려도", "콕콕콕콕!", L.RED)
def o6(h, t):
    if t < T5b: card(h, t, 7, T5 + .05, "심사하는 날", "시범은 훌륭했다", NV)
    else: card(h, t, 8, T5b, "그런데 진짜 새를", "보자 웃음이 샜다", L.RED)
def o7(h, t): card(h, t, 9, T6 + .05, "결국 계획은 취소", "실전엔 안 쓰였다", INK); t > T6 + 1.7 and px.tag(h, (20, 446), "믿기 힘든 계획은 프로필에")
def o8(h, t):
    if t < T7b: card(h, t, 10, T7 + .05, "6년이 흐른 뒤", "다시 보여 주니", INK)
    else: card(h, t, 11, T7b, "또 정확히 콕!", "안 잊었다", GOLD[0])
def o9(h, t):
    if t < TQ: k = int(t >= T8 + 1.3); card(h, t, 12 + k, T8 + .05 + 1.25 * k, *(("1 맡긴다", "집중력은 최고!", NV), ("2 못 맡긴다", "살아 있는 새라고?", L.RED))[k]); two(h, t, k, T8 + .25); return
    V.ask(h, t, TQ, "1940년대로 간다면", "나의 결정은?"); two(h, t, V.turn(t, TQ + .5, 2, .36))
ep.scenes = [(0, s1, lambda t: (180, 330, 1.0 + .03 * seg(t, 0, T1)), o1), (T1, s2, lambda t: (190, 330, 1.0 + .03 * in_out(seg(t, T1, T2))), o2), (T2, s3, lambda t: (180, 340, 1.0 + .04 * in_out(seg(t, T2b - .1, T2b + .4))), o3), (T3, s4, lambda t: (180, 335, 1.0 + .03 * in_out(seg(t, T3, T4))), o4),
    (T4, s5, lambda t: (180, 335, 1.0 + .03 * in_out(seg(t, T4, T5))), o5), (T5, s6, lambda t: (180, 330, 1.0 + .05 * in_out(seg(t, T5b - .1, T5b + .5))), o6), (T6, s7, lambda t: (170, 340, 1.0 + .04 * in_out(seg(t, T6, T7))), o7), (T7, s8, lambda t: (180, 335, 1.0 + .04 * in_out(seg(t, T7b - .1, T7b + .3))), o8), (T8, s9, lambda t: (180, 330, 1.0 + .03 * in_out(seg(t, T8, T))), o9)]
HIT = lambda t0, f, per, ph, a, b: [t0 + (per * (k + .28 - ph)) / f for k in range(20) if a <= t0 + (per * (k + .28 - ph)) / f < b]
ep.shakes = [(HIT(0, 12.3, 5.25, .12, 0, 1)[0], 2), (T7 + (24 + 1.5) / 12.1, 3), (T - .12, 2)]
SFX = [(0, "whoosh_rise"), (.15, "pop_low")] + [(x, "tick" if k else "clank") for k, x in enumerate(HIT(0, 12.3, 5.25, .12, 0, T1))] + [(1.3, "blip_soft"), (2.2, "blip_soft"), (T1, "whoosh_rise"), (T1 + .1, "pop_low"), (T1 + .6, "pop_8bit"), (T1 + 1.3, "whoosh_soft"), (T1 + 2.3, "whoosh_soft"), (T1 + 2.9, "blip_soft"),
    (T2, "whoosh_soft"), (T2 + .1, "pop_low")] + [(x, "clank" if k == 0 else "pop_8bit") for k, x in enumerate(HIT(T2, 12.3, 5.2, 0, T2, T3))] + [(x + .30, "coin_get" if k % 3 == 0 else "blip_soft") for k, x in enumerate(HIT(T2, 12.3, 5.2, 0, T2, T3 - .4))] + [(T2b, "pop_low"),
    (T3, "whoosh_soft"), (T3 + .1, "pop_low")] + [(T3 + .5 + .33 * k, "tick" if k % 2 else "blip_soft") for k in range(6)] + [(T3b, "pop_low"), (T3b + .5, "tick"), (T3 + 38 / 12.3, "zap"), (T3 + 43 / 12.3, "jingle_up"),
    (T4, "whoosh_soft"), (T4 + .08, "hit_crunch")] + [(T4 + .35 + .28 * k, ("hit_crunch", "tick", "buzz_down", "clank")[k % 4]) for k in range(11)] + [(T5, "whoosh_soft"), (T5 + .1, "pop_low")] + [(x, "tick") for x in HIT(T5, 12.3, 5, 0, T5, T5 + 2.1)] + [(T5 + 1.2, "coin_get"), (T5b, "pop_low")] + [(T5b + .25 + .22 * k, "blip_soft" if k % 2 else "pop_8bit") for k in range(5)] + [(T5 + 31 / 12.3, "whoosh_soft"), (T5b + 1.5, "buzz_down"),
    (T6, "whoosh_soft"), (T6 + .1, "pop_low")] + [(T6 + 4 * k / 12.3 + .1, "tick") for k in range(1, 7)] + [(T6 + 27 / 12.3, "whoosh_soft"), (T6 + 1.72, "pop_8bit"), (T6 + 2.9, "blip_soft"), (T7, "whoosh_rise"), (T7 + .1, "pop_low")] + [(T7 + 2.4 * k / 12.1, "tick") for k in range(1, 6)] + [(T7 + 15 / 12.1, "zap"), (T7b, "pop_low")] + [(x, "clank" if k == 0 else "pop_8bit") for k, x in enumerate(HIT(T7 + 24 / 12.1, 12.1, 5.2, 0, T7, T8))] + [(T7b + .35, "jingle_up"),
    (T8, "whoosh_soft"), (T8 + .1, "pop_low"), (T8 + .3, "pop_8bit"), (T8 + .8, "blip_soft"), (T8 + 1.3, "pop_low"), (T8 + 1.8, "tick"), (T8 + 2.2, "blip_soft"), (TQ, "pop_low"), (TQ + .15, "pop_8bit")] + [(TQ + .5 + .36 * k, "blip_soft") for k in range(8)] + [(T - .55, "whoosh_rise"), (T - .15, "clank")]; SFX.sort()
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
