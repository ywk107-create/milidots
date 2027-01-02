"""MD175 곰이랑 한 텐트를 쓴다고? (황당한 실화, 픽셀 v3, 35.6초 논쟁형). 3D는 mil/assets_px_wojtek.py → px3/MD175
흐름: 한 이불 속 곰 → 1942년 새끼 곰과 우유 → 쑥쑥 자라 약 250kg → 밤마다 텐트로 → 샤워 금지 → 레슬링 → 포탄 상자? 증언은 엇갈린다 → 1947년 동물원 → 옆자리에 곰이 온다면?
지킬 것: 술·담배·계급·전투 장면 없음. 목격담은 단정하지 않는다. 야생 곰은 위험하다고 적는다. 국기·부대 표지 없음.
사용: python -X utf8 mil/px_md175.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD175)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_night as N                                  # 밤 장면
from px_kit3 import *
import px_ppl as PP; from px_food import FM; from px_wild_mat import WM, WOJ; PP.PM.update(FM); PP.PM.update(WM); PP.PM.update(WOJ); PP.setup()
import px_vote as V
px.SAFE = True
import px_tone; px_tone.plate()                         # 낮·등불·밤이 섞여 day()는 부르지 않는다
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 35.6; BGM = "march"
ep = Ep(ID, T, D, colors=60); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps)))                                   # 한 번만 재생하는 장 번호
RD, NV, GR = L.RED, (46, 92, 150), (30, 116, 92)
T1, T2, T3, T4, T4b, T5, T6, T7, TQ = 3.3, 6.9, 10.5, 14.6, 17.3, 18.8, 22.5, 26.6, 31.1
ia = lambda t: fr(t, 0, 40, 12.2)
ib = lambda t: fr(t, T1, 44, 12.3)
ic = lambda t: fr(t, T2, 44, 12.3)
id_ = lambda t: fr(t, T3, 50, 12.3)
ie = lambda t: fr(t, T4, 50, 12)
if_ = lambda t: fr(t, T5, 46, 12.5)
ig = lambda t: fr(t, T6, 50, 12.3)
ih = lambda t: fr(t, T7, 54, 12.1)
ii = lambda t: fr(t, TQ, 52, 11.7)
LAMP_, DUSK_ = ((1.06, .93, .78), (2, 0, 2)), ((1.08, .97, .84), (6, 2, 0))                              # 등불 켠 텐트 · 저녁볕
@lru_cache(40)
def shot(n, i, mode=None):
    """3D 한 장. 낮은 구름 하늘을 깔고, mode=(곱, 더하기)로 빛깔을 물들인다"""
    a = A(K0(n, i)); hz = a.get("hz"); im = px_tone.sky(max(120, int(hz[1]) + 30), 5).convert("RGB") if hz else Image.new("RGB", (W, H), (60, 58, 40)); c = PP.seq(D, n, have(n, i)); im.paste(c, (0, 0), c)
    if mode: a = np.asarray(im).astype(float) * np.array(mode[0]) + np.array(mode[1]); im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    return im
@lru_cache(40)
def night(n, i):
    mo = A(K0(n, i)).get("moon"); m = (int(mo[0]), int(mo[1]), 20) if mo and -40 < mo[0] < 400 and 0 < mo[1] < 640 else None; im = N.sky(m).convert("RGB"); c = PP.seq(D, n, have(n, i)); q = (np.asarray(c.convert("RGB")).astype(float) * np.array((.86, .86, 1.02)) + np.array((4, 8, 22))).clip(0, 255).astype(np.uint8); im.paste(Image.fromarray(q), (0, 0), c); return im      # 곰 털빛이 살게 낮 색에 달빛을 물들인다
def glow(im, x, y, r, c=(96, 62, 8), k=.55):
    """등불 번짐: 도트 무늬로만 밝힌다"""
    m = np.clip(1 - np.hypot(XS - x, YS - y) / r, 0, 1) * k > BT; a = np.asarray(im).astype(float); a[m] = a[m] * .84 + np.array(c); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def air(im, t, c=(K[5], CREAM[1], S[1])): return L.dust(im, t, 24, 5, 200, 620, -12, c)
def tent(n, i, t):
    im = shot(n, i, LAMP_).copy(); x, y = A(K0(n, i))["lamp"][:2]; f = 1 + .04 * math.sin(t * 9); im = glow(glow(im, x, y, 120 * f, (70, 46, 6), .5), x, y, 34, (110, 84, 20), .9); return air(im, t)
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")

def zzz(im, t, x, y):
    d = ImageDraw.Draw(im)
    for k in range(3):
        u = (t * .55 + k / 3) % 1; r = 3 + int(5 * u); a, b = int(x + 26 * u + 5 * math.sin(6 * u + k)), int(y - 52 * u)
        for o, c in ((1, INK), (0, (250, 244, 220))): d.line([(a - r + o, b - r + o), (a + r + o, b - r + o), (a - r + o, b + r + o), (a + r + o, b + r + o)], fill=c, width=2)
    return im
def heart(d, x, y, r, c):
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            u, v = dx / r * 1.25, -dy / r * 1.25
            if (u * u + v * v - 1) ** 3 - u * u * v ** 3 <= 0: d.point((x + dx, y + dy), fill=c)
def hearts(im, t, x, y, n=3):
    d = ImageDraw.Draw(im)
    for k in range(n): u = (t * .6 + k / n) % 1; a, b, r = int(x + 20 * math.sin(4 * u + 2 * k)), int(y - 60 * u), 5 + int(3 * math.sin(math.pi * u)); heart(d, a + 1, b + 1, r + 1, INK); heart(d, a, b, r, (226, 72, 74))
    return im
def s1(t): i = ia(t); im = tent("a", i, t); n = A(K0("a", i))["nose"]; return zzz(im, t, n[0] - 6, n[1] - 34)
def s2(t):
    i = ib(t); im = shot("b", i).copy(); b = A(K0("b", i))["bear"]; return air(hearts(im, t, b[0] - 14, b[1] - 62) if i > 20 else im, t)
def s3(t): return air(shot("c", ic(t)).copy(), t)
def s4(t): return L.dust(night("d", id_(t)).copy(), t, 24, 5, 220, 620, -14, ((150, 210, 130), (196, 224, 170), S[1]))
def s5(t): return air(shot("e", ie(t)).copy(), t, ((232, 250, 255), (180, 224, 240), S[1]))
def s6(t): return air(shot("f", if_(t)).copy(), t)
def s7(t): return air(shot("g", ig(t), DUSK_).copy(), t)
HM = T7 + 22 / 12.1
def s8(t):
    im = shot("h", ih(t), DUSK_).copy(); b = A(K0("h", ih(t)))["bear"]; return air(hearts(im, t, b[0] - 10, b[1] - 74, 2) if t > HM + .5 else im, t)
def s9(t): return tent("i", ii(t), t)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=444): V.badge(h, 80, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="잔다"); V.badge(h, 226, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="못 잔다")
def o1(h, t): V.ask(h, t, -1, "곰이랑 한 텐트를", "쓴다고?")
MK = T1 + 18 / 12.3
def o2(h, t): card(h, t, 1, MK, "우유 꿀꺽꿀꺽", "군인들이 키웠다", GR) if t >= MK else card(h, t, 1, T1 + .05, "엄마 잃은", "새끼 곰이었다", NV)
KG = [(0, 0), (9, 60), (18, 140), (27, 250)]
def o3(h, t):
    card(h, t, 2, T2 + .05, "쑥쑥 자라더니", "이만큼?!", RD); i = (t - T2) * 12.3
    if i >= 27: title(h, 118, 436, "~250kg", GOLD[2], 2)
def o4(h, t):
    if t < T3 + 32 / 12.3: card(h, t, 3, T3 + .05, "밤마다 텐트로", "낑낑…", NV)
    else: card(h, t, 3, T3 + 32 / 12.3, "침대 옆은", "내 자리!", GR)
def o5(h, t):
    if t < T4b: card(h, t, 4, T4 + .05, "샤워가 너무 좋아", "안 나간다", NV)
    else: card(h, t, 5, T4b, "물이 모자라", "출입 금지!", RD)
LF = T5 + 18 / 12.5
def o6(h, t):
    if t < LF: card(h, t, 6, T5 + .05, "곰의 취미는", "레슬링", RD)
    else: card(h, t, 6, LF, "안 다치게", "살살 들기", GR)
    t > T5 + .6 and px.tag(h, (20, 448), "실제 야생 곰은 위험!")
WD = T6 + 2.1
def o7(h, t):
    if t < WD: card(h, t, 7, T6 + .05, "소문난 이야기", "포탄 상자를 날랐다?", RD)
    else: card(h, t, 7, WD, "그런데", "증언은 엇갈린다", NV); px.tag(h, (20, 448), "날랐다"); t > WD + .4 and px.tag(h, (160, 448), "빈 상자였다")
def o8(h, t):
    if t < HM: card(h, t, 8, T7 + .05, "1947년", "에든버러 동물원으로", NV)
    else: card(h, t, 8, HM, "폴란드 말이 들리면", "벌떡!", GR); t > HM + .9 and px.tag(h, (20, 448), "뭉클한 이야기는 프로필에")
def o9(h, t): V.ask(h, t, TQ, "내 옆자리에", "곰이 온다면?"); two(h, t, V.turn(t, TQ + .5, 2, .36), TQ + .2)
z_ = lambda a, b, k=.03, y=335: (lambda t: (180, y, 1.0 + k * in_out(seg(t, a, b))))
ep.scenes = [(0, s1, z_(0, T1), o1), (T1, s2, z_(T1, T2), o2), (T2, s3, z_(T2, T3, .02), o3), (T3, s4, z_(T3, T4, .04), o4), (T4, s5, z_(T4, T5), o5), (T5, s6, z_(T5, T6), o6), (T6, s7, z_(T6, T7), o7), (T7, s8, z_(T7, TQ, .04), o8), (TQ, s9, z_(TQ, T), o9)]
ep.shakes = [(8 / 12.2, 3), (T2 + 13 / 12.3, 1), (T2 + 22 / 12.3, 2), (T2 + 31 / 12.3, 3), (T3 + 33 / 12.3, 2), (LF + .1, 2)]
SFX = [(0, "whoosh_rise"), (.3, "buzz_down"), (8 / 12.2, "hit_crunch"), (1.1, "blip_soft"), (1.5, "buzz_down"), (1.95, "whoosh_soft"), (2.4, "pop_low"), (2.8, "buzz_down"), (T1, "whoosh_soft"), (T1 + .1, "pop_low"), (T1 + .5, "blip_soft"), (T1 + .9, "pop_8bit"), (T1 + 1.15, "whoosh_rise"), (MK, "pop_low")] + [(MK + .25 + .30 * k, "blip" if k % 2 else "pop_8bit") for k in range(6)] + [
    (T2, "whoosh_soft"), (T2 + .1, "pop_low"), (T2 + .4, "tick")] + [(T2 + a / 12.3, "whoosh_rise") for a in (9, 18, 27)] + [(T2 + (a + 4) / 12.3, "clank") for a in (9, 18)] + [(T2 + 31 / 12.3, "hit_crunch"), (T2 + 2.75, "coin_get"), (T2 + 3.2, "blip_soft"),
    (T3, "whoosh_soft"), (T3 + .1, "pop_low"), (T3 + .6, "buzz_down")] + [(T3 + .95 + .24 * k, "tick" if k % 2 else "blip_soft") for k in range(6)] + [(T3 + 32 / 12.3, "pop_low"), (T3 + 33 / 12.3, "hit_crunch"), (T3 + 3.2, "whoosh_soft"), (T3 + 3.6, "buzz_down"), (T4, "whoosh_rise"), (T4 + .1, "pop_low")] + [(T4 + .5 + .3 * k, "pop_8bit" if k % 2 else "blip_soft") for k in range(7)] + [
    (T4b, "alarm_2tone"), (T4b + .05, "pop_low"), (T4b + .6, "tick"), (T4b + .95, "buzz_down"), (T5, "whoosh_soft"), (T5 + .1, "pop_low"), (T5 + .5, "clank"), (T5 + .9, "whoosh_soft"), (T5 + 1.2, "clank"), (LF, "pop_low"), (LF + .1, "whoosh_rise"), (LF + .5, "coin_get")] + [(LF + .9 + .3 * k, "blip_soft") for k in range(4)] + [
    (T6, "whoosh_soft"), (T6 + .1, "pop_low")] + [(T6 + (7 + 7 * k) / 12.3, "clank") for k in range(4)] + [(WD, "pop_low"), (WD + .05, "blip"), (WD + .4, "pop_8bit"), (WD + .9, "clank"), (WD + 1.4, "blip_soft"), (T7, "whoosh_soft"), (T7 + .1, "pop_low"), (T7 + .6, "blip_soft"), (T7 + .95, "blip"), (T7 + 1.25, "blip"), (T7 + 1.5, "blip_soft"), (HM, "whoosh_rise"), (HM + .05, "pop_low"), (HM + .5, "jingle_up"), (HM + .95, "coin_get"), (HM + 1.5, "blip_soft"), (HM + 2.0, "blip_soft"),
    (TQ, "whoosh_soft"), (TQ + .2, "pop_8bit"), (TQ + .34, "pop_8bit")] + [(TQ + .6 + .36 * k, "blip_soft") for k in range(10)] + [(T - .35, "whoosh_rise")]; SFX.sort()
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
