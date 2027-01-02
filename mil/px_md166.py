"""MD166 최악의 불침번 순번 (군대 공감 원리, 픽셀 v3, 33.8초 논쟁형). 3D는 mil/assets_px_watch3.py → px3/MD166
흐름: 잠든 셋 위를 오가는 집게(1 첫 번째 2 한가운데 3 마지막) → 첫 번째: 혼자 못 눕는다 → 한가운데: 침대가 두 동강 → 마지막: 눕자마자 해 → 같은 만큼 못 자면 기분도 같을까? → 첫날은 비슷 → 둘째 밤 뒤 -12% 대 -31% → 반전: 그 실험은 하룻밤 8번 → 셋 다 억울한 근거 → 판정.
지킬 것: 시간표·인원·교대·경계 절차를 말하지 않는다. 실험은 여덟 번 깨운 조건임을 밝히고 순번의 승자를 정하지 않는다. MD87(놀람 반사·수면 관성) 설명을 되풀이하지 않는다.
사용: python -X utf8 mil/px_md166.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD166)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_night as N                                  # 달빛 밤. 해가 뜬 장면만 아침 색(밝은 톤 day()는 부르지 않는다)
from px_kit3 import *
import px_ppl as PP; PP.setup()
import px_vote as V
px.SAFE = True
import px_tone; px_tone.plate()                         # 아침 장면에서도 로고가 읽히게
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 33.8; BGM = "briefing"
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
def air(im, t): return L.dust(im, t, 26, 5, 250, 600, -20, (K[5], CREAM[1], E[2]))

@lru_cache(40)
def shot(n, i, mode):
    """3D 한 장. mode: n=달빛 밤, d=해 뜬 아침, h=왼쪽은 밤·오른쪽은 아침"""
    q = K0(n, i); a = A(q); mo = a.get("moon")
    if mode != "d": nt = N.scene(D, q, moon=(int(mo[0]), int(mo[1]), 20) if mo else None, soft=True).convert("RGB")
    if mode != "n": im = Image.new("RGB", (W, H), (244, 196, 112)); c = PP.seq(D, n, have(n, i)); im.paste(c, (0, 0), c)
    if mode == "n": return nt
    if mode == "h": m = (np.clip((L.XS - 196) / 46, 0, 1) > L.BT); im = Image.fromarray(np.where(m[..., None], np.asarray(im), np.asarray(nt)))
    return im
def room(n, i, t, mode="n"):
    """실내 3D 한 장 + 감은 눈 선 + 먼지"""
    im = shot(n, i, mode).copy(); a = A(K0(n, i)); d = ImageDraw.Draw(im)
    for j in range(4):
        for s in (0, 1):
            if f"e{j}{s}0" in a: d.line([tuple(int(v) for v in a[f"e{j}{s}{k}"][:2]) for k in (0, 1, 2)], fill=INK, width=3, joint="curve")
    return L.dust(im, t, 20, 5, 200, 600, -12, (K[5], CREAM[1], S[1]))
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
def P_(t, n, i, a): return ep.at(t, *A(K0(n, i))[a])
NV = (46, 92, 150)
T1, T2, T3, T4, T5, T6, T7, T8, TQ = 3.4, 6.5, 10.1, 13.4, 17.0, 19.4, 23.4, 26.9, 30.4                    # 첫 번째·한가운데·마지막·실험·첫날·둘째 밤·여덟 번·근거·질문
ia = lambda t: int(t * 12) % 42
ib = lambda t: fr(t, T1, 40, 12.9)
ic = lambda t: fr(t, T2, 44, 12.3)
id_ = lambda t: fr(t, T3, 42, 12.8)
ie = lambda t: fr(t, T4, 44, 12.3)
def if_(t): return min(28, int((t - T5) * 12)) if t < T6 else min(77, 29 + int((t - T6) * 12.2))
ig = lambda t: fr(t, T7, 42, 12)
ih = lambda t: int((t - T8) * 12) % 86
def s1(t): return room("a", ia(t), t)
def s2(t):
    """손전등 빛줄기: 앞에 자는 사람 얼굴로. 점무늬는 화면 확대와 겹쳐 바둑판이 되므로 고르게 물들인다"""
    i = ib(t); im = room("b", i, t); a = A(K0("b", i)); (x0, y0), (x1, y1) = a["tor"][:2], a["tgt"][:2]
    m = Image.new("L", (W, H)); dx, dy = x1 + 14 - x0, y1 - 6 - y0; l = max(1, math.hypot(dx, dy)); u, v = -dy / l, dx / l; ImageDraw.Draw(m).polygon([(x0 + u * 7, y0 + v * 7), (x0 + dx * 1.55 + u * 72, y0 + dy * 1.55 + v * 72), (x0 + dx * 1.55 - u * 72, y0 + dy * 1.55 - v * 72), (x0 - u * 7, y0 - v * 7)], fill=255); m = np.asarray(m) > 0; q = np.asarray(im).astype(float); q[m] = q[m] * (1.0, .93, .82) + np.array((24, 12, -4)); return Image.fromarray(q.clip(0, 255).astype(np.uint8))
def s3(t): return room("c", ic(t), t)
def s4(t): return room("d", id_(t), t, "n" if id_(t) < 15 else "d")
def s5(t): return room("e", ie(t), t)
def s6(t): return room("f", if_(t), t, "d")
def s7(t): return room("g", ig(t), t)
def s8(t): return room("h", ih(t), t, "h")
# ---------------- 글자(고정층) ----------------
NM = ("첫 번째", "한가운데", "마지막")
def three(h, t, hot=-1, t0=-9, X=(62, 156, 250)):
    """번호 셋 + 이름판"""
    for k, x in enumerate(X):
        V.badge(h, x, 414, str(k + 1), t, t0 + .12 * k, 2, "hot" if hot == k else "")
        if t > t0 + .12 * k: w = max(px.F11.getlength(NM[k]), px.cap_w(px.en(NM[k])) if px.en(NM[k]) else 0); px.tag(h, (int(x - w / 2 - 6), 444), NM[k])
CR, HT = T2 + 17 / 12.3, T3 + 15 / 12.8                                                                  # 침대가 갈라지는 순간·해가 뜨는 순간
def o1(h, t):
    V.ask(h, t, -1, "불침번 순번", "최악은 몇 번?"); V.timer(h, t, 1.0, 3.3); i = ia(t); three(h, t, 0 if i < 8 or i > 38 else 1 if i < 18 or i > 30 else 2)
def o2(h, t): card(h, t, 1, T1 + .05, "첫 번째: 다 자는데", "나만 못 눕는다", NV)
def o3(h, t):
    if t < CR: card(h, t, 2, T2 + .05, "한가운데: 이제 막", "꿈속인데…", L.RED)
    else:
        card(h, t, 2, CR, "한가운데: 밤잠이", "두 동강 났다", L.RED)
        if t < CR + .5: title(h, 256, 240, "쩍!", GOLD[2], 1); px.en_out(h, 256, 265, "쩍!")
def o4(h, t):
    if t < HT: card(h, t, 3, T3 + .05, "마지막: 드디어", "눕는다!", GOLD[0])
    else: card(h, t, 3, HT, "마지막: 눕자마자", "아침이 왔다", GOLD[0])
def o5(h, t):
    card(h, t, 4, T4 + .05, "줄어든 잠이 비슷하면", "기분도 같을까?", INK)
    t > T4 + .6 and px.tag(h, (22, 440), "늦게 재운 쪽"); t > T4 + 1.2 and px.tag(h, (186, 440), "자꾸 깨운 쪽")
def o6(h, t):
    i = if_(t)
    if t < T6:
        card(h, t, 5, T5 + .05, "첫날 밤 뒤 기분은", "둘 다 비슷", INK); t > T5 + .5 and (px.tag(h, (22, 440), "늦게 재운 쪽"), px.tag(h, (186, 440), "자꾸 깨운 쪽")); return
    card(h, t, 6, T6 + .05, "둘째 밤을 보내니", "차이가 벌어졌다", L.RED); u = ease_(seg(t, T6 + .17, T6 + 1.8))
    for x, v in ((80, 12), (226, 31)): round(v * u) and title(h, x, 380, f"-{int(round(v * u))}%", GOLD[2] if v < 20 else L.RED, 2)
    px.tag(h, (22, 440), "늦게 재운 쪽"); px.tag(h, (186, 440), "자꾸 깨운 쪽")
ease_ = lambda q: q * q * (3 - 2 * q)
def o7(h, t):
    n = min(8, max(0, (ig(t) + 2) // 4)); q = T7 + 1.1
    if t < q: card(h, t, 7, T7 + .05, "그럼 최악은", "한가운데?", L.RED)
    else: card(h, t, 7, q, "잠깐, 이 실험은", "하룻밤 8번 깨웠다", INK)
    if n: title(h, 262, 300, str(n), GOLD[2], 3)
    if t > T7 + 2.0: px.tag(h, (22, 440), "군대 공감은 프로필에 더 있다")
def o8(h, t):
    if t < TQ:
        k = min(2, int((t - T8) / 1.15)); S_ = (("첫 번째의 억울함", "혼자 못 눕는다", NV), ("한가운데의 억울함", "잠이 두 동강", L.RED), ("마지막의 억울함", "다시 잘 틈이 없다", GOLD[0]))[k]
        card(h, t, 8 + k, T8 + .05 + 1.15 * k, *S_); three(h, t, k, X=(122, 194, 264)); return
    V.ask(h, t, TQ, "그래서 최악은", "여러분 판정은?"); three(h, t, V.turn(t, TQ + .6, 3, .36), X=(122, 194, 264))
ep.scenes = [(0, s1, lambda t: (180, 335, 1.0 + .06 * in_out(seg(t, 0, T1))), o1), (T1, s2, lambda t: (182, 335, z(t, T1, T2, 1.0, 1.06)), o2), (T2, s3, lambda t: (180, 340, 1.0 + .07 * in_out(seg(t, CR - .1, CR + .25))), o3), (T3, s4, lambda t: (180, 330, 1.0 + .06 * in_out(seg(t, HT - .05, HT + .3))), o4),
    (T4, s5, lambda t: (180, 335, z(t, T4, T5, 1.06, 1.0)), o5), (T5, s6, lambda t: (180, 345, 1.0 + .05 * in_out(seg(t, T6, T6 + 1.9))), o6), (T7, s7, lambda t: (180, 330, 1.0 + .05 * in_out(seg(t, T7, T8))), o7), (T8, s8, lambda t: (180, 335, 1.0 + .05 * in_out(seg(t, TQ, T))), o8)]
ep.shakes = [(CR, 3), (HT, 2)]
SFX = [(0, "whoosh_rise"), (.2, "pop_low"), (.75, "blip_soft")] + V.think(1.0, 3.3) + [(T1, "whoosh_soft"), (T1 + .1, "pop_low"), (T1 + .6, "blip_soft"), (T1 + 1.0, "pop_8bit"), (T1 + 17 / 12.9, "tick"), (T1 + 1.9, "blip_soft"), (T1 + 34 / 12.9, "tick"),
    (T2, "whoosh_soft"), (T2 + .1, "pop_low"), (T2 + .6, "blip_soft"), (T2 + 1.0, "tick"), (T2 + 1.15, "tick"), (CR, "hit_crunch"), (CR + .05, "clank"), (CR + .5, "buzz_down"), (CR + 1.1, "blip_soft"), (CR + 1.6, "tick"), (T3, "whoosh_soft"), (T3 + .1, "pop_low"), (T3 + .6, "blip_soft"), (HT - .2, "whoosh_soft"), (HT, "jingle_up"), (HT + .25, "pop_8bit"), (HT + .4, "pop_8bit"), (HT + 1.0, "blip_soft"), (HT + 1.6, "buzz_down"),
    (T4, "whoosh_soft"), (T4 + .1, "pop_low")] + [(T4 + (3 + 11 * k) / 12.3, "tick") for k in range(4)] + [(T4 + .6, "pop_8bit"), (T4 + 1.35, "pop_8bit"), (T4 + 2.35, "blip_soft"), (T4 + 3.2, "blip_soft"), (T5, "whoosh_soft"), (T5 + .1, "pop_low"), (T5 + .5, "pop_8bit"), (T5 + 1.1, "blip_soft"), (T5 + 1.7, "blip_soft"), (T6, "pop_low")] + [(T6 + .2 + .14 * k, "tick") for k in range(11)] + [(T6 + 1.85, "buzz_down"), (T6 + 2.5, "blip_soft"), (T6 + 3.2, "blip_soft"),
    (T7, "whoosh_soft"), (T7 + .08, "pop_low")] + [(T7 + (2 + 4 * k) / 12, "blip" if k % 2 else "tick") for k in range(8)] + [(T7 + 1.1, "zap"), (T7 + 2.75, "coin_get"), (T7 + 3.1, "blip_soft"), (T8, "whoosh_soft"), (T8 + .1, "pop_low"), (T8 + .6, "blip_soft"), (T8 + 1.2, "clank"), (T8 + 1.8, "blip_soft"), (T8 + 2.35, "coin_get"), (T8 + 2.9, "blip_soft"), (TQ, "pop_low"), (TQ + .15, "pop_8bit")] + [(TQ + .6 + .36 * k, "blip_soft") for k in range(7)] + [(T - .35, "whoosh_rise")]; SFX.sort()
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
