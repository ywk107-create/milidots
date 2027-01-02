"""MD178 휴가 나왔는데 주머니에 무기고 열쇠가 있다고? (군대 실수담, 픽셀 v3, 34.8초). 커뮤니티 경험담에서 상황만 가져와 각색. 3D는 mil/assets_px_keytrip.py → px3/MD178
흐름: 버스에서 열쇠를 꺼내고 얼어붙음 → 같은 시각 부대 → 나라면? 1 전화 2 복귀 → 전화는 아무도 안 받음 → 전력 질주 → 고백 → 같이 찾던 사람 주머니에서도 → 열쇠 둘 → 주머니 총조사(사라진 리모컨) → 다시 버스, 이번엔 리모컨 → 처음으로
지킬 것: 열쇠 보관 자리·관리 절차·무기고·무기는 그리지도 말하지도 않는다. 혼내는 사람 없음. 깎아내리는 말·부대 이름 없음. 각색 표시 칩.
사용: python -X utf8 mil/px_md178.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD178)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_tone
from px_kit3 import *
import px_ppl as PP; from px_food import FM; from px_wild_mat import WM; PP.PM.update(FM); PP.PM.update(WM); PP.setup()
import px_vote as V
px.SAFE = True; px_tone.plate()
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 34.8; BGM = "briefing"
ep = Ep(ID, T, D, colors=60); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps)))
RD, NV, GR = L.RED, (46, 92, 150), (30, 116, 92)
T1, T2, T3, T4, T5, T6, T7, T8, TQ = 3.1, 6.1, 9.4, 12.4, 15.2, 18.4, 22.4, 25.4, 29.5
LAST = [0, T1, T2, T3, T4, T5, T6, T7, T8, TQ, T]; NF = dict(zip("abcdefghij", (40, 38, 42, 38, 36, 40, 50, 38, 50, 64))); TS = dict(zip("abcdefghij", LAST))
def ix(n, t): k = "abcdefghij".index(n); return fr(t, LAST[k], NF[n], (NF[n] + .3) / (LAST[k + 1] - LAST[k] + .17))
FPS = lambda n: (NF[n] + .3) / (LAST["abcdefghij".index(n) + 1] - TS[n] + .17)
at = lambda n, i: TS[n] + i / FPS(n)                                                                    # 3D i번째 장이 나오는 초
SUNNY = ((1.04, 1.02, .98), (4, 4, 2)); DUSK_ = ((1.12, .90, .72), (10, 4, 0)); COOL = ((.97, 1.01, 1.04), (2, 4, 6)); WARM = ((1.08, 1.0, .90), (6, 4, 0))
@lru_cache(40)
def shot(n, i, mode=SUNNY):
    a = A(K0(n, i)); hz = a.get("hz"); im = px_tone.sky(max(150, int(hz[1]) + 30) if hz else 430, 5, drift=i * (1.5 if hz else 0)).convert("RGB"); c = PP.seq(D, n, have(n, i)); im.paste(c, (0, 0), c)
    a = np.asarray(im).astype(float) * np.array(mode[0]) + np.array(mode[1]); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def air(im, t, c=(K[5], CREAM[1], S[1]), n=20): return L.dust(im, t, n, 5, 200, 620, -12, c)
def twinkle(im, x, y, u, r=15):
    """열쇠 끝 네 갈래 별빛(u 0~1)"""
    if not 0 < u < 1: return im
    d = ImageDraw.Draw(im); q = int(r * math.sin(math.pi * u)); x, y = int(x), int(y)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        for j in range(q + 1): w = 1 if j < q * .5 else 0; X, Y = x + dx * j, y + dy * j; d.rectangle([X - w * abs(dy), Y - w * abs(dx), X + w * abs(dy), Y + w * abs(dx)], fill=CREAM[2] if j < q * .7 else GOLD[2])
    return im
def sweat(im, p, t, n=3, s=1):
    """머리 옆으로 튀는 땀방울"""
    d = ImageDraw.Draw(im)
    for k in range(n):
        u = (t * 1.5 + k / n) % 1; x = p[0] + s * (58 + 26 * u + 5 * k); y = p[1] - 34 + 12 * k + 46 * u * u - 18 * u; d.ellipse([x - 3, y - 4, x + 3, y + 4], fill=(112, 186, 226), outline=INK); d.point((x - 1, y - 2), fill=(240, 250, 250))
    return im
def rays(im, x, y, t, c=(255, 236, 150), r0=40, r1=230, k=.5):
    a = np.arctan2(YS - y, XS - x) / math.tau * 16 + t * .35; R = np.hypot(XS - x, YS - y); m = (np.abs(a % 1 - .5) < .20) & (R > r0) & (R < r1) & (BT < k * (1 - (R - r0) / (r1 - r0))); return L.put(im, c, m)
def s1(t):
    i = ix("a", t); im = shot("a", i).copy(); a = A(K0("a", i)); k = a["key"]
    if i >= 4: im = twinkle(im, k[0] + 6, k[1] + 4, ((t - at("a", 4)) % .9) / .45, 17)
    if 5 <= i < 9: im = L.streaks(im, a["head"][0], a["head"][1], 90, 180, 18, 104, 168, int(t * 15))
    return air(sweat(im, a["head"], t, 3, 1) if i > 9 else im, t)
def s2(t): return air(shot("b", ix("b", t), COOL).copy(), t, n=34)
def s3(t):
    i = ix("c", t); a = A(K0("c", i)); return air(sweat(shot("c", i, WARM).copy(), a["head"], t, 2, 1 if math.sin(math.tau * i / 21) < 0 else -1), t)
def s4(t):
    i = ix("d", t); im = shot("d", i, COOL).copy(); p = A(K0("d", i))["ph"]
    if i % 10 < 7:
        for k in (0, .33, .66): u = ((t * 1.7 + k) % 1); R = np.hypot(XS - p[0], (YS - p[1]) * 1.25); im = L.put(im, (255, 226, 116), (abs(R - 46 - 62 * u) < 2.4) & (BT < .95 * (1 - u)))
    return air(im, t)
def s5(t):
    i = ix("e", t); im = shot("e", i, WARM).copy(); a = A(K0("e", i)); f = a["ft"]
    for k in range(7): u = (t * 2.2 + k / 7) % 1; im = L.put(im, ((214, 196, 156), (236, 224, 190))[k % 2], (np.hypot(XS - f[0] - (k - 3) * 15 * (1 + u), (YS - f[1] - 4 + 16 * u) * 1.3) < 5 + 11 * u) & (BT < .75 * (1 - u)))
    return sweat(air(im, t), a["head"], t, 3, 1)
def s6(t):
    i = ix("f", t); im = shot("f", i).copy(); a = A(K0("f", i)); k = a["key"]
    if i >= 9:
        h = np.hypot(XS - a["head"][0], YS - a["head"][1]) > 62; g = rays(im.copy(), k[0], k[1], t, k=.42 * min(1, (i - 8) / 4)); e = np.asarray(im).copy(); q = np.asarray(g); bright = h & (YS < a["head"][1] + 70); e[bright] = q[bright]; im = twinkle(Image.fromarray(e), k[0], k[1], ((t - at("f", 10)) % .8) / .45, 18)
    return air(im, t)
def s7(t):
    i = ix("g", t); im = shot("g", i).copy(); a = A(K0("g", i))
    if i < 13: im = sweat(im, a["hb"], t, 2, 1)
    if i >= 20: im = twinkle(im, *a["k2"][:2], ((t - at("g", 20)) % .85) / .45, 18)
    if 24 <= i < 28: im = L.streaks(im, a["k2"][0], a["k2"][1], 90, 180, 16, 60, 120, int(t * 15))
    return air(im, t)
def s8(t):
    i = ix("h", t); im = shot("h", i, WARM).copy(); a = A(K0("h", i)); q = .9; im = twinkle(im, *a["k0"][:2], (t % q) / .45, 14); return air(twinkle(im, *a["k1"][:2], ((t + .45) % q) / .45, 14), t)
def s9(t):
    i = ix("i", t); im = shot("i", i).copy(); a = A(K0("i", i))
    if i >= 32 and "rem" in a: im = twinkle(im, a["rem"][0] + 12, a["rem"][1] - 16, ((t - at("i", 32)) % .9) / .45, 18)
    if 31 <= i < 35 and "rem" in a: im = L.streaks(im, a["rem"][0], a["rem"][1], 90, 180, 20, 58, 128, int(t * 15))
    return air(im, t)
def s10(t):
    i = ix("j", t); im = shot("j", i, DUSK_).copy(); a = A(K0("j", i))
    if 35 <= i < 39: im = L.streaks(im, a["head"][0], a["head"][1], 90, 180, 18, 104, 168, int(t * 15))
    if i >= 36: im = twinkle(im, a["rem"][0], a["rem"][1] - 30, ((t - at("j", 36)) % .9) / .45, 14)
    return air(sweat(im, a["head"], t, 3, 1) if i > 40 else im, t, ((255, 220, 150), (250, 190, 110), CREAM[1]))
# ---------------- 글자(고정층) ----------------
def card(h, t, no, t0, small, large, c=INK):
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
def two(h, t, hot=-1, t0=-9, y=444, st=("", "")): V.badge(h, 82, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="전화"); V.badge(h, 226, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="복귀")
REAL = "경험담을 바탕으로 각색"
def o1(h, t): V.ask(h, t, -1, "휴가 나왔는데", "무기고 열쇠가?"); px.tag(h, (20, 448), REAL)
def o2(h, t): card(h, t, 1, T1 + .05, "같은 시각 부대는", "발칵 뒤집혔다", RD)
def o3(h, t): V.ask(h, t, T2, "여러분이라면", "1? 2?"); V.timer(h, t, T2 + .9, T3 - .1); two(h, t, V.turn(t, T2 + .4, 2, .8), T2 + .15)
def o4(h, t): card(h, t, 2, T3 + .05, "1번 전화!", "그런데 안 받는다", RD) if t < T3 + 1.5 else card(h, t, 2, T3 + 1.5, "열쇠 찾느라", "전화기를 묻었다", RD)
def o5(h, t): card(h, t, 3, T4 + .05, "그럼 2번!", "휴가를 거꾸로", GR)
KY = at("f", 10)
def o6(h, t): card(h, t, 4, KY, "찾았습니다!", "제 주머니에서…", RD) if t >= KY else card(h, t, 4, T5 + .05, "헉헉…", "잠깐만요!", NV)
K2 = at("g", 20)
def o7(h, t): card(h, t, 5, K2, "어?", "열쇠가 또 있다", RD) if t >= K2 else card(h, t, 5, T6 + .05, "제일 열심히", "같이 찾던 사람", GR)
def o8(h, t): card(h, t, 6, T7 + .05, "둘 다 주머니에", "둘 다 몰랐다", RD)
RM = at("i", 31)
def o9(h, t):
    card(h, t, 8, RM, "두 달 전 사라진", "리모컨도 나왔다", RD) if t >= RM else card(h, t, 7, T8 + .05, "설마 나도?", "주머니 총조사", GR)
    px.tag(h, (20, 448), "웃픈 군대 이야기는 프로필에" if t >= RM + .7 else REAL)
RJ = at("j", 35)
def o10(h, t): V.ask(h, t, RJ - .25, "내 주머니에서 나온", "황당한 물건은?") if t >= RJ - .25 else card(h, t, 9, TQ + .05, "다시 휴가!", "이번엔 완벽…", GR)
z_ = lambda a, b, k=.03, y=335: (lambda t: (180, y, 1.0 + k * in_out(seg(t, a, b))))
S_, O_ = (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10), (o1, o2, o3, o4, o5, o6, o7, o8, o9, o10)
ep.scenes = [(LAST[k], S_[k], z_(LAST[k], LAST[k + 1]), O_[k]) for k in range(10)]
ep.shakes = [(at("a", 5), 3), (T1 + .05, 2), (KY, 2), (K2 + .3, 3), (RM, 3), (RJ, 3)]
def many(a, b, d, q, s): return [(a + d * k, q[k % len(q)]) for k in range(int((b - a) / d))]
SFX = [(0, "whoosh_rise"), (.18, "clank"), (at("a", 5), "hit_crunch"), (.95, "blip_soft")] + many(1.3, 3.0, .4, ("tick", "blip_soft"), 0) + [(T1, "whoosh_soft"), (T1 + .08, "alarm_2tone")] + many(T1 + .6, T2 - .1, .36, ("whoosh_soft", "clank", "pop_low", "blip_soft"), 0) + [(T2, "whoosh_soft"), (T2 + .15, "pop_8bit"), (T2 + .29, "pop_8bit")] + many(T2 + .9, T3 - .1, .4, ("tick", "blip_soft"), 0) + [(T3, "whoosh_soft"), (T3 + .15, "radar_ping"), (T3 + .95, "radar_ping"), (T3 + 1.5, "pop_low"), (T3 + 1.75, "radar_ping"), (T3 + 2.5, "buzz_down"), (T3 + .55, "blip_soft"), (T3 + 2.15, "clank")] + [(T4, "whoosh_rise"), (T4 + .1, "pop_low")] + many(T4 + .35, T5 - .1, .31, ("tick", "clank"), 0) + [(T5, "hit_crunch"), (T5 + .35, "whoosh_soft"), (KY, "coin_get"), (KY + .4, "fanfare_short"), (KY + 1.2, "blip_soft"), (KY + 1.6, "buzz_down"),
    (T6, "whoosh_soft"), (T6 + .1, "pop_low"), (T6 + .5, "blip_soft"), (T6 + .9, "tick"), (T6 + 1.2, "whoosh_soft"), (K2, "clank"), (K2 + .35, "hit_crunch"), (K2 + .8, "blip_soft"), (K2 + 1.2, "tick"), (K2 + 1.6, "blip_soft"), (K2 + 2.0, "tick"), (T7, "whoosh_soft"), (T7 + .1, "coin_get")] + [(at("h", k), "pop_8bit") for k in (12, 15, 18)] + [(T7 + .6, "clank"), (T7 + 1.9, "buzz_down"), (T7 + 2.5, "blip_soft"), (T8, "whoosh_soft"), (T8 + .06, "pop_low")] + [(at("i", k + 4), ("clank", "pop_8bit")[k % 2]) for k in (2, 5, 8, 11, 14, 16, 18)] + [(RM - .35, "whoosh_rise"), (RM, "hit_crunch"), (RM + .3, "coin_get"), (RM + .8, "blip"), (RM + 1.2, "blip_soft"),
    (TQ, "whoosh_soft"), (TQ + .1, "jingle_up"), (TQ + 1.1, "tick"), (TQ + 1.4, "tick"), (at("j", 21), "buzz_down"), (at("j", 29), "whoosh_rise"), (RJ, "hit_crunch")] + many(RJ + .5, T - .5, .42, ("blip_soft", "tick"), 0) + [(T - .35, "whoosh_rise")]; SFX.sort()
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
