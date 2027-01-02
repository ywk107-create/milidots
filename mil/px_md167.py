"""MD167 콜라 회사가 군함을 샀다? (비교·랭킹, 픽셀 v3 밝은 톤, 33.6초 논쟁형). 3D는 mil/assets_px_colafleet.py → px3/MD167
흐름: 콜라병 대장선과 군함(1 인정 2 인정 못 한다) → 소련 돈은 밖에서 못 바꾼다 → 콜라와 보드카 맞교환 → 1989년엔 잠수함 17척+군함 3척 → 세계 6위 해군? → 부풀린 말, 낡은 퇴역함 → 곧장 고철 → 양쪽 근거 → 판정.
지킬 것: 회사 이름·상표·국기를 화면에 쓰지 않는다. 체제 논평 금지. 순위·고철 업체 나라처럼 출처가 갈리는 것은 쓰지 않고, 해군인지 아닌지 정하지 않는다.
사용: python -X utf8 mil/px_md167.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD167)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_tone as PT                                  # 바다 장면만 밝은 낮 색으로 바꾼다(day()는 부르지 않는다). 실내는 창가 빛
from px_kit3 import *
import px_ppl as PP; PP.setup()
import px_vote as V
px.SAFE = True; PT.plate()
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 33.6; BGM = "march"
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

def daylit(im):
    """한 장만 맑은 낮 색으로"""
    a = np.asarray(im.convert("RGB")); u, v = np.unique(px._pack(a), return_inverse=True); return Image.fromarray(np.array([PT.bright((int(c) >> 16, int(c) >> 8 & 255, int(c) & 255)) for c in u], np.uint8)[v.reshape(-1)].reshape(a.shape))
def sea(n, i, t, dx, keys, r=6, swell=1.0):
    """하늘 + 물결 + 배 + 뱃전 거품. keys=거품 줄 이름 앞부분(앞쪽 배부터). 마지막 한 줄은 배 그림 위에 얹는다"""
    q = K0(n, i); a = A(q); hz = max(60, int(a["hz"][1])); im = L.ocean(PT.sky(hz, 5).copy(), hz, t, dx, swell=swell, sun=-900); s = PP.seq(D, n, have(n, i), hz)
    def line(im, k):
        P = [v for m, v in sorted(a.items()) if m.startswith(k) and m[len(k):].isdigit()]; pts = [(v[0], v[1] + 2 + 1.2 * math.sin(t * 4 + j)) for j, v in enumerate(P)]; d = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if abs(x1 - x0) < 90 and abs(y1 - y0) < 90: d += [(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, r) for u in (0, .25, .5, .75)]
        d = [p for p in d if -20 < p[0] < 380 and 0 < p[1] < 660]; return L.foam(im, d, t, dens=.7) if d else im
    for k in keys: im = line(im, k)
    im.paste(s, (0, 0), s); return daylit(im)
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
def P_(t, n, i, a): return ep.at(t, *A(K0(n, i))[a])

def P_(t, n, i, a): return ep.at(t, *A(K0(n, i))[a])
NV = (46, 92, 150)
T1, T1b, T2, T3, T4, T5, T6, T6b, T7, TQ = 3.4, 5.6, 7.8, 12.3, 14.8, 17.3, 21.3, 24.2, 27.3, 30.0       # 돈·보드카·잠수함·6위?·낡은 배·고철·근거1·근거2·되묻기·질문
ia = lambda t: int(t * 12) % 90 if t < T1 else min(89, max(0, 90 - int((T - t) * 12) - 1))
ib = lambda t: fr(t, T1, 56, 12.8)
ic = lambda t: fr(t, T2, 58, 12.9)
id_ = lambda t: fr(t, T3, 60, 12)
ie = lambda t: fr(t, T5, 50, 12.5)
if_ = lambda t: fr(t, T6, 76, 12.4)
@lru_cache(None)
def keys(n, i):
    """거품 줄 이름 모음(끝 숫자 = 줄 안 순서)"""
    import re
    return tuple(sorted({m[:-(2 if re.search(r"\d\d$", m) and n == "a" else 1)] for m in A(K0(n, i)) if m not in ("hz", "hat", "cnt", "sb") and not m.startswith("ship") and m[-1].isdigit()}))
def s1(t): return sea("a", ia(t), t, t * 3, keys("a", ia(t)), 5, 1.1)
def s2(t): return air(lay("b", ib(t)), t)
def s3(t): return sea("c", ic(t), t, t * 1.2, keys("c", ic(t)), 3)
def s4(t): return air(lay("d", id_(t)), t)
def s5(t): return air(lay("e", ie(t)), t)
def s6(t): return air(lay("f", if_(t)), t)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=446): V.badge(h, 64, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="인정"); V.badge(h, 204, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="못 한다")
H1, H2, HT = T3 + 15 / 12, T3 + 31 / 12, T5 + 15 / 12.5                                                   # 망치 두 번·압착
def o1(h, t): V.ask(h, t, -1, "콜라 회사가", "군함을 샀다?"); V.timer(h, t, 1.0, 3.3); two(h, t, V.turn(t, 1.0, 2, .34))
def o2(h, t):
    if t < T1b: card(h, t, 1, T1 + .05, "소련 돈은 나라 밖에서", "바꿀 수 없었다", L.RED); return
    card(h, t, 2, T1b, "그래서 콜라 값을", "보드카로 받았다", NV); t > T1b + .5 and px.tag(h, (22, 446), "1972년에 시작한 맞교환")
def o3(h, t):
    i = ic(t); n = sum(i >= -4 + 1.9 * k for k in range(17)); w = sum(i >= x for x in (36, 40, 44))
    if w < 1: card(h, t, 3, T2 + .05, "1989년엔 콜라 대금에", "잠수함까지?", L.RED)
    else: card(h, t, 4, T2 + 36 / 12.9, "잠수함 17척에", "군함 3척 더!", L.RED)
    title(h, 244, 376, str(n + w), GOLD[2], 3)
    if i > 18 and w < 1: px.tag(h, (22, 446), "잠수함 1척에 15만 달러")
    if w >= 3: px.tag(h, (22, 446), "순양함·구축함·호위함 1척씩")
def o4(h, t):
    if t < H2:
        card(h, t, 5, T3 + .05, "그럼 콜라 회사가", "세계 6위 해군?", NV); t > T3 + .5 and px.tag(h, (150, 446), "인터넷에 도는 말")
        if H1 <= t < H1 + .7: title(h, 236, 250, "텅!", GOLD[2], 1); px.en_out(h, 236, 275, "텅!")
    else:
        card(h, t, 6, H2, "6위는 부풀린 말", "항해도 힘든 배였다", L.RED); t > H2 + .7 and px.tag(h, (150, 446), "작고 낡은 퇴역함")
def o5(h, t):
    q = T5 + 2.1
    if t < q: card(h, t, 7, T5 + .05, "그 배들은 곧장", "고철로 넘어갔다", L.RED)
    else: card(h, t, 8, q, "콜라 회사는", "중간에서 넘긴 쪽", INK)
    if HT <= t < HT + .7: title(h, 180, 250, "콰직!", GOLD[2], 1); px.en_out(h, 180, 275, "콰직!")
    if t > T5 + 2.5: px.tag(h, (22, 446), "황당한 실화는 프로필에 더 있다")
def o6(h, t):
    if t < T6b: card(h, t, 9, T6 + .05, "1 인정: 진짜 군함", "신문도 '샀다'고 썼다", NV); two(h, t, 0, T6 + .3)
    else: card(h, t, 10, T6b, "2 인정 못 한다", "바로 고철로 넘겼다", L.RED); two(h, t, 1)
def o7(h, t):
    if t < TQ: card(h, t, 11, T7 + .05, "배만 있으면 해군?", "움직여야 해군?", INK); two(h, t, V.turn(t, T7 + .5, 2, .6)); return
    V.ask(h, t, TQ, "콜라 회사 해군", "여러분 판정은?"); two(h, t, V.turn(t, TQ + .5, 2, .36))
ep.scenes = [(0, s1, lambda t: (180, 360, 1.0 + .06 * in_out(seg(t, 0, T1))), o1), (T1, s2, lambda t: (180, 340, 1.0 + .05 * in_out(seg(t, T1b - .1, T1b + .5))), o2), (T2, s3, lambda t: (180, 330, 1.0), o3), (T3, s4, lambda t: (180, 345, 1.0 + .05 * in_out(seg(t, H2 - .05, H2 + .3))), o4),
    (T5, s5, lambda t: (180, 340, 1.0 + .05 * in_out(seg(t, HT - .1, HT + .2)) - .05 * in_out(seg(t, HT + .4, HT + 1.0))), o5), (T6, s6, lambda t: (180, 350, z(t, T6, T7, 1.0, 1.04)), o6), (T7, s1, lambda t: (180, 360, 1.06 - .06 * in_out(seg(t, T7, T))), o7)]
ep.shakes = [(H1, 2), (H2, 2), (HT, 3)]
b_ = lambda i: T1 + i / 12.8
c_ = lambda i: T2 + i / 12.9
e_ = lambda i: T5 + i / 12.5
SFX = [(0, "whoosh_rise"), (.2, "pop_low"), (.75, "blip_soft")] + V.think(1.0, 3.3) + [(T1, "whoosh_soft"), (T1 + .1, "pop_low"), (b_(12), "clank"), (b_(14), "buzz_down"), (b_(21), "blip_soft"), (b_(27), "whoosh_soft"), (T1b + .02, "pop_low"), (T1b + .5, "pop_8bit"), (b_(37), "blip_soft"), (b_(46), "coin_get"), (b_(51), "blip_soft"),
    (T2, "whoosh_soft"), (T2 + .1, "pop_low")] + [(c_(3.6 + 1.9 * k), "blip" if k % 3 == 0 else "tick") for k in range(13)] + [(c_(32), "whoosh_soft"), (c_(36), "pop_low"), (c_(40), "clank"), (c_(44), "clank"), (c_(47), "coin_get"), (c_(53), "blip_soft"),
    (T3, "whoosh_soft"), (T3 + .1, "pop_low"), (T3 + .55, "pop_8bit"), (H1, "clank"), (H1 + .3, "blip_soft"), (H1 + .65, "buzz_down"), (H2, "hit_crunch"), (H2 + .05, "pop_low"), (H2 + .45, "clank"), (H2 + .75, "pop_8bit"), (H2 + 1.1, "blip_soft"), (H2 + 1.5, "tick"), (H2 + 1.9, "blip_soft"), (H2 + 2.2, "tick"),
    (T5, "whoosh_soft"), (T5 + .1, "pop_low"), (HT - .35, "whoosh_rise"), (HT, "hit_crunch"), (HT + .04, "clank"), (HT + .5, "blip_soft")] + [(e_(23 + 4.2 * k), "clank" if k % 2 else "pop_low") for k in range(6)] + [(T5 + 2.5, "coin_get"), (e_(48), "blip_soft"), (T6, "whoosh_soft"), (T6 + .1, "pop_low"), (T6 + .35, "pop_8bit"), (T6 + .9, "blip_soft"), (T6 + 1.5, "blip_soft"), (T6 + 2.1, "blip_soft"), (T6 + 2.6, "whoosh_soft"), (T6b, "pop_low"), (T6b + .6, "clank"), (T6b + 1.2, "blip_soft"), (T6b + 1.8, "blip_soft"), (T6b + 2.4, "blip_soft"),
    (T7, "whoosh_soft"), (T7 + .1, "pop_low")] + [(T7 + .5 + .6 * k, "blip_soft") for k in range(4)] + [(TQ, "pop_low"), (TQ + .15, "pop_8bit")] + [(TQ + .5 + .36 * k, "blip_soft") for k in range(8)] + [(T - .35, "whoosh_rise")]; SFX.sort()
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
