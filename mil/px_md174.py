"""MD174 초소에서 귀신을 봤다고? (군대 공감 원리, 픽셀 v3, 36.9초 논쟁형). 3D는 mil/assets_px_ghost.py → px3/MD174
흐름: 돌아보면 숨는 흰 것 → 수풀 속 두 눈(1 귀신 2 고라니) → 똑바로 보면 사라진다 → 눈 한가운데엔 밤눈 세포가 없다 → 무작위 벽에서 얼굴 찾기 → 없다, 그런데 34% → 비명! → 고라니 → 그럼 뒤에 저건? → 그날 본 건?
지킬 것: 귀신이 있다·없다를 정하지 않는다. 34%는 '절반에 얼굴이 있다'고 들은 사람들의 응답 비율임을 밝힌다. 경찰 이야기는 '추정'. 부대·초소 위치, 근무 절차, 무기는 나오지 않는다.
사용: python -X utf8 mil/px_md174.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD174)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_night as N                                  # 달빛 밤. 밝은 톤 day()는 부르지 않는다
from px_kit3 import *
import px_ppl as PP; from px_food import FM; from px_wild_mat import WM; PP.PM.update(FM); PP.PM.update(WM); PP.setup()
import px_vote as V
px.SAFE = True
import px_tone; px_tone.plate()
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 36.9; BGM = "briefing"
ep = Ep(ID, T, D, colors=60); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps)))                                   # 한 번만 재생하는 장 번호
RD, NV, GR = L.RED, (46, 92, 150), (30, 116, 92)
T1, T2, T3, T4, T5, T5b, T6, T7, T7b, T8, TQ = 3.3, 6.8, 10.6, 14.7, 18.5, 20.4, 22.9, 25.3, 27.2, 29.1, 32.7
ia = lambda t: fr(t, 0, 40, 12.2)
ib = lambda t: fr(t, T1, 42, 12.1)
ic = lambda t: fr(t, T2, 46, 12.2)
id_ = lambda t: fr(t, T3, 50, 12.3)
ie = lambda t: fr(t, T4, 46, 12.2)
if_ = lambda t: fr(t, T5, 54, 12.4)
ig = lambda t: fr(t, T6, 30, 12.6)
ih = lambda t: fr(t, T7, 46, 12.2)
ii = lambda t: fr(t, T8, 44, 12.3)
ij = lambda t: fr(t, TQ, 52, 12.5)
@lru_cache(40)
def night(n, i):
    mo = A(K0(n, i)).get("moon"); m = (int(mo[0]), int(mo[1]), 20) if mo and -40 < mo[0] < 400 and 0 < mo[1] < 640 else None; return N.scene(D, K0(n, i), moon=m, soft=True).convert("RGB")
def glow(im, x, y, r, c=(96, 62, 8), k=.55):
    """등불 번짐: 도트 무늬로만 밝힌다"""
    m = np.clip(1 - np.hypot(XS - x, YS - y) / r, 0, 1) * k > BT; a = np.asarray(im).astype(float); a[m] = a[m] * .84 + np.array(c); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def out_(n, i, t, lamp=False, torch=0):
    """밤 장면 + 등불·손전등 빛 + 떠다니는 반딧불 먼지"""
    im = night(n, i).copy(); a = A(K0(n, i))
    if lamp and "lamp" in a: x, y = a["lamp"][:2]; im = glow(glow(im, x, y, 92 + 4 * math.sin(t * 9)), x, y, 34, (110, 84, 20), .9)
    if torch and "tor" in a: im = glow(im, *a["tor"][:2], torch, (90, 84, 44), .7)
    return L.dust(im, t, 24, 5, 220, 620, -14, ((150, 210, 130), (196, 224, 170), S[1]))
@lru_cache(40)
def dayl(n, i, bg): im = Image.new("RGB", (W, H), bg); c = PP.seq(D, n, have(n, i)); im.paste(c, (0, 0), c); return im
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
def s1(t): return out_("a", ia(t), t, True, 26)
def s2(t):
    i = ib(t); im = night("b", i).copy(); a = A(K0("b", i)); x, y = a["tor"][:2]; gx, gy = a["hid"][:2]; w = 62 + 5 * math.sin(t * 13)
    im = N.beam(im, [(x - 34, y - 44), (x - 24, y - 34), (gx + w, gy + 58), (gx - w, gy - 40)], .30)
    if a["bl"] is not None and abs(i - 27) >= 1.5:
        for k in "01":
            p = a[f"y{k}"]; u, v = int(p[0]), int(p[1]); im = glow(im, u, v, 17, (70, 92, 30), .6); d = ImageDraw.Draw(im); d.ellipse([u - 5, v - 5, u + 5, v + 5], fill=(190, 226, 120), outline=(70, 110, 60)); d.ellipse([u - 3, v - 3, u + 2, v + 2], fill=(246, 252, 206))
    return L.dust(im, t, 24, 5, 220, 620, -14, ((150, 210, 130), (196, 224, 170), S[1]))
GZ = [(0, 0), (4, 1), (15, 1), (19, 0), (28, 0), (32, 1), (40, 1), (43, 0), (50, 0)]                    # 1=똑바로 봄(3D의 LOOK과 같다)
def gaze(i):
    for (a, u), (b, v) in zip(GZ, GZ[1:]):
        if a <= i <= b: return u + (v - u) * (i - a) / (b - a)
    return 0
@lru_cache(40)
def ghl(i): return N.tone(D, K0("cg", i), soft=True)
def s3(t):
    """흰 것만 도트로 스르르 사라졌다 나타난다"""
    i = ic(t); im = night("c", i).copy(); q = np.asarray(ghl(i)); f = (t - T2) * 12.2; g = gaze(max(0, min(49, f - 1.5))); a = np.asarray(im).copy()
    lx, ly = A(K0("cg", i))["gh"][:2]; m = (q[..., 3] > 0) & ((1 - g) * 1.05 > BT + .02) & (np.hypot((XS - lx) / 120, (YS - ly - 60) / 210) < 1); d = np.asarray(Image.open(f"{D}/{K0('c', i)}_alb.png").convert("RGB")); a[m] = q[..., :3][m]
    return L.dust(Image.fromarray(a), t, 24, 5, 220, 620, -14, ((150, 210, 130), (196, 224, 170), S[1]))
def s4(t): return L.dust(dayl("d", id_(t), (40, 16, 30)).copy(), t, 26, 5, 120, 620, -10, ((232, 255, 236), (160, 246, 200), (140, 62, 72)))
def s5(t): return L.dust(dayl("e", ie(t), (16, 20, 32)).copy(), t, 20, 5, 120, 620, -12, (K[5], CREAM[1], S[1]))
def s6(t): return L.dust(dayl("f", if_(t), (26, 34, 74)).copy(), t, 20, 5, 120, 620, -12, (K[5], CREAM[1], S[1]))
def s7(t):
    im = out_("g", ig(t), t, True); u = t - T6 - 4 / 12.6
    return L.streaks(im, 30, 420, -20, 90, 16, 40, 130, int(t * 15)) if 0 < u < .6 else im
def s8(t):
    i = ih(t); im = out_("h", i, t); m = A(K0("h", i))["mouth"]
    return L.streaks(im, m[0], m[1], 90, 180, 18, 74, 128, int(t * 15)) if 2 < i < 20 else im
def s9(t): return out_("i", ii(t), t)
def s10(t): return out_("j", ij(t), t)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=444): V.badge(h, 82, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="진짜 귀신"); V.badge(h, 232, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="고라니")
def o1(h, t): V.ask(h, t, -1, "초소에서", "귀신을 봤다고?")
def o2(h, t): card(h, t, 1, T1 + .05, "부스럭… 저 두 눈", "정체가 뭘까?", RD); two(h, t, V.turn(t, T1 + 1.1, 2, .34), T1 + .7); t > T1 + 1.2 and V.timer(h, t, T1 + 1.2, T2 - .15)
CB_ = T2 + 16 / 12.2
def o3(h, t):
    if t < CB_: card(h, t, 2, T2 + .05, "똑바로 보면", "사라진다?!", RD)
    else: card(h, t, 2, CB_, "비껴 보면", "다시 나타난다!", GR)
SD = T3 + 22 / 12.3
def o4(h, t):
    i = id_(t); a = A(K0("d", i))
    if t < SD: card(h, t, 3, T3 + .05, "눈 한가운데는", "낮 담당만 있다", RD); t > T3 + .8 and tag(h, ep.at(t, *a["ctr"][:2]), (24, 440), "낮 담당 세포")
    else: card(h, t, 4, SD, "옆으로 비키면", "밤눈 세포가 번쩍", GR); t > SD + .7 and tag(h, ep.at(t, *a["spot"][:2]), (150, 440), "밤눈 담당 세포")
def o5(h, t): V.ask(h, t, T4 + .05, "여기", "얼굴이 보이나?"); t > T4 + .9 and V.timer(h, t, T4 + .9, T5 - .15)
def o6(h, t):
    if t < T5b: card(h, t, 5, T5 + .05, "정답은", "아무것도 없다", RD); return
    card(h, t, 6, T5b, "얼굴이 있다고 들으면", "100장 중 34장꼴", NV); px.tag(h, (20, 448), "절반엔 얼굴이 있다고 들은 실험")
def o7(h, t):
    card(h, t, 7, T6 + .05, "그때 숲에서", "사람 비명?!", RD); u = t - T6 - 4 / 12.6
    if u > 0: x = 92 + int(3 * math.sin(t * 50)); title(h, x, 440, "끼아아악!", GOLD[2], 1); px.en_out(h, x, 465, "끼아아악!")
def o8(h, t):
    if t < T7b: card(h, t, 8, T7 + .05, "비명의 범인은", "고라니였다!", GR)
    else: card(h, t, 8, T7b, "비명 신고에 출동한", "경찰의 추정도", NV); t > T7b + .3 and px.tag(h, (20, 448), "소름 돋는 원리는 프로필에")
BH = T8 + 21 / 12.3
def o9(h, t):
    if t < BH: card(h, t, 9, T8 + .05, "휴…", "고라니였네", GR)
    else: card(h, t, 10, BH, "그런데 잠깐", "뒤에 저건 누구?", RD)
def o10(h, t): V.ask(h, t, TQ, "그날 밤", "내가 본 건?"); two(h, t, V.turn(t, TQ + .5, 2, .36), TQ + .2)
z_ = lambda a, b, k=.03, y=335: (lambda t: (180, y, 1.0 + k * in_out(seg(t, a, b))))
ep.scenes = [(0, s1, z_(0, T1), o1), (T1, s2, z_(T1, T2, .04), o2), (T2, s3, z_(T2, T3), o3), (T3, s4, z_(T3, T4), o4), (T4, s5, z_(T4, T5, .05), o5), (T5, s6, z_(T5, T6, .02), o6), (T6, s7, z_(T6, T6 + .6, .05), o7), (T7, s8, z_(T7, T7b, .03), o8), (T8, s9, z_(T8, TQ, .04), o9), (TQ, s10, z_(TQ, T), o10)]
ep.shakes = [(33 / 12.2, 2), (T6 + 4 / 12.6, 3), (T7 + .15, 2), (T8 + 28 / 12.3, 2)]
c_ = lambda i: T2 + i / 12.2
SFX = [(0, "whoosh_rise"), (.25, "blip_soft"), (.65, "tick"), (11 / 12.2, "whoosh_soft"), (15 / 12.2, "pop_low"), (1.6, "blip_soft"), (24 / 12.2, "whoosh_soft"), (28 / 12.2, "whoosh_rise"), (33 / 12.2, "alarm_2tone"), (T1, "whoosh_soft"), (T1 + .1, "pop_low"), (T1 + .4, "clank"), (T1 + .75, "pop_8bit"), (T1 + .9, "pop_8bit")] + V.think(T1 + 1.2, T2 - .15) + [
    (T2, "whoosh_soft"), (c_(4), "blip_soft"), (c_(6), "buzz_down"), (c_(11), "tick"), (c_(16), "pop_low"), (c_(17), "whoosh_rise"), (c_(22), "blip_soft"), (c_(27), "tick"), (c_(32), "buzz_down"), (c_(37), "tick"), (c_(41), "whoosh_rise"),
    (T3, "whoosh_rise"), (T3 + .1, "pop_low"), (T3 + .6, "zap"), (T3 + 1.1, "blip_soft"), (T3 + 1.45, "buzz_down"), (SD, "pop_low"), (SD + .25, "coin_get")] + [(SD + .55 + .3 * k, "pop_8bit" if k % 2 else "blip") for k in range(5)] + [
    (T4, "whoosh_soft"), (T4 + .1, "pop_low"), (T4 + .4, "tick"), (T4 + .6, "tick")] + V.think(T4 + .9, T5 - .15) + [(T5, "whoosh_soft"), (T5 + .08, "buzz_down"), (T5 + .7, "blip_soft")] + [(T5 + (14 + 2.34 * k) / 12.4, "pop_8bit" if k % 3 == 0 else "tick") for k in range(12)] + [(T5b, "pop_low"),
    (T6, "whoosh_soft"), (T6 + 4 / 12.6, "alarm_2tone"), (T6 + 4 / 12.6 + .03, "hit_crunch"), (T6 + .7, "whoosh_rise"), (T6 + 1.25, "buzz_down"), (T6 + 1.8, "pop_low"), (T7, "whoosh_soft"), (T7 + .12, "alarm_2tone"), (T7 + .75, "buzz_down"), (T7 + 1.3, "blip_soft"), (T7b, "pop_low"), (T7b + .35, "coin_get"), (T7b + .9, "blip_soft"), (T7b + 1.4, "tick"),
    (T8, "whoosh_soft"), (T8 + .2, "buzz_down"), (T8 + .8, "blip_soft"), (T8 + 1.2, "tick"), (BH, "pop_low"), (BH + .25, "whoosh_rise"), (T8 + 28 / 12.3, "zap"), (T8 + 2.8, "tick"), (T8 + 3.1, "tick"), (TQ, "whoosh_soft"), (TQ + .2, "pop_8bit"), (TQ + .34, "pop_8bit")] + [(TQ + .6 + .36 * k, "blip_soft") for k in range(9)] + [(T - .35, "whoosh_rise")]; SFX.sort()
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
