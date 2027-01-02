"""MD164 여름 군번 vs 겨울 군번 (군대 공감 원리, 픽셀 v3 밝은 톤, 35.4초 논쟁형). 3D는 mil/assets_px_enlist.py → px3/MD164
흐름: 반은 한여름·반은 한겨울인 연병장의 줄다리기(1 여름 2 겨울) → 여름 차렷 → 겨울 단추 → 여름밤 모기 → 겨울 눈 쓸기 → 온도계 41도 → 18칸 달력: 둘 다 여름 2번·겨울 2번 → 나가는 계절은 반대 → 줄이 끊어지고 판정.
지킬 것: 양쪽을 똑같이 세게, 승자를 정하지 않는다. 온열질환·동상을 웃음거리로 쓰지 않는다. 계급·부대·개인을 놀리지 않는다.
사용: python -X utf8 mil/px_md164.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD164)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_tone; px_tone.day()                          # 밝은 톤. 노을·밤·그날의 기록이면 이 줄을 지운다
from px_kit3 import *
import px_ppl as PP; PP.setup()
import px_vote as V
px.SAFE = True
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 35.4; BGM = "horizon"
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
def field(im, hz, cs, seed=4):
    """지평선부터 3D 땅 끝까지의 먼 들판: 이랑 줄과 풀 점"""
    d = ImageDraw.Draw(im); rn = np.random.RandomState(seed); y = hz; k = 0
    while y < H: h = 3 + k * 2; d.rectangle([0, y, W, y + h], fill=cs[k % 2]); [d.line([(x, y + h), (x + int(6 + 22 * q), y + h)], fill=cs[2 + (q > .5)]) for x, q in zip(rn.randint(-10, W, 16), rn.rand(16))]; y += h; k += 1
    return im
GR = ((146, 160, 78), (134, 150, 72), (104, 126, 62), (176, 182, 98)); WH = ((196, 212, 226), (186, 204, 222), (160, 182, 208), (226, 236, 242))
_bd = backdrop
@lru_cache(None)
def backdrop(hz): return field(_bd(hz).convert("RGB"), hz, GR)
@lru_cache(None)
def halves(hz):
    """왼쪽은 한여름 하늘, 오른쪽은 흐린 겨울 하늘"""
    im = backdrop(hz); c = np.asarray(cold(hz)); return Image.fromarray(np.where(np.arange(W)[None, :, None] > 180, c, np.asarray(im)).astype("uint8"))
@lru_cache(None)
def cold(hz): a = np.asarray(backdrop(hz).convert("RGB")).astype(float); g = a.mean(-1, keepdims=True); return field(Image.fromarray((a * .45 + (g * .55 + np.array((150, 164, 182)) * .45) * .55 + 8).clip(0, 255).astype("uint8")).quantize(40, dither=0).convert("RGB"), hz, WH)
def lay(n, i, bg=None):
    """하늘(둘로 나눔·겨울·여름) + 3D 한 장"""
    q = K0(n, i); hz = max(60, min(560, int(A(q)["hz"][1]))) if "hz" in A(q) else None; im = (bg or backdrop)(hz or 330).copy(); s = PP.seq(D, n, have(n, i), hz); im.paste(s, (0, 0), s); return im
def snow(im, t, x0=0, n=46, v=52, seed=3):
    """함박눈: 크기 3가지, 앞의 것일수록 빠르고 크다. x0보다 오른쪽에만"""
    d = ImageDraw.Draw(im); rn = np.random.RandomState(seed); R_ = rn.rand(n, 4)
    for a, b, c, e in R_:
        z_ = 1 + int(c * 3); y = (b * 700 + t * v * (.6 + .4 * z_)) % 700 - 30; x = x0 + (a * (W - x0 + 40) + 10 * math.sin(t * 1.6 + e * 6.3) - t * 6 * z_) % (W - x0 + 8) - 4
        if x < x0 + 2: continue
        x, y = int(x), int(y); d.rectangle([x, y, x + z_, y + z_], fill=(244, 248, 250)); z_ > 2 and d.point([(x, y), (x + z_, y + z_)], fill=(196, 212, 226))
    return im
def heat(im, t, x1=W, y0=430, y1=620):
    """아지랑이: 땅 가까운 줄을 좌우로 1~2칸 흔든다"""
    a = np.asarray(im.convert("RGB")).copy()
    for y in range(y0, y1):
        k = int(round(1.5 * math.sin(y * .22 + t * 7)))
        if k: a[y, 3:x1 - 3] = np.roll(a[y, :x1], k, 0)[3:x1 - 3]
    return Image.fromarray(a)
air = lambda im, t: L.dust(im, t, 22, 5, 250, 600, -24, (K[5], CREAM[1], E[2]))
def card(h, t, no, t0, small, large, c=INK):
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
def P_(t, n, i, a): return ep.at(t, *A(K0(n, i))[a])
SUM, WIN = L.RED, (46, 92, 150)                                                                          # 여름 글자색, 겨울 글자색
T1, T2, T3, T4, T5, T6, T7, T8, TQ = 3.4, 6.1, 8.8, 11.8, 14.8, 18.0, 26.2, 29.3, 32.2                    # 여름낮·겨울아침·여름밤·겨울새벽·온도계·달력·정문·끊어짐·질문
i_ = lambda t, t0, n, f=12: fr(t, t0, n, f)
ia = lambda t: int(t * 12) % 36
def s1(t): return snow(lay("a", ia(t), halves), t, 184, 30)
def s2(t): return air(heat(lay("b", int((t - T1) * 12) % 32), t, W, 500, 620), t)
def s3(t): return snow(lay("c", int((t - T2) * 12) % 32, cold), t, 0, 40)
def s4(t):
    i = i_(t, T3, 36); im = lay("d", i).convert("RGB"); a = A(K0("d", i)); d = ImageDraw.Draw(im)
    for j in (0, 1):                                                                                     # 감은 눈: 눈꺼풀 선 하나씩
        if f"e{j}0" in a: P = [tuple(int(v) for v in a[f"e{j}{k}"]) for k in (0, 1, 2)]; d.line(P, fill=INK, width=3, joint="curve")
    return im
def s5(t): return snow(lay("e", i_(t, T4, 38, 12.6), cold), t, 0, 70, 70)
def s6(t): return snow(lay("f", i_(t, T5, 42, 13.2), halves), t, 184, 30)
ig = lambda t: i_(t, T6, 96)
def s7(t): return air(lay("g", ig(t)), t)
def s8(t):
    im = lay("h", i_(t, T7, 40, 13), lambda hz: halves(hz).transpose(Image.FLIP_LEFT_RIGHT)).convert("RGB"); l = snow(im.transpose(Image.FLIP_LEFT_RIGHT), t, 184, 26).transpose(Image.FLIP_LEFT_RIGHT); im.paste(l.crop((0, 0, 180, H)), (0, 0)); return im
def s9(t): return snow(lay("i", i_(t, T8, 84, 13.8), halves), t, 184, 30)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=446): V.badge(h, 76, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="여름"); V.badge(h, 228, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="겨울")
def o1(h, t): V.ask(h, t, -1, "더 힘든 쪽은?", "여름 vs 겨울"); V.timer(h, t, 1.0, 3.3); two(h, t, V.turn(t, 1.0, 2, .34))
def o2(h, t): card(h, t, 2, T1 + .05, "여름: 가만히 서도", "땀이 줄줄", SUM); t > T1 + 1.1 and tag(h, P_(t, "b", int((t - T1) * 12) % 32, "pud"), (24, 440), "이게 다 땀")
def o3(h, t): card(h, t, 3, T2 + .05, "겨울: 손이 얼어서", "단추가 안 잠긴다", WIN); t > T2 + 1.1 and tag(h, P_(t, "c", int((t - T2) * 12) % 32, "bt"), (24, 440), "감각이 없다")
def o4(h, t):
    i = i_(t, T3, 36); card(h, t, 4, T3 + .05, "여름밤: 잠들 만하면", "귓가에 그 소리", SUM); x, y = P_(t, "d", i, "mos")
    if 3 <= i < 21 and 30 < x < 300: title(h, int(max(64, min(262, x + 64))), int(max(222, min(330, y - 34))), "에엥", GOLD[2], 1); px.en_out(h, int(max(64, min(262, x + 64))), int(max(222, min(330, y - 34))) + 25, "에엥")
def o5(h, t): card(h, t, 5, T4 + .05, "겨울 새벽: 쓸고", "돌아보면 또 하얗다", WIN); t > T4 + 1.5 and tag(h, P_(t, "e", i_(t, T4, 38, 12.6), "back"), (24, 440), "방금 쓴 길")
def o6(h, t):
    i = i_(t, T5, 42, 13.2); card(h, t, 6, T5 + .05, "같은 철원인데", "약 41도 차이", GOLD[0]); a = A(K0("f", i))
    if t > T5 + .5: tag(h, P_(t, "f", i, "z28"), (22, 212), "8월 평균 최고 28.9도")
    if t > T5 + 1.3: tag(h, P_(t, "f", i, "z11"), (158, 440), "1월 평균 최저 -11.8도")
def season(k, s): m = (6 + k) % 12 + 1 if s == 0 else k % 12 + 1; return 0 if m in (6, 7, 8) else 1 if m in (12, 1, 2) else 2
def count(j, s):
    """j칸까지 걸었을 때 만난 여름·겨울 횟수(일부만 걸쳐도 1번)"""
    r = [0, 0]; p = 2
    for k in range(j):
        q = season(k, s)
        if q < 2 and q != p: r[q] += 1
        p = q
    return r
JG = lambda t: max(0, min(18, (ig(t) - 14) // 4 + 1)) if ig(t) >= 14 else 0
def o7(h, t):
    j = JG(t); k = pop(t, T6 + .05); px._NUM["34,326"] = 7; d = px.sign(h, [34, 104 + k, 326, 190 + k], None)
    if t < T6 + 1.1: card(h, t, 7, T6 + .05, "육군 18개월을", "길로 깔아 보면?", INK); return
    end = j >= 18
    for s, (nm, y) in enumerate((("7월 입대", 109), ("1월 입대", 149))):
        a, b = count(j, s); px.text(d, (64, y + 1), nm, INK, FB11, "lt"); px.text(d, (64, y + 15), px.en(nm), INK, px.F11, "lt")
        for q, (v, c, lab) in enumerate(((a, SUM, "여름"), (b, WIN, "겨울"))):
            x = 138 + 88 * q; px.text(d, (x, y + 1), lab, c, FB11, "lt"); px.text(d, (x, y + 15), px.en(lab), c, FB11, "lt"); hit = any(count(j, s)[q] != count(max(0, j - m), s)[q] for m in (1,)); px.text(d, (x + 54, y + 2 - 3 * hit), str(v), c, FB22, "lt")
    d.rectangle([44, 145, 316, 146], fill=CREAM[0]); d.rectangle([44, 185, 44 + int(272 * j / 18), 187], fill=GOLD[0])
    i = ig(t)
    if not end and j: px.tag(h, (22, 446), f"{j}개월째")
    if end: px.tag(h, (22, 446), "둘 다 똑같이 2번씩!")
def o8(h, t):
    i = i_(t, T7, 40, 13); card(h, t, 8, T7 + .05, "그런데 나가는 날은", "서로 반대 계절", GOLD[0])
    if t < T7 + 1.35: px.tag(h, (22, 446), "7월 입대는 겨울에"); t > T7 + .6 and px.tag(h, (124, 412), "1월 입대는 여름에")
    else: px.tag(h, (22, 446), "군대 공감은 프로필에 더 있다")
def o9(h, t):
    if t < TQ:
        card(h, t, 9, T8 + .05, "그럼 남는 차이는", "처음 만난 계절?", INK); two_ = (("땀과 모기", 22, 412, .45), ("언 손과 눈", 160, 412, .75))
        for s, x, y, a in two_: t > T8 + a and px.tag(h, (x, y), s)
        return
    V.ask(h, t, TQ, "더 힘든 쪽은?", "여러분 판정은?"); two(h, t, V.turn(t, TQ + .8, 2, .36), TQ + .15)
ep.scenes = [(0, s1, lambda t: (180, 335, 1.0 + .06 * in_out(seg(t, 0, T1))), o1), (T1, s2, lambda t: (180, 340, z(t, T1, T2, 1.10, 1.01)), o2), (T2, s3, lambda t: (182, 335, z(t, T2, T3, 1.0, 1.10)), o3), (T3, s4, lambda t: (170, 330, z(t, T3, T4, 1.0, 1.06)), o4), (T4, s5, lambda t: (180, 340, z(t, T4, T5, 1.08, 1.0)), o5),
    (T5, s6, lambda t: (180, 335, z(t, T5, T6, 1.0, 1.07)), o6), (T6, s7, lambda t: (180, 335, 1.0 + .05 * seg(t, T6, T7)), o7), (T7, s8, lambda t: (180, 335, z(t, T7, T8, 1.0, 1.07)), o8), (T8, s9, lambda t: (180, 335, 1.0 + .05 * in_out(seg(t, T8, T))), o9)]
TS = T8 + 20 / 13.8                                                                                      # 줄이 끊어지는 순간
ep.shakes = [(T3 + 22 / 12, 3), (T6 + 82 / 12, 2), (TS, 3), (TS + .35, 2)]
SFX = [(0, "whoosh_soft"), (.25, "pop_low"), (.6, "tick"), (.9, "tick")] + V.think(1.0, 3.3) + [(T1, "whoosh_soft"), (T1 + .1, "pop_low"), (T1 + .6, "blip_soft"), (T1 + 1.1, "pop_8bit"), (T1 + 1.7, "blip_soft"), (T1 + 2.2, "tick"), (T2, "whoosh_soft"), (T2 + .1, "pop_low"), (T2 + .5, "tick"), (T2 + .8, "tick"), (T2 + 1.1, "pop_8bit"), (T2 + 1.5, "tick"), (T2 + 1.8, "tick"), (T2 + 2.2, "buzz_down"),
    (T3, "whoosh_soft"), (T3 + .1, "pop_low"), (T3 + .35, "zap"), (T3 + .9, "blip_soft"), (T3 + 1.35, "zap"), (T3 + 22 / 12, "clank"), (T3 + 2.3, "blip_soft"), (T3 + 2.65, "zap"), (T4, "whoosh_soft"), (T4 + .1, "pop_low"), (T4 + .5, "whoosh_soft"), (T4 + .95, "whoosh_soft"), (T4 + 1.5, "pop_8bit"), (T4 + 2.1, "buzz_down"), (T4 + 2.6, "blip_soft"),
    (T5, "whoosh_soft"), (T5 + .1, "pop_low"), (T5 + .5, "blip"), (T5 + .9, "buzz_down"), (T5 + 1.3, "pop_8bit"), (T5 + 1.9, "tick"), (T5 + 2.5, "whoosh_rise"), (T6, "whoosh_soft"), (T6 + .1, "pop_low"), (T6 + .6, "blip_soft")] + [(T6 + (14 + 4 * k) / 12, "coin_get" if any(count(k + 1, s) != count(k, s) for s in (0, 1)) else "tick") for k in range(18)] + [(T6 + 83 / 12, "jingle_up"), (T6 + 7.7, "blip_soft"),
    (T7, "whoosh_soft"), (T7 + .1, "pop_low"), (T7 + .6, "blip"), (T7 + 1.35, "pop_8bit"), (T7 + 2.0, "tick"), (T7 + 2.5, "blip_soft"), (T8, "whoosh_soft"), (T8 + .1, "pop_low"), (T8 + .45, "pop_8bit"), (T8 + .75, "pop_8bit"), (TS - .4, "whoosh_rise"), (TS, "zap"), (TS + .35, "clank"), (TS + .8, "blip_soft"), (TQ, "pop_low"), (TQ + .15, "pop_8bit"), (TQ + .29, "pop_8bit")] + [(TQ + .8 + .36 * k, "blip_soft") for k in range(5)] + [(T - .35, "whoosh_rise")]; SFX.sort()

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
