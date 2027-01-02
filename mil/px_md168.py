"""MD168 햄버거에 딸기잼을 바른다고? (군대 공감, 픽셀 v3, 34.2초 논쟁형). 3D는 mil/assets_px_burger.py → px3/MD168
흐름: 잼을 붓는 손과 놀란 얼굴(1 바른다 2 안 바른다) → 잼 바르기·단짠 한입 → 치즈 쭈욱·고기 그대로 → 스웨덴 미트볼·미국 샌드위치 → 설탕과 소금을 물에 섞은 실험 → 같은 결과 다른 결론 → 판정.
지킬 것: 상표·부대·식단표·급식 평가 없음. 실험은 세기를 맞춘 물맛 실험이라 버거의 답으로 말하지 않는다. 어느 쪽이 맛있는지 정하지 않는다.
사용: python -X utf8 mil/px_md168.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD168)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_tone as PT                                  # 창밖만 장면마다 낮·노을로 바꾼다(day()는 부르지 않는다)
from px_kit3 import *
import px_ppl as PP; from px_food import FM; PP.PM.update(FM); PP.setup()
import px_vote as V
px.SAFE = True; PT.plate()
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 34.2; BGM = "hangar"
ep = Ep(ID, T, D, colors=60); A = ep.anc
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
def steam(im, t, x, y, n=9, w=70, seed=1):
    """음식에서 피어오르는 김(작은 도트 줄기)"""
    a = np.array(im); rn = np.random.RandomState(seed)
    for k in range(n):
        x0, ph, sp = x + rn.uniform(-w, w), rn.uniform(0, 1), rn.uniform(.28, .42); u = (t * sp + ph) % 1; yy = int(y - 95 * u); L_ = int(16 * math.sin(math.pi * u))
        for q in range(L_):
            xx = int(x0 + 5 * math.sin((yy - q) * .11 + k + t * 1.5)); Y = yy - q
            if 0 <= xx < W - 2 and 0 <= Y < H and (xx + Y) % 2 == 0: a[Y, xx:xx + 2] = CREAM[2]
    return Image.fromarray(a)
def air(im, t): return L.dust(im, t, 22, 5, 200, 600, -14, (CREAM[1], K[5], CREAM[2]))
def sunbeam(im, t):
    """창가에서 들어오는 빛줄기(도트 무늬로만)"""
    a = np.array(im); Y, X = np.mgrid[0:H, 0:W]; u = X + Y * .55 - 300 + 5 * math.sin(t * .8); m = ((np.abs(u) < 26) | (np.abs(u - 78) < 15)) & (Y < 470) & ((X + 2 * Y) % 5 == 0); a[m] = (a[m] * .55 + np.array(CREAM[2]) * .45).astype(np.uint8); return Image.fromarray(a)
@lru_cache(None)
def dayback(hz, seed=5): return daylit(PT.sky(hz, seed))
def daylit(im):
    a = np.asarray(im.convert("RGB")); u, v = np.unique(px._pack(a), return_inverse=True); return Image.fromarray(np.array([PT.bright((int(c) >> 16, int(c) >> 8 & 255, int(c) & 255)) for c in u], np.uint8)[v.reshape(-1)].reshape(a.shape))
def room(n, i, day=True):
    """창밖 하늘(낮/노을) + 3D 한 장"""
    im = dayback(300).copy() if day else backdrop(190).copy(); s = PP.seq(D, n, have(n, i)); im.paste(s, (0, 0), s); return im
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
JAM, NV = (176, 24, 44), (46, 92, 150)
T1, T2, T3, T4, T5, T5b, T6, T6b, T6c, T7, T7b, TQ = 3.4, 6.0, 8.6, 11.2, 13.8, 15.9, 17.8, 20.7, 23.0, 25.2, 28.0, 30.8      # 잼 바르기·단짠·치즈·그대로·미트볼·샌드위치·실험·결과·한계·근거1·근거2·질문
ia = lambda t: int(t * 12) % 42 if t < T1 else (int((t - T) * 12 - 1e-6) - 1) % 42
ib, ic, id_, ie = [(lambda t, a=a: fr(t, a, 32, 12.4)) for a in (T1, T2, T3, T4)]
if_ = lambda t: fr(t, T5, 50, 12.5)
ig = lambda t: fr(t, T6, 90, 12.2)
ii = lambda t: fr(t, T7, 72, 12.9)
g_ = lambda i: T6 + i / 12.2
s1 = lambda t: air(room("a", ia(t)), t)
s2 = lambda t: air(room("b", ib(t)), t)
s3 = lambda t: air(sunbeam(room("c", ic(t)), t), t)
s4 = lambda t: steam(room("d", id_(t)), t, 180, 300, 16, 110)
s5 = lambda t: air(room("e", ie(t), False), t)
s6 = lambda t: steam(room("f", if_(t), False), t, 130, 350, 9, 70)
s7 = lambda t: steam(room("g", ig(t)), t, 190, 420, 12, 140, 4)
s8 = lambda t: air(sunbeam(room("i", ii(t), False), t), t)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=446): V.badge(h, 48, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="바른다"); V.badge(h, 214, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="안 바른다")
def o1(h, t): V.ask(h, t, -1, "햄버거에 딸기잼을", "바른다고?"); V.timer(h, t, 1.0, 3.3); two(h, t, V.turn(t, 1.0, 2, .34))
def o2(h, t): card(h, t, 1, T1 + .05, "1 바른다: 빵 안쪽에", "딸기잼을 듬뿍", JAM)
def o3(h, t):
    card(h, t, 2, T2 + .05, "짭짤한 고기에", "달콤한 잼 한입!", JAM)
    if t > T2 + 12 / 12.4: px.tag(h, (22, 446), "단짠")
def o4(h, t): card(h, t, 3, T3 + .05, "2 안 바른다: 고기와", "치즈면 충분하다", NV)
def o5(h, t): card(h, t, 4, T4 + .05, "짭짤한 고기 맛", "그대로가 좋다", NV)
def o6(h, t):
    if t < T5b: card(h, t, 5, T5 + .05, "고기에 잼이라니", "군대에만 있을까?", L.RED); t > T5 + .7 and px.tag(h, (22, 446), "스웨덴: 미트볼 + 잼")
    else: card(h, t, 6, T5b, "미국엔 튀긴 햄 치즈", "샌드위치에 잼", JAM); t > T5b + .4 and px.tag(h, (22, 446), "몬테크리스토 샌드위치")
def o7(h, t):
    if t < T6b: card(h, t, 7, T6 + .05, "단맛과 짠맛을 섞으면", "누가 이길까?", INK)
    elif t < T6c: card(h, t, 8, T6b, "짠맛 느낌이 약 83%", "줄어들었다", L.RED)
    else: card(h, t, 9, T6c, "물에 섞은 실험이라", "버거의 답은 아니다", INK); t > T6c + .5 and px.tag(h, (22, 446), "군대 궁금증은 프로필에 더 있다")
    if t >= T6b: n = int(83 * out_cubic(seg(t, T6b, T6b + .9))); title(h, 226, 232, f"-{n}%", GOLD[2], 2)
def o8(h, t):
    if t < T7b: card(h, t, 10, T7 + .05, "1 짠맛이 순해지니", "그래서 잼이다!", JAM); two(h, t, 0, T7 + .3)
    else: card(h, t, 11, T7b, "2 그 맛있는 짠맛을", "왜 숨기나?", NV); two(h, t, 1)
def o9(h, t): V.ask(h, t, TQ, "햄버거에 딸기잼", "여러분 판정은?"); two(h, t, V.turn(t, TQ + .5, 2, .36))
ep.scenes = [(0, s1, lambda t: (180, 350, 1.0 + .06 * in_out(seg(t, 0, T1))), o1), (T1, s2, lambda t: (180, 340, 1.0), o2), (T2, s3, lambda t: (180, 340, 1.0 + .05 * in_out(seg(t, T2 + .6, T2 + .8)) - .05 * in_out(seg(t, T2 + 1.0, T2 + 1.5))), o3), (T3, s4, lambda t: (180, 330, 1.0), o4), (T4, s5, lambda t: (180, 340, 1.0 + .04 * in_out(seg(t, T4 + 1.2, T4 + 1.4))), o5),
    (T5, s6, lambda t: (180, 380, 1.0 + .04 * in_out(seg(t, T5b, T6))), o6), (T6, s7, lambda t: (180, 340, 1.0), o7), (T7, s8, lambda t: (180, 340, 1.0 + .03 * in_out(seg(t, T7b, TQ))), o8), (TQ, s1, lambda t: (180, 350, 1.06 - .06 * in_out(seg(t, TQ, T))), o9)]
SP = g_(22)                                                                                              # 첨벙
ep.shakes = [(SP, 3), (T2 + 11 / 12.4, 2)]
SFX = [(0, "whoosh_rise"), (.2, "pop_low"), (.75, "blip_soft")] + V.think(1.0, 3.3) + [(T1, "whoosh_soft"), (T1 + .1, "pop_low")] + [(T1 + .4 + .26 * k, "blip_soft" if k % 2 else "pop_8bit") for k in range(7)] + [(T1 + 2.3, "whoosh_soft"),
    (T2, "whoosh_soft"), (T2 + .1, "pop_low"), (T2 + .5, "blip_soft"), (T2 + 11 / 12.4, "hit_crunch"), (T2 + 1.25, "coin_get"), (T2 + 1.6, "tick"), (T2 + 1.9, "tick"), (T2 + 2.2, "tick"),
    (T3, "whoosh_soft"), (T3 + .1, "pop_low"), (T3 + .35, "whoosh_rise"), (T3 + 1.0, "blip_soft"), (T3 + 1.5, "blip_soft"), (T3 + 24 / 12.4, "pop_8bit"), (T3 + 27 / 12.4, "pop_8bit"),
    (T4, "whoosh_soft"), (T4 + .1, "pop_low"), (T4 + .35, "buzz_down"), (T4 + .9, "blip_soft"), (T4 + 18 / 12.4, "hit_crunch"), (T4 + 1.8, "tick"), (T4 + 2.1, "tick"), (T4 + 2.4, "tick"),
    (T5, "whoosh_soft"), (T5 + .1, "pop_low"), (T5 + .7, "pop_8bit"), (T5 + 1.2, "blip_soft"), (T5 + 1.7, "whoosh_soft"), (T5b, "pop_low"), (T5b + .4, "pop_8bit"), (T5b + .9, "blip_soft"), (T5b + 1.4, "blip_soft"),
    (T6, "whoosh_soft"), (T6 + .1, "pop_low"), (T6 + .5, "blip_soft"), (g_(12), "whoosh_rise"), (SP, "pop_low"), (SP + .03, "hit_crunch"), (SP + .35, "blip_soft"), (g_(32), "buzz_down"), (T6b, "pop_low")] + [(T6b + .1 * k, "tick") for k in range(1, 9)] + [(T6b + 1.0, "coin_get"), (T6b + 1.5, "blip_soft"), (T6b + 1.9, "blip_soft"), (T6c, "pop_low"), (T6c + .5, "coin_get"), (T6c + 1.0, "blip_soft"), (T6c + 1.4, "blip_soft"), (T6c + 1.8, "blip_soft"),
    (T7, "whoosh_soft"), (T7 + .1, "pop_low"), (T7 + .35, "pop_8bit")] + [(T7 + .8 + .45 * k, "blip_soft") for k in range(4)] + [(T7b - .3, "whoosh_soft"), (T7b, "pop_low")] + [(T7b + .5 + .45 * k, "blip_soft") for k in range(5)] + [(TQ, "whoosh_soft"), (TQ + .05, "pop_low"), (TQ + .15, "pop_8bit")] + [(TQ + .5 + .36 * k, "blip_soft") for k in range(8)] + [(T - .35, "whoosh_rise")]; SFX.sort()
def frame(t):
    if t < 0: return room("z", 0)                                                                            # 표지 전용 그림(대본 thumb.t = -1)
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
