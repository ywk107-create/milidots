"""MD163 장군이 된 펭귄 (비교·랭킹, 픽셀 v3 밝은 톤, 35.9초 논쟁형). 3D는 mil/assets_px_nils.py → px3/MD163
흐름: 경례하는 줄 사이로 걸어오는 펭귄(경례 1 한다 2 안 한다) → 1972년 입양 → 승진 계단 1982~2023 → 소장 → 사열 → 반전: 지금은 3대째 → 명예 계급 마스코트 → 그래도 경례하는 군인들 → 판정.
지킬 것: 실제 휘장·국기·부대기를 그리지 않는다(금색 표와 별은 지어낸 모양). 계급·병사를 놀리지 않는다. 정답을 정하지 않는다.
사용: python -X utf8 mil/px_md163.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD163)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_tone; px_tone.day()                          # 밝은 톤. 노을·밤·그날의 기록이면 이 줄을 지운다
from px_kit3 import *
import px_ppl as PP; PP.setup()
import px_vote as V
px.SAFE = True
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 35.9; BGM = "hangar"
ep = Ep(ID, T, D, colors=56); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
z = lambda t, a, b, z0, z1: z0 + (z1 - z0) * (.55 * out_cubic(seg(t, a, a + .9)) + .45 * seg(t, a, b))   # 처음 빠르고 끝까지 조금씩 움직이는 줌
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps)))                                   # 한 번만 재생하는 장 번호(되풀이는 int(t*12) % n)
@lru_cache(None)
def backdrop(hz, seed=5): im = L.sky(hz, seed).copy(); return L.ridge(im, hz, 40, 15, (K[1], K[2], K[3]))
def lay(n, i=None):
    """하늘·산 + 3D 한 장. n=샷 이름, i=장 번호(정지 장면은 None)"""
    q = n if i is None else K0(n, i); hz = max(60, min(560, int(A(q)["hz"][1]))) if "hz" in A(q) else None; im = backdrop(hz or 330).copy(); s = PP.seq(D, n, i if i is None else have(n, i), hz); im.paste(s, (0, 0), s); return im
air = lambda im, t: L.dust(im, t, 26, 5, 250, 600, -24, (K[5], CREAM[1], E[2]))
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
def P_(t, n, i, a): return ep.at(t, *A(K0(n, i))[a])
T1, T2, T3, T4, T5, T6, T7, T8, TQ = 3.4, 6.7, 12.7, 15.9, 19.9, 24.3, 27.6, 30.9, 32.7     # 첫 만남·계단·소장·사열·3대·책상·경례·판정·질문
i_ = lambda t, t0, n, f=12: fr(t, t0, n, f)
def s1(t): return air(lay("a", i_(t, 0, 42, 12.2)), t)
def s2(t): return air(lay("b", i_(t, T1, 40)), t)
def s3(t): return air(lay("c", i_(t, T2, 72)), t)
i_l = lambda t: int((t - T3) * 10) % 32
def s4(t):
    im = lay("d", i_l(t)).convert("RGB"); return air(L.streaks(im, 180, 300, -90, 360, 14, 150, 190, int(t * 6) % 5), t)
def s5(t):
    i = i_(t, T4, 48); im = lay("e", i); x, y = A(K0("e", i))["g2"]
    if 27 <= i < 41: u = ((t - T4) * .9) % 1; sweat(im, x + 47, y - 6 + 34 * u * u, 1.1)
    return air(im, t)
def sweat(im, x, y, s):
    d = ImageDraw.Draw(im); r = 6 * s; d.polygon([(x, y - 16 * s), (x + r + 2, y), (x - r - 2, y)], fill=INK); d.ellipse([x - r - 2, y - r - 1, x + r + 2, y + r + 2], fill=INK); c = (92, 164, 216); d.polygon([(x, y - 13 * s), (x + r, y), (x - r, y)], fill=c); d.ellipse([x - r, y - r + 1, x + r, y + r], fill=c); d.ellipse([x - r + 2, y - 1, x - 1, y + r - 2], fill=(222, 238, 232))
def s6(t): return air(lay("f", i_(t, T5, 52)), t)
def s7(t): return air(lay("g", i_(t, T6, 40)), t)
def s8(t): return air(lay("h", i_(t, T7, 40)), t)
i9 = lambda t: int((t - T8) * 11) % 36
def s9(t): return air(lay("i", i9(t)), t)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=446): V.badge(h, 76, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="한다"); V.badge(h, 228, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="안 한다")
def o1(h, t): V.ask(h, t, -1, "펭귄이 나보다", "계급이 높다?"); V.timer(h, t, 1.0, 3.3); two(h, t, V.turn(t, 1.0, 2, .34))
def o2(h, t): card(h, t, 2, T1 + .1, "영국의 한 동물원", "군대가 펭귄 입양", GOLD[0]); i = i_(t, T1, 40); t > T1 + .9 and tag(h, P_(t, "b", i, "o"), (22, 420), "노르웨이 근위병"); t > T1 + 1.6 and tag(h, P_(t, "b", i, "p"), (198, 440), "임금펭귄")
RK = ((0, "1982", "상병"), (1, "2005", "명예 대령"), (2, "2008", "기사 작위"), (3, "2016", "준장"), (4, "2023", "소장"))
RT = lambda k: T2 + (.35 if k == 0 else (4 + 13.5 * (k - .06)) / 12)
def o3(h, t):
    i = i_(t, T2, 72); k = max([j for j, *_ in RK if t >= RT(j)] or [0]); a = RT(k); _, yr, nm = RK[k]; p = pop(t, a); px._NUM["34,326"] = 3; px.sign(h, [34, 104, 326, 190], None); px.big(h, (114, 148), yr, INK, 2, shadow=None); d = ImageDraw.Draw(h); px.text(d, (236, 126 + p), nm, L.RED, FB22, "mt"); V.sub(h, 236, 153 + p, nm)
    for j in range(5): d.rectangle([44 + 56 * j, 180, 94 + 56 * j, 184], fill=(L.RED if j == k else GOLD[0]) if j <= k else CREAM[0])
    for j, y_, n_ in RK:
        x, y = ep.at(t, *A(K0("c", i))[f"s{j}"])
        if j <= k and 214 < y < 462 and 30 < x < 290: w = 46; d = ImageDraw.Draw(h); x0 = int(max(20, min(246, x - w / 2))); d.rectangle([x0 + 2, int(y) - 8, x0 + w + 2, int(y) + 10], fill=INK); px.panel(d, [x0, int(y) - 10, x0 + w, int(y) + 8], GOLD if j == k else CREAM, bevel=1); px.text(d, (x0 + w // 2 + 1, int(y) - 5), y_, INK, FB11, "mt")
def o4(h, t): card(h, t, 4, T3 + .1, "지금 계급은 소장", "육군에서 세 번째", L.RED); T3 + 1.3 < t < T3 + 3.0 and px.tag(h, (22, 446), "이런 황당한 실화는 프로필에")
def o5(h, t):
    i = i_(t, T4, 48); card(h, t, 5, T4 + .1, "군인들 앞을 지나며", "직접 사열한다", GOLD[0])
    if 27 <= i < 41: x, y = P_(t, "e", i, "g2"); title(h, int(x), int(y) + 42, "꿀꺽", GOLD[2], 1); px.en_out(h, int(x), int(y) + 67, "꿀꺽")
def o6(h, t):
    i = i_(t, T5, 52); q = T5 + 2.2; card(h, t, 6, T5 + .1, "1982년 그 펭귄이", "아직도 살아 있다?", L.RED) if t < q else card(h, t, 7, q, "지금은 3대째", "계급도 물려받는다", GOLD[0])
    for k, a in enumerate((.5, 1.1)): t > T5 + a and px.tag(h, (lambda p: (int(p[0]) - 24, int(p[1]) - 8))(P_(t, "f", i, f"f{k}")), ("1대", "2대")[k])
    if i >= 35: x, y = P_(t, "f", i, "p"); tag(h, (x + 22, y), (24, 440), "3대")
def o7(h, t):
    i = i_(t, T6, 40); card(h, t, 8, T6 + .1, "그럼 부대도 지휘?", "맡은 일은 마스코트", L.RED)
    if t > T6 + 1.2: tag(h, P_(t, "g", i, "name"), (24, 440), "명예로 받은 계급")
def o8(h, t): card(h, t, 9, T7 + .1, "그래도 만나면", "경례하는 군인들", GOLD[0]); t > T7 + 1.3 and px.tag(h, (22, 446), "장난 반으로 할 때가 많다")
def bub(h, t, t0, x, y, s, tip):
    if t < t0: return
    e = px.en(s); w = int(max(FB22.getlength(s), px.cap_w(e))) + 16; k = int(6 * (1 - out_back(seg(t, t0, t0 + .25)))); x0 = int(max(20, min(338 - w, x - w / 2))); y += k; d = ImageDraw.Draw(h); d.rectangle([x0 + 2, y + 2, x0 + w + 2, y + 48], fill=INK); d.polygon([(tip - 8, y + 44), (tip + 8, y + 44), (tip, y + 58)], fill=INK); px.panel(d, [x0, y, x0 + w, y + 46], CREAM, bevel=1); d.polygon([(tip - 5, y + 44), (tip + 5, y + 44), (tip, y + 54)], fill=CREAM[1]); px.text(d, (x0 + w // 2 + 1, y + 5), s, INK, FB22, "mt"); V.sub(h, x0 + w // 2, y + 28, s)
def o9(h, t):
    i = i9(t); a, b = P_(t, "i", i, "a"), P_(t, "i", i, "b")
    if t < TQ: bub(h, t, T8 + .15, 92, 124, "소장님이잖아!", int(a[0])); bub(h, t, T8 + .8, 262, 124, "펭귄이잖아!", int(b[0])); return
    V.ask(h, t, TQ, "이 펭귄에게 경례", "여러분이라면?"); two(h, t, V.turn(t, TQ + .8, 2, .36), TQ + .15)
ep.scenes = [(0, s1, lambda t: (180, 335, 1.0 + .06 * in_out(seg(t, 0, T1))), o1), (T1, s2, lambda t: (190, 345, z(t, T1, T2, 1.10, 1.01)), o2), (T2, s3, lambda t: (182, 335, 1.0 + .05 * seg(t, T2, T3)), o3), (T3, s4, lambda t: (180, 325, z(t, T3, T4, 1.14, 1.02)), o4),
    (T4, s5, lambda t: (186, 335, 1.0 + .12 * in_out(seg(t, T4 + 1.8, T4 + 2.6)) - .06 * in_out(seg(t, T4 + 3.3, T5))), o5), (T5, s6, lambda t: (180, 335, z(t, T5, T6, 1.0, 1.08)), o6), (T6, s7, lambda t: (176, 340, z(t, T6, T7, 1.10, 1.01)), o7), (T7, s8, lambda t: (180, 335, z(t, T7, T8, 1.0, 1.07)), o8), (T8, s9, lambda t: (180, 335, 1.0 + .05 * in_out(seg(t, T8, T))), o9)]
ep.shakes = [(RT(k) + .05, 2) for k in range(1, 5)] + [(T3 + .1, 2), (T5 + 2.55, 2), (T8 + .8, 2)]
SFX = [(0, "whoosh_soft"), (.25, "pop_low"), (.5, "clank"), (.8, "clank")] + V.think(1.0, 3.3) + [(T1, "whoosh_soft"), (T1 + .5, "tick"), (T1 + .95, "blip"), (T1 + 1.4, "pop_8bit"), (T1 + 1.9, "blip_soft"), (T1 + 2.6, "pop_8bit"), (T2, "whoosh_soft"), (T2 + .35, "pop_low")] + sum([[(RT(k) - .3, "pop_8bit"), (RT(k) + .05, "clank"), (RT(k) + .2, "coin_get")] for k in range(1, 5)], []) + [(T2 + 5.35, "jingle_up"),
    (T3, "whoosh_soft"), (T3 + .1, "fanfare_short"), (T3 + 1.3, "blip_soft"), (T3 + 2.2, "tick"), (T4, "whoosh_soft"), (T4 + .4, "tick"), (T4 + .8, "tick"), (T4 + 1.2, "tick"), (T4 + 1.6, "tick"), (T4 + 2.25, "zap"), (T4 + 2.8, "blip_soft"), (T4 + 3.3, "pop_8bit"), (T5, "whoosh_soft"), (T5 + .15, "buzz_down"), (T5 + .6, "blip"), (T5 + 1.05, "whoosh_rise"), (T5 + 1.5, "coin_get"), (T5 + 2.05, "whoosh_rise"), (T5 + 2.55, "coin_get"), (T5 + 3.2, "jingle_up"),
    (T6, "whoosh_soft"), (T6 + .15, "pop_low"), (T6 + .8, "pop_8bit"), (T6 + 1.45, "blip"), (T6 + 2.2, "pop_low"), (T6 + 2.8, "blip_soft"), (T7, "whoosh_soft"), (T7 + .85, "clank"), (T7 + 1.5, "clank"), (T7 + 1.75, "pop_8bit"), (T7 + 2.4, "blip"), (T8, "whoosh_soft"), (T8 + .15, "pop_8bit"), (T8 + .8, "pop_8bit"), (T8 + 1.3, "tick"), (TQ, "pop_low"), (TQ + .15, "pop_8bit"), (TQ + .29, "pop_8bit")] + [(TQ + .8 + .36 * k, "blip_soft") for k in range(6)] + [(T - .35, "whoosh_rise")]; SFX.sort()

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
