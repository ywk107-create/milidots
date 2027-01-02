"""MD162 에뮤 전쟁 (비교·랭킹, 픽셀 v3 밝은 톤, 35.6초 논쟁형). 3D는 mil/assets_px_emu.py → px3/MD162
흐름: 군인 옆으로 쏟아지는 에뮤 떼(1 군대 2 에뮤) → 밀밭 → 3명·1만 발 → 1,000마리 앞 고장 → 트럭도 놓침 → 엿새 만에 철수 → 반전: 다시 와서 986마리 보고 → 농부들이 또 부름 → 양쪽 근거 → 판정.
지킬 것: 승자를 정하지 않는다(승부 바늘은 가운데서 끝남). 986은 '군대의 보고'이자 논란인 숫자. 맞거나 쓰러진 새·피는 그리지 않는다.
사용: python -X utf8 mil/px_md162.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD162)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_tone; px_tone.day()                          # 밝은 톤. 노을·밤·그날의 기록이면 이 줄을 지운다
from px_kit3 import *
import px_ppl as PP; PP.setup()
import px_vote as V
px.SAFE = True
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 35.6; BGM = "march"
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
T1, T2, T3, T4, T5, T6, T7, T8, TQ = 3.4, 6.6, 9.8, 14.7, 17.7, 21.0, 25.9, 29.5, 32.5      # 밀밭·세 사람·고장·트럭·철수·복귀·편지·눈싸움·질문
JAM, MOW = T3 + 24 / 12.3, T6 + 2.3
ia = lambda t: int(t * 12) % 24
i_d = lambda t: fr(t, T3, 60, 12.3)
def i_g(t): i = int((t - T6) * 10); return i if i < 36 else 32 + i % 4
ih = lambda t: fr(t, T7, 44, 12.3)
ii = lambda t: int((t - T8) * 10) % 24
def s1(t): return air(lay("a", ia(t)), t)
def s2(t): return air(lay("b", fr(t, T1, 40, 12.6)), t)
def s3(t): return air(lay("c", fr(t, T2, 40, 12.6)), t)
def s4(t):
    i = i_d(t); im = lay("d", i); a = A(K0("d", i)); mx, my = a["muz"]; gx, gy = a["gun"]
    if 14 <= i < 23 and i % 2: im = L.fire(im, [(mx, my - 6, 9, 13, 0), (mx, my - 3, 5, 7, 0)], t=t)
    if t > JAM:
        u = t - JAM; im = L.debris(im, u, 9, gx, gy - 6, 4, spd=(50, 150), ang=(-150, -30), life=1.1, cols=(INK, S[1], CREAM[1], GOLD[1])); im = L.streaks(im, gx, gy - 4, -90, 150, 9, 12, 30, 3) if u < .12 else im
        v = min(1, u / 1.0); im = L.smoke(im, [(gx + 5 * math.sin(k * 2 + t * 2), gy - 12 - ((t * 26 + k * 13) % 44), 4 + ((t * 26 + k * 13) % 44) * .17) for k in range(4)], t=t, dens=.8 * v)
    return air(im, t)
def s5(t):
    im = lay("e", int((t - T4) * 12) % 16); c = (E[1], E[2], K[4], CREAM[1]); f = lambda k, sp: (t * sp + k * .25) % 1
    im = L.smoke(im, [(150 - 130 * f(k, 1.1), 438 - 26 * f(k, 1.1) + 6 * (k % 2), 7 + 20 * f(k, 1.1)) for k in range(4)], 6, c, .55, 14, t=t); return air(im, t * 4)
def s6(t): return air(lay("f", fr(t, T5, 40, 12.2)), t)
def s7(t):
    i = i_g(t); im = lay("g", i); a = A(K0("g", i)); mx, my = a["muz"]; ex, ey = a["ej"]
    if i % 2 and t < T7 - .9: im = L.fire(im, [(mx + 13, my - 1, 17, 9, 0), (mx + 6, my, 9, 6, 0)], t=t, seed=i % 5)
    if t < T7 - .9: im = L.debris(im, (t * 3) % 1, 5, ex, ey, int(t * 3) + 2, spd=(50, 110), ang=(-150, -80), life=.9, cols=(GOLD[1], GOLD[0], GOLD[2]))
    return air(im, t)
def s8(t): return air(lay("h", ih(t)), t)
def s9(t): return air(lay("i", ii(t)), t)
# ---------------- 글자(고정층) ----------------
NX, NV = (T3, JAM - .1, JAM + .35, T4 + .8, T4 + 1.5, T5 + .6, T5 + 1.2, T6 + .5, T6 + 1.3, MOW, MOW + 1.5, T7 + .7, T7 + 1.6, T8), (0, -.30, .30, .36, .60, .62, .88, .86, .50, .45, -.62, -.60, 0, 0)
def needle(h, t):
    """승부 바늘: 왼쪽 군대 ~ 오른쪽 에뮤. 마지막은 가운데서 흔들린다(승자를 정하지 않음)"""
    v = float(np.interp(t, NX, NV)) + .035 * math.sin(t * 7) + (.16 * math.sin(t * 4.2) if t > T7 + 1.5 else 0); d = ImageDraw.Draw(h); x0, x1, y = 34, 326, 196; d.rectangle([x0 + 2, y + 2, x1 + 2, y + 19], fill=INK); px.panel(d, [x0, y, x1, y + 17], px.NIGHT, bevel=1)
    for k in range(20):
        u = (k + .5) / 20 * 2 - 1; X = x0 + 64 + k * 8.2; on = (u < 0 and v <= u) or (u > 0 and v >= u); d.rectangle([int(X), y + 6, int(X + 5), y + 12], fill=((132, 166, 76) if u < 0 else (92, 164, 216)) if on else px.NIGHT[2])
    px.text(d, (x0 + 6, y + 4), "군대", (172, 200, 110), FB11); px.text(d, (x0 + 31, y + 4), "Army", CREAM[1], FB11); px.text(d, (x1 - 6, y + 4), "Emu", CREAM[1], FB11, "ra"); px.text(d, (x1 - 31, y + 4), "에뮤", (130, 196, 236), FB11, "ra")
    X = int(180 + 82 * max(-1, min(1, v))); d.polygon([(X - 6, y - 4), (X + 6, y - 4), (X, y + 8)], fill=INK); d.polygon([(X - 4, y - 3), (X + 4, y - 3), (X, y + 5)], fill=GOLD[1]); d.rectangle([X - 1, y + 3, X + 1, y + 15], fill=GOLD[2])
def two(h, t, hot=-1, t0=-9, y=446): V.badge(h, 78, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="군대"); V.badge(h, 232, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="에뮤")
def o1(h, t): V.ask(h, t, -1, "기관총 든 군대", "새한테 졌다?"); V.timer(h, t, 1.0, 3.3); two(h, t, V.turn(t, 1.0, 2, .34))
def o2(h, t): card(h, t, 2, T1 + .1, "1932년 호주 서부", "밀밭에 나타난 에뮤", GOLD[0]); i = fr(t, T1, 40, 12.6); t > T1 + 1.9 and tag(h, P_(t, "b", i, "h0"), (22, 420), "에뮤, 키 큰 새")
def o3(h, t):
    i = fr(t, T2, 40, 12.6); card(h, t, 3, T2 + .1, "군인 3명 출동", "탄약 1만 발", L.RED)
    if t > T2 + .9: tag(h, ep.at(t, *A(K0("c", i))["g0"]), (22, 436), "루이스 기관총")
    if t > T2 + 1.5: tag(h, ep.at(t, *A(K0("c", i))["box"]), (196, 446), "탄약 상자")
def pow_(h, t, t0, x, y, s, k=2, c=GOLD[2], d_=.9):
    if t0 <= t < t0 + d_: u = t - t0; j = int(4 * math.exp(-u * 9) * math.sin(u * 60)); r = title(h, x + j, y, s, c, k); px.en_out(h, x + j, r[3] + 4, s)
def o4(h, t):
    if t < JAM: card(h, t, 4, T3 + .1, "코앞에 에뮤", "약 1,000마리", GOLD[0])
    else: card(h, t, 5, JAM, "겨우 12마리 만에", "기관총 고장", L.RED); pow_(h, t, JAM, 92, 232, "철컥!")
    needle(h, t)
def o5(h, t): card(h, t, 6, T4 + .1, "그럼 트럭으로!", "그래도 못 잡았다", L.RED); needle(h, t)
def o6(h, t): card(h, t, 7, T5 + .1, "첫 작전 결과", "엿새 만에 철수", L.RED); needle(h, t); t > T5 + 1.2 and px.tag(h, (22, 446), "11월 2일에서 8일까지")
def o7(h, t):
    if t < MOW: card(h, t, 8, T6 + .1, "농부들이 항의하자", "닷새 뒤 다시 출동", GOLD[0])
    else:
        n = int(round(986 * out_cubic(seg(t, MOW, MOW + 1.3)))); k = pop(t, MOW); px._NUM["34,326"] = 9; d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.big(h, (118, 142 + k), str(n), L.RED, 2, shadow=None); d = ImageDraw.Draw(h); px.text(d, (242, 120 + k), "마리 잡았다", INK, FB22, "mt"); V.sub(h, 180, 167 + k, "마리 잡았다")
        if t > MOW + 1.5: V.stamp(h, 236, 412, "군대의 보고", t, MOW + 1.5); t > MOW + 1.9 and px.tag(h, (150, 448), "지금도 논란인 숫자")
    needle(h, t)
def o8(h, t):
    card(h, t, 10, T7 + .1, "그 뒤에도 농부들은", "또 군대를 불렀다", GOLD[0]); needle(h, t)
    for k, s in enumerate(("1934", "1943", "1948")):
        if t > T7 + 1.0 + .34 * k: d = ImageDraw.Draw(h); x = 24 + 56 * k; d.rectangle([x + 2, 416, x + 52, 436], fill=INK); px.panel(d, [x, 414, x + 50, 434], CREAM, bevel=1); px.text(d, (x + 26, 420), s, INK, FB11, "mt"); d.line([x + 6, 430, x + 44, 418], fill=L.RED, width=2)
    if t > T7 + 2.1: px.tag(h, (24, 441), "정부는 모두 거절")
    if T7 + .25 < t < T7 + .98: px.tag(h, (24, 441), "이런 황당한 실화는 프로필에")
EV = ((.25, 0, "986마리 보고"), (.95, 1, "6일 만에 철수"), (1.65, 0, "다친 군인 0명"), (2.2, 1, "트럭도 놓쳤다"))
def o9(h, t):
    if t < TQ:
        for s in (0, 1):
            L_ = [e for e in EV if e[1] == s and t >= T8 + e[0]]; x = 16 + 163 * s; d = ImageDraw.Draw(h); d.rectangle([x + 3, 107, x + 163, 191], fill=INK); px.panel(d, [x, 104, x + 160, 188], CREAM, bevel=1); px.brackets(d, [x + 3, 107, x + 157, 185], GOLD[0], 6, 0); d.rectangle([x + 6, 110, x + 154, 126], fill=(70, 92, 44) if s == 0 else (36, 84, 128)); px.text(d, (x + 80, 113), ("1  군대  Army", "2  에뮤  Emu")[s], CREAM[2], FB11, "mt")
            if L_: e = L_[-1]; q = int(5 * (1 - out_back(seg(t, T8 + e[0], T8 + e[0] + .25)))); px.text(d, (x + 81, 134 + q), e[2], L.RED, FB22, "mt"); V.sub(h, x + 80, 163 + q, e[2], INK)
        needle(h, t); return
    V.ask(h, t, TQ, "이 대결의 승자", "여러분 판정은?"); needle(h, t); two(h, t, V.turn(t, TQ + .8, 2, .36), TQ + .15)
ep.scenes = [(0, s1, lambda t: (180, 330, 1.0 + .05 * in_out(seg(t, 0, T1))), o1), (T1, s2, lambda t: (200, 335, z(t, T1, T2, 1.10, 1.01)), o2), (T2, s3, lambda t: (182, 350, z(t, T2, T3, 1.0, 1.08)), o3),
    (T3, s4, lambda t: (186, 330, 1.0 + .07 * in_out(seg(t, T3, JAM)) - .05 * in_out(seg(t, JAM + 1.2, T4))), o4), (T4, s5, lambda t: (190, 335, 1.02 + .03 * math.sin((t - T4) * 1.6)), o5), (T5, s6, lambda t: (188, 330, z(t, T5, T6, 1.0, 1.08)), o6),
    (T6, s7, lambda t: (176, 350, z(t, T6, T7, 1.0, 1.10)), o7), (T7, s8, lambda t: (184, 330, z(t, T7, T8, 1.0, 1.08)), o8), (T8, s9, lambda t: (180, 330, 1.0 + .06 * in_out(seg(t, T8, TQ)) - .04 * in_out(seg(t, TQ, T))), o9)]
ep.shakes = [(JAM, 3), (T4 + .5, 2), (T4 + 1.5, 2), (T4 + 2.4, 2), (MOW + 1.5, 2), (T8 + .25, 2), (T8 + .95, 2)]
SFX = [(0, "whoosh_rise"), (.25, "pop_low"), (.6, "whoosh_soft")] + V.think(1.0, 3.3) + [(T1, "whoosh_soft"), (T1 + .3, "pop_8bit"), (T1 + .55, "pop_8bit"), (T1 + .8, "pop_8bit"), (T1 + 1.1, "pop_8bit"), (T1 + 1.65, "pop_low"), (T1 + 2.5, "blip"), (T2, "whoosh_soft"), (T2 + .2, "clank"), (T2 + .75, "pop_8bit"), (T2 + 1.5, "clank"), (T2 + 1.8, "pop_8bit"), (T2 + 2.5, "blip_soft"),
    (T3, "whoosh_soft"), (T3 + .4, "tick"), (T3 + .8, "tick"), (T3 + 1.15, "hit_crunch"), (T3 + 1.45, "hit_crunch"), (T3 + 1.7, "hit_crunch"), (JAM, "clank"), (JAM + .05, "buzz_down"), (JAM + .5, "tick"), (JAM + .78, "tick"), (JAM + 1.06, "tick"), (JAM + 1.45, "whoosh_rise"), (JAM + 2.1, "whoosh_soft"),
    (T4, "whoosh_rise"), (T4 + .5, "clank"), (T4 + 1.0, "pop_low"), (T4 + 1.5, "clank"), (T4 + 2.0, "pop_low"), (T4 + 2.4, "clank"), (T5, "whoosh_soft"), (T5 + .2, "buzz_down"), (T5 + 1.0, "tick"), (T5 + 1.5, "tick"), (T5 + 2.1, "pop_8bit"), (T5 + 2.7, "blip"),
    (T6, "whoosh_rise"), (T6 + .1, "alarm_2tone"), (T6 + .7, "hit_crunch"), (T6 + 1.1, "hit_crunch"), (T6 + 1.5, "hit_crunch"), (T6 + 1.9, "hit_crunch"), (MOW, "pop_low")] + [(MOW + .1 + .12 * k, "tick") for k in range(10)] + [(MOW + 1.5, "hit_crunch"), (MOW + 1.9, "blip_soft"), (T7, "whoosh_soft"), (T7 + .8, "pop_8bit"), (T7 + 1.0, "tick"), (T7 + 1.34, "tick"), (T7 + 1.5, "whoosh_rise"), (T7 + 1.68, "tick"), (T7 + 2.1, "buzz_down"), (T7 + 2.9, "blip"),
    (T8, "whoosh_soft"), (T8 + .25, "clank"), (T8 + .95, "clank"), (T8 + 1.65, "clank"), (T8 + 2.2, "clank"), (TQ, "pop_low"), (TQ + .15, "pop_8bit"), (TQ + .29, "pop_8bit")] + [(TQ + .8 + .36 * k, "blip_soft") for k in range(6)] + [(T - .35, "whoosh_rise")]; SFX.sort()

def frame(t):
    if t < 0: return lay("z", 21)                        # 표지 전용 그림(대본 thumb.t = -1)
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
