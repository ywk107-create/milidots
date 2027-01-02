"""MD165 얼음으로 항공모함을 만든다고? (비교·랭킹, 픽셀 v3 밝은 톤, 35.6초 논쟁형). 3D는 mil/assets_px_bergship.py → px3/MD165
흐름: 얼음 항공모함에서 이륙(1 천재 2 돈 낭비) → 비행기가 못 닿는 바다 → 에너지 100대 1 → 얼음은 망치 한 방 → 나무 펄프 → 안 깨진다 → 캐나다 호수 모형 → 여름에도 1마력 → 반전: 철이 더 필요 → 비행기가 멀리 날게 됨 → 저울 위 근거 → 판정.
지킬 것: 총 쏜 일화·비용·녹은 기간은 출처가 갈려 쓰지 않는다. 호수 모형은 보통 얼음이라 파이크리트라고 적지 않는다. 승자를 정하지 않는다.
사용: python -X utf8 mil/px_md165.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD165)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_tone; px_tone.day()                          # 밝은 톤. 노을·밤·그날의 기록이면 이 줄을 지운다
from px_kit3 import *
import px_ppl as PP; PP.setup()
import px_vote as V
px.SAFE = True
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 35.6; BGM = "ocean"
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
air = lambda im, t: L.dust(im, t, 22, 5, 250, 600, -24, (K[5], CREAM[1], E[2]))
def sea(n, i, t, dx, keys, r=6, swell=1.0, sun=-900):
    """하늘 + 물결 + 배 + 뱃전 거품"""
    q = K0(n, i); a = A(q); hz = max(60, int(a["hz"][1])); im = L.ocean(L.sky(hz, 5).copy(), hz, t, dx, swell=swell, sun=sun); s = PP.seq(D, n, have(n, i), hz)
    for k in keys[::-1] + ("",):                                                                         # 먼 배 거품 → 배 그림 → 맨 앞 배 거품
        if k == keys[0]: im.paste(s, (0, 0), s)
        if not k: break
        P = [(m, a[m]) for m in [f"f{j}" for j in range(7)] + [f"r{j:02d}" for j in range(14)]] if k == "w" else sorted((m, v) for m, v in a.items() if m.startswith(k) and m[len(k):].isdigit()); pts = [(v[0], v[1] + 2 + 1.5 * math.sin(t * 4 + j), r * (1.0 if not k.startswith("c") else (1.0, .8, .6)[int(k[1])])) for j, (m, v) in enumerate(P)]
        d = []; [d.extend([(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, q_) for u in (0, .25, .5, .75)]) for (x0, y0, q_), (x1, y1, _) in zip(pts, pts[1:]) if abs(x1 - x0) < 90]; im = L.foam(im, [p for p in d if -20 < p[0] < 380], t, dens=.75)
    return im, a
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
def P_(t, n, i, a): return ep.at(t, *A(K0(n, i))[a])
ICE = (46, 92, 150)
T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, TQ = 3.4, 6.6, 9.4, 11.5, 13.8, 16.2, 18.8, 22.1, 25.9, 28.9, 32.4    # 못 닿는 바다·에너지·망치·펄프·망치2·호수·여름·철·멀리·저울·질문
i_ = lambda t, t0, n, f=12: fr(t, t0, n, f)
def s1(t): im, a = sea("a", i_(t, 0, 42, 12.2), t, t * 3, ("w",), 8, 1.15); return im
def s2(t): im, a = sea("b", i_(t, T1, 40, 12.4), t, t * 1.5, ("c0", "c1", "c2"), 6); return peri(im, a, t)
def peri(im, a, t):
    if "prt" in a and a["prt"][1] < a["pr"][1] - 4: x, y = a["pr"]; im = L.foam(im, [(x + k * 5, y + 1, 7 - abs(k)) for k in range(-4, 5)], t)
    return im
def s3(t): return air(lay("c", i_(t, T2, 34)), t)
def s4(t): return air(lay("d", i_(t, T3, 28, 13.3)), t)
def s5(t): return air(lay("e", i_(t, T4, 30, 13)), t)
def s6(t): return air(lay("f", i_(t, T5, 32, 13.3)), t)
def snow(im, t, n=46, v=46, seed=3):
    d = ImageDraw.Draw(im); R_ = np.random.RandomState(seed).rand(n, 4)
    for a, b, c, e in R_: q = 1 + int(c * 3); y = int((b * 700 + t * v * (.6 + .4 * q)) % 700 - 30); x = int((a * 400 + 10 * math.sin(t * 1.6 + e * 6.3) - t * 6 * q) % 380 - 10); d.rectangle([x, y, x + q, y + q], fill=(244, 248, 250))
    return im
def s7(t): return snow(lay("g", i_(t, T6, 32, 12.3)), t)
def s8(t): return air(lay("h", i_(t, T7, 42, 12.7)), t)
def s9(t): return air(lay("i", i_(t, T8, 46)), t)
def s10(t): im, a = sea("j", i_(t, T9, 38, 12.7), t, t * 1.5, ("c0", "c1", "c2"), 6); return peri(im, a, t)
ik = lambda t: int((t - T10) * 12) % 48
def s11(t): return air(lay("k", ik(t)), t)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=446): V.badge(h, 76, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="천재"); V.badge(h, 228, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="돈 낭비")
def o1(h, t): V.ask(h, t, -1, "얼음으로 만든", "항공모함?"); V.timer(h, t, 1.0, 3.3); two(h, t, V.turn(t, 1.0, 2, .34))
def o2(h, t):
    i = i_(t, T1, 40, 12.4); card(h, t, 2, T1 + .05, "1942년, 비행기가", "못 닿는 바다", ICE)
    if t > T1 + 1.5: tag(h, P_(t, "b", i, "prt"), (22, 446), "잠수함의 눈")
def o3(h, t):
    i = i_(t, T2, 34); card(h, t, 3, T2 + .05, "만들 때 에너지는", "철 100, 얼음 1", L.RED)
    t > T2 + .5 and tag(h, P_(t, "c", i, "st"), (22, 446), "철"); t > T2 + .9 and tag(h, P_(t, "c", i, "ice"), (236, 446), "얼음")
    if t > T2 + 1.5: px.tag(h, (92, 446), "제안한 사람의 계산")
def o4(h, t):
    i = i_(t, T3, 28, 13.3); card(h, t, 4, T3 + .05, "그런데 얼음은", "망치 한 방?", L.RED)
    if 13 <= i < 24: title(h, 214, 250, "와장창", GOLD[2], 1); px.en_out(h, 214, 275, "와장창")
def o5(h, t):
    i = i_(t, T4, 30, 13); card(h, t, 5, T4 + .05, "물에 나무 펄프를", "섞어서 얼렸다", GOLD[0])
    if t > T4 + .7: tag(h, P_(t, "e", i, "tub"), (22, 446), "펄프 약 14%")
def o6(h, t):
    i = i_(t, T5, 32, 13.3); card(h, t, 6, T5 + .05, "같은 망치인데", "안 깨진다!", GOLD[0])
    if 13 <= i < 22: title(h, 214, 226, "텅!", GOLD[2], 1); px.en_out(h, 214, 251, "텅!")
    if i >= 15: tag(h, P_(t, "f", i, "blk"), (22, 446), "눌러도 약 2배 버틴다")
def o7(h, t): card(h, t, 7, T6 + .05, "캐나다 호수 위에", "1,000톤 시험 모형", ICE); t > T6 + .9 and tag(h, P_(t, "g", i_(t, T6, 32, 12.3), "side"), (22, 446), "얼음덩이로 쌓은 벽")
def o8(h, t):
    i = i_(t, T7, 42, 12.7); card(h, t, 8, T7 + .05, "여름에도 얼려 둔 힘", "겨우 1마력?", L.RED)
    if t > T7 + .6: tag(h, P_(t, "h", i, "pipe"), (150, 446), "찬 공기 관")
    if t > T7 + 1.1: tag(h, P_(t, "h", i, "mot"), (22, 446), "1마력 냉동기")
def o9(h, t):
    i = i_(t, T8, 46); q = T8 + 1.9
    if t < q: card(h, t, 9, T8 + .05, "그런데 진짜 배는", "벽마다 냉각 배관", ICE)
    else: card(h, t, 10, q, "철 아끼려던 배가", "철을 더 먹는다?", L.RED)
    if T8 + .7 < t < q: tag(h, P_(t, "i", i, "pipe"), (22, 446), "냉각 배관")
    if t > q + .4: px.tag(h, (22, 446), "보통 항공모함보다 많이")
def o10(h, t): card(h, t, 11, T9 + .05, "그사이 비행기는", "더 멀리 난다", GOLD[0]); px.tag(h, (22, 446), "1944년 초 계획 중단") if T9 + .5 < t < T9 + 1.5 else t >= T9 + 1.5 and px.tag(h, (22, 446), "이런 황당한 계획은 프로필에")
def o11(h, t):
    i = ik(t); q = T10 + 1.75
    if t < q: card(h, t, 12, T10 + .05, "천재라는 근거", "여름을 버틴 얼음", GOLD[0]); t > T10 + .5 and tag(h, P_(t, "k", i, "pl"), (22, 440), "망치에도 안 깨졌다"); return
    if t < TQ: card(h, t, 13, q, "돈 낭비라는 근거", "완성한 배 0척", L.RED); t > q + .45 and tag(h, P_(t, "k", i, "pr"), (176, 440), "철이 더 든다"); return
    V.ask(h, t, TQ, "이 얼음 배 계획", "여러분 판정은?"); two(h, t, V.turn(t, TQ + .8, 2, .36), TQ + .15)
ep.scenes = [(0, s1, lambda t: (180, 330, 1.0 + .06 * in_out(seg(t, 0, T1))), o1), (T1, s2, lambda t: (190, 335, z(t, T1, T2, 1.10, 1.01)), o2), (T2, s3, lambda t: (182, 340, z(t, T2, T3, 1.08, 1.01)), o3), (T3, s4, lambda t: (190, 335, 1.0 + .10 * in_out(seg(t, T3 + .6, T3 + 1.05))), o4), (T4, s5, lambda t: (180, 345, z(t, T4, T5, 1.0, 1.08)), o5), (T5, s6, lambda t: (190, 335, 1.0 + .10 * in_out(seg(t, T5 + .6, T5 + 1.05))), o6),
    (T6, s7, lambda t: (180, 335, z(t, T6, T7, 1.10, 1.01)), o7), (T7, s8, lambda t: (184, 340, z(t, T7, T8, 1.0, 1.06)), o8), (T8, s9, lambda t: (180, 335, 1.0 + .06 * in_out(seg(t, T8 + 1.7, T9))), o9), (T9, s10, lambda t: (180, 335, z(t, T9, T10, 1.08, 1.01)), o10), (T10, s11, lambda t: (180, 335, 1.0 + .05 * in_out(seg(t, T10, T))), o11)]
H1, H2 = T3 + 13 / 13.3, T5 + 13 / 13.3
ep.shakes = [(H1, 3), (H2, 3), (T8 + 1.9, 2), (T10 + 1.75, 2)]
SFX = [(0, "whoosh_rise"), (.25, "pop_low"), (.9, "whoosh_soft")] + V.think(1.0, 3.3) + [(T1, "whoosh_soft"), (T1 + .1, "pop_low"), (T1 + .7, "blip_soft"), (T1 + 1.2, "whoosh_soft"), (T1 + 1.5, "pop_8bit"), (T1 + 2.0, "zap"), (T1 + 2.6, "blip_soft"), (T2, "whoosh_soft"), (T2 + .1, "pop_low")] + [(T2 + .45 + .11 * k, "tick") for k in range(14)] + [(T2 + 2.05, "blip_soft"), (T2 + 2.45, "coin_get"),
    (T3, "whoosh_soft"), (T3 + .1, "pop_low"), (T3 + .6, "whoosh_rise"), (H1, "clank"), (H1 + .04, "zap"), (H1 + .35, "tick"), (H1 + .5, "tick"), (H1 + .75, "buzz_down"), (T4, "whoosh_soft"), (T4 + .1, "pop_low"), (T4 + .4, "blip_soft"), (T4 + .7, "pop_8bit"), (T4 + 1.0, "tick"), (T4 + 1.3, "zap"), (T4 + 1.65, "whoosh_rise"), (T4 + 2.05, "coin_get"),
    (T5, "whoosh_soft"), (T5 + .1, "pop_low"), (T5 + .6, "whoosh_rise"), (H2, "clank"), (H2 + .18, "pop_8bit"), (H2 + .5, "jingle_up"), (H2 + 1.0, "blip_soft"), (T6, "whoosh_soft"), (T6 + .1, "pop_low"), (T6 + .5, "tick"), (T6 + .9, "pop_8bit"), (T6 + 1.4, "tick"), (T6 + 1.9, "clank"), (T6 + 2.3, "tick"),
    (T7, "whoosh_soft"), (T7 + .1, "pop_low"), (T7 + .6, "pop_8bit"), (T7 + 1.1, "pop_8bit"), (T7 + 1.6, "blip_soft"), (T7 + 2.1, "blip"), (T7 + 2.6, "tick"), (T7 + 3.0, "blip_soft"), (T8, "whoosh_soft"), (T8 + .1, "pop_low")] + [(T8 + .4 + .2 * k, "clank" if k % 3 == 0 else "tick") for k in range(7)] + [(T8 + 1.9, "buzz_down"), (T8 + 2.3, "pop_8bit"), (T8 + 2.7, "clank"), (T8 + 3.1, "clank"), (T8 + 3.5, "clank"),
    (T9, "whoosh_soft"), (T9 + .1, "pop_low"), (T9 + .5, "pop_8bit"), (T9 + 1.0, "whoosh_rise"), (T9 + 1.5, "pop_8bit"), (T9 + 2.0, "blip_soft"), (T9 + 2.5, "tick"), (T10, "whoosh_soft"), (T10 + .1, "pop_low"), (T10 + .5, "coin_get"), (T10 + 1.1, "blip_soft"), (T10 + 1.75, "pop_low"), (T10 + 2.2, "buzz_down"), (T10 + 2.8, "blip_soft"), (TQ, "pop_low"), (TQ + .15, "pop_8bit"), (TQ + .29, "pop_8bit")] + [(TQ + .8 + .36 * k, "blip_soft") for k in range(6)] + [(T - .35, "whoosh_rise")]; SFX.sort()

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
