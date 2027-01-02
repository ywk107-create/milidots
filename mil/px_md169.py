"""MD169 돼지 한 마리 때문에 전쟁이 날 뻔? (황당한 실화, 픽셀 v3, 36.2초 논쟁형). 3D는 mil/assets_px_pigwar.py → px3/MD169
흐름: 감자 먹는 돼지 뒤로 으르렁대는 두 나라(1 돼지 주인 2 밭주인) → 바닷길 두 갈래(실제 해안선) → 감자밭 → 화면 밖 → 100달러 말다툼 → 461명 대 군함 5척 → 12년을 나눠 쓴 섬 → 1872년 결정 → 양쪽 근거 → 판정.
지킬 것: 돼지가 총에 맞는 모습·피·국기 없음. 전해지는 대화는 쓰지 않는다. 출처가 갈리는 수(처음 상륙한 인원·대포·영국군 수)는 쓰지 않는다. 누구 탓인지 정하지 않는다.
사용: python -X utf8 mil/px_md169.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD169)"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_tone as PT                                  # 낮 장면의 하늘·바다만 밝게 바꾼다(day()는 부르지 않는다)
from px_kit3 import *
import px_ppl as PP; from px_food import FM; PP.PM.update(FM); PP.setup()
import px_vote as V
import assets_px_map as MP
MP._P[:] = [np.array(p, float) for p in json.load(open(f"{MP.ROOT}/mil/data/sanjuan_land.json"))["polys"] if len(p) > 2]      # 산후안 제도 해안선(Natural Earth 1:10m)
px.SAFE = True; PT.plate()
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 36.2; BGM = "recon"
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
    im = daylit(im); im.paste(s, (0, 0), s); return im
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
@lru_cache(None)
def noon(hz): return L.ridge(daylit(PT.sky(hz, 5)), hz, 34, 15, ((70, 104, 128), (96, 134, 150), (132, 168, 172)))
def yard(n, i, day=True):
    """낮 하늘(또는 노을) + 3D 한 장"""
    q = K0(n, i); hz = max(60, min(560, int(A(q)["hz"][1]))) if "hz" in A(q) else 300; im = (noon if day else backdrop)(hz).copy(); s = PP.seq(D, n, have(n, i), hz if "hz" in A(q) else None); im.paste(s, (0, 0), s); return im
def steam(im, t, x, y, n=9, w=70, seed=1):
    """모락모락 김(작은 도트 줄기)"""
    a = np.array(im); rn = np.random.RandomState(seed)
    for k in range(n):
        x0, ph, sp = x + rn.uniform(-w, w), rn.uniform(0, 1), rn.uniform(.28, .42); u = (t * sp + ph) % 1; yy = int(y - 80 * u)
        for q in range(int(13 * math.sin(math.pi * u))):
            xx = int(x0 + 4 * math.sin((yy - q) * .11 + k + t * 1.5)); Y = yy - q
            if 0 <= xx < W - 2 and 0 <= Y < H and (xx + Y) % 2 == 0: a[Y, xx:xx + 2] = CREAM[2]
    return Image.fromarray(a)
RD, NV = (176, 44, 32), (46, 92, 150)
T1, T2, T3, T4, T5, T5b, T6, T7, T8, T9, TQ = 3.5, 7.0, 10.4, 13.0, 16.7, 18.7, 21.3, 24.7, 27.5, 30.1, 32.7      # 지도·감자밭·화면 밖·말다툼·461명·군함·모닥불·1872·근거1·근거2·질문
ia = lambda t: int(t * 12) % 42 if t < T1 else min(41, max(0, int((t - TQ) * 12 + 1e-6)))
ic = lambda t: fr(t, T2, 42, 12.4)
id_ = lambda t: fr(t, T3, 32, 12.4)
ie = lambda t: fr(t, T4, 46, 12.5)
if_ = lambda t: fr(t, T5, 58, 12.7)
ig = lambda t: int((t - T6) * 12) % 42
ii = lambda t: fr(t, T8, 32, 12.4)
ik = lambda t: fr(t, T9, 32, 12.4)
@lru_cache(None)
def wkeys(n, i): return tuple(sorted({m[:2] for m in A(K0(n, i)) if m[0] == "w" and m[1:2].isdigit()}))
def sail(n, i, t, dx, r, swell=1.0): return sea(n, i, t, dx, wkeys(n, i), r, swell)
# ---------------- 지도 ----------------
HARO = [(-123.15, 48.33), (-123.20, 48.46), (-123.245, 48.57), (-123.27, 48.68), (-123.12, 48.738), (-123.01, 48.772), (-122.97, 48.86), (-122.97, 48.98)]
ROSA = [(-122.76, 48.33), (-122.765, 48.46), (-122.755, 48.56), (-122.738, 48.66), (-122.79, 48.76), (-122.90, 48.86), (-122.97, 48.98)]
view = lru_cache(None)(lambda n: MP.View(D, n))
@lru_cache(None)
def isle(n):
    """산후안 섬 칸"""
    v = view(n); p = next(q for q in MP.polys() if len(q) > 30 and q[:, 0].min() > -123.2 and q[:, 0].max() < -122.95 and q[:, 1].min() < 48.5 and q[:, 1].max() < 48.65); k = 4000; x0, y0 = -123.3, 48.4; im = Image.new("1", (1600, 1600)); ImageDraw.Draw(im).polygon([((a - x0) * k, (b - y0) * k) for a, b in p], fill=1); m = np.array(im)
    X, Y = np.nan_to_num((v.lon - x0) * k, nan=-1), np.nan_to_num((v.lat - y0) * k, nan=-1); ok = (X >= 0) & (X < 1600) & (Y >= 0) & (Y < 1600); return v.land & ok & m[np.clip(Y, 0, 1599).astype(int), np.clip(X, 0, 1599).astype(int)]
def route(im, n, pts, u, c, t):
    """바닷길 점선: u=0~1만큼 그려지고 점이 흘러간다"""
    v = view(n); P = [v.px(*q) for q in pts]; d = ImageDraw.Draw(im); S_ = [0]
    for a, b in zip(P, P[1:]): S_.append(S_[-1] + math.dist(a, b))
    q = (t * 26) % 14
    while q < S_[-1] * u:
        for j in range(3):
            w = min(S_[-1] * u, q + j * 3); k = next(m for m in range(1, len(S_)) if w <= S_[m] + 1e-6); f = (w - S_[k - 1]) / max(1e-6, S_[k] - S_[k - 1]); x, y = [P[k - 1][z_] + (P[k][z_] - P[k - 1][z_]) * f for z_ in (0, 1)]; d.rectangle([x - 3, y - 3, x + 2, y + 2], fill=INK); d.rectangle([x - 2, y - 2, x + 1, y + 1], fill=c)
        q += 14
def chart(n, t, lines, glow):
    v = view(n); im = daylit(v.frame(t)); m = isle(n); a = np.array(im); k = glow * (.55 + .45 * math.sin(t * 5)); a[m & (L.BT < .30 + .35 * k)] = GOLD[2]; e = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); a[e] = CREAM[2]; im = Image.fromarray(a); [route(im, n, p, u, c, t) for p, u, c in lines if u > 0]; return im
def s1(t): return sail("a", ia(t), t, t * 3, 4)
def s2(t): return chart("m0", t, [(HARO, in_out(seg(t, T1 + .4, T1 + 1.5)), (232, 92, 60)), (ROSA, in_out(seg(t, T1 + 1.3, T1 + 2.4)), (120, 214, 255))], seg(t, T1 + 2.2, T1 + 2.6))
def s3(t): return L.dust(yard("c", ic(t)), t, 22, 5, 250, 600, -20, (K[5], CREAM[1], E[2]))
def s4(t): return L.dust(yard("d", id_(t)), t, 26, 6, 300, 620, -34, (K[5], K[4], E[2]))
def s5(t): return L.dust(yard("e", ie(t)), t, 20, 7, 200, 600, -16, (K[5], CREAM[1], CREAM[2]))
def s6(t): return sail("f", if_(t), t, t * 1.2, 3)
def s7(t):
    i = ig(t); im = yard("g", i, False); x, y = A(K0("g", i))["fire"]; im = L.light_splash(im, L.BT < .30, x, y, 105, K[4], K[5], .32); im = fire(im, [(x, y - 2, 30), (x - 11, y - 14, 20), (x + 12, y - 16, 19), (x + 3 * math.sin(t * 7), y - 36, 15), (x - 2 * math.sin(t * 9), y - 52, 9)], 3, 9, t=t * 1.6); return steam(im, t, x, y - 40, 6, 26, 3)
def s8(t): return chart("m1", t, [(HARO, in_out(seg(t, T7 + .3, T7 + 1.5)), GOLD[2])], 1)
def s9(t): return L.dust(yard("i", ii(t)), t, 20, 8, 200, 600, -14, (K[5], CREAM[1], CREAM[2]))
def s10(t): return L.dust(yard("k", ik(t), False), t, 24, 9, 200, 600, -18, (K[5], K[4], CREAM[1]))
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=446): V.badge(h, 41, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="돼지 주인"); V.badge(h, 234, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="밭주인")
def o1(h, t): V.ask(h, t, -1, "돼지 한 마리로", "전쟁이 날 뻔?"); V.timer(h, t, 1.0, 3.4); two(h, t, V.turn(t, 1.0, 2, .34))
def o2(h, t):
    if t < T1 + 1.9: card(h, t, 1, T1 + .05, "1846년 조약의 국경은", "섬 옆 바닷길", INK)
    else: card(h, t, 2, T1 + 1.9, "그 바닷길이 둘이라", "섬 주인도 둘!", RD)
    t > T1 + .9 and px.tag(h, (22, 226), "하로 해협"); t > T1 + 1.9 and px.tag(h, (216, 226), "로사리오 해협"); t > T1 + 2.5 and px.tag(h, (22, 446), "북미 서해안 산후안 섬")
def o3(h, t): card(h, t, 3, T2 + .05, "1859년 감자밭에", "돼지가 또 왔다!", RD); t > T2 + .6 and px.tag(h, (180, 226), "영국계 회사의 돼지")
def o4(h, t): card(h, t, 4, T3 + .05, "참다못한 밭주인", "돼지를 쏘고 말았다", RD)
def o5(h, t):
    card(h, t, 5, T4 + .05, "돼지 주인의 요구", "100달러 내놔!", RD)
    if t > T4 + .9: title(h, 180, 206, "$100", GOLD[2], 2)
def o6(h, t):
    i = if_(t)
    if t < T5b: card(h, t, 6, T5 + .05, "미군이 섬으로 왔다", "모두 461명", NV); n = int(461 * seg(t, T5 + .1, T5 + 1.8)); title(h, 180, 250, str(n), GOLD[2], 3)
    else: card(h, t, 7, T5b, "맞은편 바다에는", "영국 군함 5척!", RD); n = sum(i >= 31 + 3.5 * k for k in range(5)); px.tag(h, (22, 446), "미군 461명 vs 영국 군함 5척")
def o7(h, t):
    card(h, t, 8, T6 + .05, "두 나라는 12년 동안", "섬을 나눠 썼다", NV); t > T6 + 1.2 and px.tag(h, (22, 446), "역사 뒷이야기는 프로필에 더 있다")
def o8(h, t):
    card(h, t, 9, T7 + .05, "1872년 독일 황제가", "미국 땅으로 결정", INK); t > T7 + 1.2 and px.tag(h, (22, 446), "하로 해협이 국경이 됐다")
def o9(h, t): card(h, t, 10, T8 + .05, "1 돼지 주인 탓!", "자꾸 밭에 오잖아", RD); two(h, t, 0, T8 + .3)
def o10(h, t): card(h, t, 11, T9 + .05, "2 밭주인 탓!", "그렇다고 쏘나?", NV); two(h, t, 1)
def o11(h, t): V.ask(h, t, TQ, "돼지 전쟁", "여러분 판정은?"); two(h, t, V.turn(t, TQ + .5, 2, .36))
def s1z(): return sea("z", 10, 1.0, 3, wkeys("z", 10), 4, 1.0)                                          # 표지 전용 그림(대본 thumb.t = -1)
ep.scenes = [(0, s1, lambda t: (180, 360, 1.0 + .06 * in_out(seg(t, 0, T1))), o1), (T1, s2, lambda t: (180, 330, 1.0 + .06 * in_out(seg(t, T1 + 1.8, T2))), o2), (T2, s3, lambda t: (180, 340, 1.0), o3), (T3, s4, lambda t: (180, 340, 1.0), o4), (T4, s5, lambda t: (180, 330, 1.0), o5), (T5, s6, lambda t: (180, 340, 1.0), o6),
    (T6, s7, lambda t: (180, 340, z(t, T6, T7, 1.0, 1.04)), o7), (T7, s8, lambda t: (180, 330, z(t, T7, T8, 1.0, 1.06)), o8), (T8, s9, lambda t: (180, 340, 1.0), o9), (T9, s10, lambda t: (180, 340, 1.0), o10), (TQ, s1, lambda t: (180, 360, 1.06 - .06 * in_out(seg(t, TQ, T))), o11)]
ep.shakes = [(T2 + .9, 2), (T3 + .25, 2), (T5b + .1, 2)]
SFX = [(0, "whoosh_rise"), (.2, "pop_low"), (.55, "tick"), (.85, "blip_soft")] + V.think(1.0, 3.4) + [(T1, "whoosh_soft"), (T1 + .1, "pop_low"), (T1 + .5, "blip_soft"), (T1 + .9, "pop_8bit"), (T1 + 1.4, "whoosh_soft"), (T1 + 1.9, "pop_low"), (T1 + 2.2, "pop_8bit"), (T1 + 2.5, "coin_get"), (T1 + 2.9, "blip_soft"),
    (T2, "whoosh_soft"), (T2 + .1, "pop_low"), (T2 + .45, "tick"), (T2 + .8, "buzz_down"), (T2 + 1.2, "tick"), (T2 + 1.65, "pop_low"), (T2 + 2.1, "tick"), (T2 + 2.5, "pop_low"), (T2 + 2.95, "tick"),
    (T3, "whoosh_soft"), (T3 + .2, "pop_low"), (T3 + .35, "whoosh_rise"), (T3 + .7, "blip_soft"), (T3 + 1.0, "tick"), (T3 + 1.3, "tick"), (T3 + 1.6, "pop_low"), (T3 + 2.1, "blip_soft"),
    (T4, "whoosh_soft"), (T4 + .1, "pop_low"), (T4 + .5, "blip_soft"), (T4 + .9, "coin_get"), (T4 + 1.5, "buzz_down"), (T4 + 2.0, "blip_soft"), (T4 + 2.5, "buzz_down"), (T4 + 3.0, "blip_soft"), (T4 + 3.4, "blip_soft"),
    (T5, "whoosh_soft"), (T5 + .1, "pop_low")] + [(T5 + .15 + .15 * k, "tick") for k in range(12)] + [(T5b, "whoosh_soft"), (T5b + .1, "hit_crunch")] + [(T5 + (31 + 3.5 * k) / 12.7, "clank") for k in range(5)] + [(T5b + 2.2, "blip_soft"),
    (T6, "whoosh_soft"), (T6 + .1, "pop_low"), (T6 + .6, "blip_soft"), (T6 + 1.2, "coin_get"), (T6 + 1.7, "blip_soft"), (T6 + 2.2, "blip_soft"), (T6 + 2.7, "blip_soft"), (T6 + 3.1, "blip_soft"), (T7, "whoosh_soft"), (T7 + .1, "pop_low"), (T7 + .35, "whoosh_rise"), (T7 + 1.2, "pop_8bit"), (T7 + 1.5, "clank"), (T7 + 2.0, "blip_soft"), (T7 + 2.4, "blip_soft"),
    (T8, "whoosh_soft"), (T8 + .1, "pop_low"), (T8 + .35, "pop_8bit"), (T8 + .8, "blip_soft"), (T8 + 1.25, "buzz_down"), (T8 + 1.75, "blip_soft"), (T8 + 2.2, "blip_soft"), (T9, "whoosh_soft"), (T9 + .1, "pop_low"), (T9 + .35, "pop_8bit"), (T9 + .8, "blip_soft"), (T9 + 1.25, "buzz_down"), (T9 + 1.75, "blip_soft"), (T9 + 2.2, "blip_soft"), (TQ, "whoosh_soft"), (TQ + .05, "pop_low"), (TQ + .15, "pop_8bit")] + [(TQ + .5 + .36 * k, "blip_soft") for k in range(8)] + [(T - .35, "whoosh_rise")]; SFX.sort()
def frame(t):
    if t < 0: return s1z()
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
