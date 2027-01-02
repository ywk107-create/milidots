"""MD171 군함이 섬으로 변장했다고? (그날의 황당한 실화, 픽셀 v3, 36초 논쟁형). 3D는 mil/assets_px_isleship.py → px3/MD171
흐름: 저녁 바다를 '섬'이 간다 → 1942년 자바에서 호주까지 약 2,400km, 배는 느리다 → 그물·나뭇가지·위장색 → 낮에는 섬 옆에 멈춘다 → 주방만 빼고 다 끈다 → 밤에만 움직인다 → 아흐레 만에 호주 → 양쪽 근거 → 실제 선장은 둘 다 썼다 → 내가 선장이라면?
지킬 것: 국기·번호·상대 나라 표시 없음, 정찰기는 그림자로만. 다른 배의 피해를 웃음거리로 쓰지 않는다. 항로는 대략이라고 적는다. 어느 쪽이 나은지 정하지 않는다.
사용: python -X utf8 mil/px_md171.py --look 초 … | --labels | --preview 초 … | --video 초 …   (본 렌더는 px_finish.py MD171)"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import px
import px_night as N                                  # 달밤 항해만. 낮 바다는 daylit()으로 한 장씩 밝힌다(px_tone.day()는 부르지 않는다)
import px_tone as PT
from px_kit3 import *
import px_ppl as PP; PP.setup()
import px_vote as V
import assets_px_map as MP
MP._P[:] = [np.array(p, float) for p in json.load(open(f"{MP.ROOT}/mil/data/java_australia_land.json"))["polys"] if len(p) > 2]      # 자바~호주 해안선(Natural Earth 1:10m)
for k, c, r in (("leafa", (.05, .35, .04), ((26, 62, 44), (62, 122, 52), (156, 188, 78))), ("leafb", (.14, .50, .05), ((36, 82, 46), (98, 154, 58), (206, 214, 104))), ("leafc", (.02, .17, .04), ((16, 40, 38), (36, 82, 48), (94, 140, 66))), ("wilt", (.52, .34, .08), ((84, 54, 36), (160, 110, 54), (222, 176, 96))), ("sand", (.90, .74, .44), ((150, 116, 86), (222, 186, 128), (250, 232, 180)))): L.MATC[k] = c; L.RAMP[k] = r
px.SAFE = True; PT.plate()
ID = os.path.basename(__file__)[3:-3].upper(); D = f"px3/{ID}"; T = 36.0; BGM = "ocean"
ep = Ep(ID, T, D, colors=56); A = ep.anc
@lru_cache(None)
def have(n, i):
    """--look에서만: 아직 안 뽑은 장이면 가장 가까운 장으로 대신한다(본 렌더에서는 빠진 장이 있으면 그대로 멈춘다)"""
    if "--look" not in sys.argv or os.path.exists(f"{D}/{n}{i:03d}_anchors.json"): return i
    r = [int(f[len(n):len(n) + 3]) for f in os.listdir(D) if f.startswith(n) and f.endswith("_anchors.json") and f[len(n):len(n) + 3].isdigit()]; return min(r, key=lambda k: abs(k - i)) if r else i
K0 = lambda n, i: f"{n}{have(n, i):03d}"
z = lambda t, a, b, z0, z1: z0 + (z1 - z0) * (.55 * out_cubic(seg(t, a, a + .9)) + .45 * seg(t, a, b))   # 처음 빠르고 끝까지 조금씩 움직이는 줌
fr = lambda t, t0, n, fps=12: max(0, min(n - 1, int((t - t0) * fps)))                                   # 한 번만 재생하는 장 번호

def daylit(im):
    """한 장만 맑은 낮 색으로"""
    a = np.asarray(im.convert("RGB")); u, v = np.unique(px._pack(a), return_inverse=True); return Image.fromarray(np.array([PT.bright((int(c) >> 16, int(c) >> 8 & 255, int(c) & 255)) for c in u], np.uint8)[v.reshape(-1)].reshape(a.shape))
@lru_cache(60)
def cut(n, i, night=False):
    """3D 한 장 → (물을 뚫은 RGBA, 물에 떨어진 그림자 마스크, 수평선, 물 마스크)"""
    q = K0(n, i); a = A(q); hz = max(3, int(a["hz"][1])) if "hz" in a else 0; im, cls, s = L.toon3(D, q, bands=(.40, .80), hz=hz or None, grime=.06); w = cls == "water"; r = np.array(N.tone(D, q, hz or None, True) if night else im)
    r[w, 3] = 0; r[:hz + 16][np.roll(w, -1, 0)[:hz + 16] & ~w[:hz + 16] & (r[:hz + 16, :, :3].sum(-1) < 110), 3] = 0; return Image.fromarray(r), w & (s < .46), hz, w
MOON = (92, 236, 19)
def foams(im, n, i, t, speed):
    """뱃전 거품 + 뒤로 퍼지는 물길. speed 0=정박 1=천천히 2=전속력"""
    a = A(K0(n, i)); d = []
    if "w000" not in a: return im
    for s in "01":
        P = [a[f"w{s}{j:02d}"] for j in range(14)]; u = max(3, math.hypot(P[0][0] - P[13][0], P[0][1] - P[13][1]) / 5)
        for j in range(13):
            for f in (0, .33, .66): x, y = [P[j][k] + (P[j + 1][k] - P[j][k]) * f for k in (0, 1)]; d.append((x, y + 1.5 + math.sin(t * 4 + j), u * (.07 + (.05 + .020 * max(0, j - 6)) * speed)))
        if speed:
            Q_ = [a[f"v{s}{j:02d}"] for j in range(10)]
            for j in range(9):
                for f in (0, .25, .5, .75): x, y = [Q_[j][k] + (Q_[j + 1][k] - Q_[j][k]) * f for k in (0, 1)]; g = abs(Q_[j][0] - a[f"v{'10'[int(s)]}{j:02d}"][0]) + 3; d.append((x, y, min(26, g * (.16 + .10 * speed)) * (1 - j / 16)))
    d = [p for p in d if -30 < p[0] < 390 and 0 < p[1] < 670]; return L.foam(im, d, t, dens=.55 + .2 * speed) if d else im
def sea(n, i, t, mode="day", speed=0, dx=None, swell=1.0):
    """하늘 + 물결(3D 그림자 받음) + 거품 + 3D. mode=day 열대 낮 / dusk 저녁놀 / night 달밤 / dawn 새벽"""
    s, sh, hz, w = cut(n, i, mode == "night"); dx = t * (1.0 + 2 * speed) if dx is None else dx
    if mode == "night":
        im = L.ocean(Image.new("RGB", (W, H), (20, 34, 74)), hz, t, dx, sun=MOON[0], swell=swell, shade=sh); im = foams(im, n, i, t, speed); a = np.asarray(im).astype(float) * np.array((.52, .66, .96)) + np.array((2, 8, 26)); k = np.asarray(N.sky(MOON)).copy(); k[hz:] = a[hz:].clip(0, 255); im = Image.fromarray(k.astype(np.uint8)); im.paste(s, (0, 0), s); return im
    if mode == "day":
        im = L.ocean(PT.sky(hz, 5, drift=t * 4).copy(), hz, t, dx, sun=-900, swell=swell, shade=sh); im = foams(im, n, i, t, speed); im.paste(s, (0, 0), s); a = np.asarray(daylit(im)).astype(float).copy(); m = (L.YS >= hz) & (np.asarray(s)[..., 3] == 0) & (a[..., 0] < 190); a[m] = a[m] * np.array((.62, .92, .92)) + np.array((6, 34, 34)); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
    im = L.ocean(L.sky(hz, 4, drift=t * 3).copy(), hz, t, dx, sun=300, swell=swell, shade=sh); im = foams(im, n, i, t, speed); im.paste(s, (0, 0), s)
    if mode == "dawn": a = np.asarray(im).astype(float) * np.array((1.02, 1.06, 1.22)) + np.array((8, 14, 26)); im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    return im
CD, CD2 = ((6.2, -.4, 16.5), (.35, .1, 0), 62), ((5.0, .2, 14.4), (.25, .3, 0), 62)              # 3D 파일 s_d와 같은 값
def scout(u, v):
    """정찰기 윤곽(앞=+u, 길이 1.6·폭 2.1)의 안쪽 마스크"""
    a = np.abs(v); return ((a < .105 * np.clip((u + 1.1) / .8, .35, 1)) & (u > -.86) & (u < .70)) | ((u - .55) ** 2 / .05 + v ** 2 / .0105 < 1) | ((a < 1.05) & (u > -.14 + .11 * a) & (u < .28 - .11 * a)) | ((a < .37) & (u > -.84 + .1 * a) & (u < -.62 - .15 * a)) | ((np.abs(a - .36) < .065) & (u > -.1) & (u < .44))
def ground(c0, c1, u):
    """카메라 c0→c1의 u 지점에서 칸마다 물 높이(z 0) 좌표"""
    m_ = lambda a, b: np.array(a, float) + (np.array(b, float) - np.array(a, float)) * u; p, q = m_(c0[0], c1[0]), m_(c0[1], c1[1]); f = (c0[2] + (c1[2] - c0[2]) * u) / 36 * H; fw = (q - p) / np.linalg.norm(q - p); rt = np.cross(fw, (0, 0, 1)); rt /= np.linalg.norm(rt); up = np.cross(rt, fw)
    r = fw + ((L.XS - 180) / f)[..., None] * rt + ((320 - L.YS) / f)[..., None] * up; k = -p[2] / np.minimum(r[..., 2], -1e-4); return p[0] + r[..., 0] * k, p[1] + r[..., 1] * k
def shadow(im, m, k=.46): a = np.asarray(im.convert("RGB")).astype(float).copy(); m = m & (L.BT < .93); a[m] = a[m] * np.array((k, k + .04, k + .14)); return Image.fromarray(a.astype(np.uint8))
def local(X, Y, x, y, r, s): c, n = math.cos(math.radians(r)), math.sin(math.radians(r)); return ((X - x) * c + (Y - y) * n) / s, (-(X - x) * n + (Y - y) * c) / s
def topsea(i, t):
    """위에서 본 얕은 바다: 물 높이 평면에 붙은 잔물결 + 섬 가까이 옥빛"""
    s, sh, _, w = cut("d", i); u = in_out(seg(have("d", i), 0, 29)); X, Y = ground(CD, CD2, u); cls = L.toon3(D, K0("d", i), bands=(.40, .80))[1]; near = np.clip(MP.blur((~w & (cls == "sand")) | np.isin(cls, ("wall",)) & ~w, 16) * 2.6, 0, 1) * .62 + np.clip(MP.blur(~w, 30), 0, 1) * .25
    a = L._sea_at(Y * 20 + t * 1.6 + 400, X * 12 + t * 2.2 + 300, 31); b = L._sea_at(Y * 46 - t * 2.4 + 700, X * 30 + t * 3 + 200, 44); g = L._sea_at(Y * 4 + t * .5 + 90, X * 2 + 60, 52); v = .16 + .66 * near + (a - .5) * .42 + (b - .5) * .30 + (g - .5) * .40
    c = L.steps(np.clip(v, 0, 1), ((18, 92, 130), (26, 124, 156), (44, 162, 176), (112, 206, 196), (196, 236, 214)), .5); z = (a + b > 1.46); c[z] = (214, 244, 230); q = sh & (L.BT < .92); c[q] = (c[q] * np.array((.42, .46, .56))).astype(np.uint8); im = Image.fromarray(c.astype(np.uint8)); sp = np.array(daylit(s)); im.paste(Image.fromarray(sp), (0, 0), s); g = (t - T3) / (T4 - T3); return shadow(im, scout(*local(X, Y, 4.6 - 8.6 * g, -2.6 + 5.0 * g, 150, 1.9)))
# ---------------- 지도 ----------------
view = lru_cache(None)(lambda n: MP.View(D, n))
SUR, GER = (112.74, -7.20), (114.58, -28.77)
ROUTE = [SUR, (112.95, -7.36), (113.45, -7.42), (113.92, -7.24), (114.33, -7.14), (115.2, -7.55), (116.3, -8.0), (116.84, -8.36), (116.68, -8.62), (116.70, -9.2), (116.4, -11.0), (115.2, -16.0), (113.1, -22.0), (112.9, -26.0), (113.7, -28.4), GER]
STOP = (3, 4, 7)                                                                                        # 길리 거팅 · 사푸디 · 숨바와 북서 해안
def along(P, u):
    """꺾은선 P를 u(0~1)만큼 간 점과 방향"""
    d = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:])]; s = u * sum(d)
    for (a, b), l in zip(zip(P, P[1:]), d):
        if s <= l: f = s / l; return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f), math.atan2(b[1] - a[1], b[0] - a[0])
        s -= l
    return P[-1], math.atan2(P[-1][1] - P[-2][1], P[-1][0] - P[-2][0])
@lru_cache(None)
def mini(k):
    s = PP.seq(D, "k", k); b = s.getbbox(); q = daylit(s).convert("RGBA"); q.putalpha(s.getchannel("A")); return q.crop(b)
def boat(im, x, y, ang, t):
    s = mini(int(round(math.degrees(ang) / 45)) % 8); im = L.foam(im, [(x - math.cos(ang) * q, y + math.sin(ang) * q * .8 + 4, 7 - q / 7) for q in range(6, 36, 4)], t); im.paste(s, (int(x - s.width / 2), int(y - s.height * .62 + 1.5 * math.sin(t * 5))), s); return im
def dashes(im, P, t, c=GOLD[2]):
    d = ImageDraw.Draw(im); acc = 0; off = (t * 14) % 12
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        l = math.hypot(x1 - x0, y1 - y0)
        for k in range(int(l)):
            if (acc + k - off) % 12 < 7: x, y = x0 + (x1 - x0) * k / l, y0 + (y1 - y0) * k / l; d.rectangle([x - 2, y - 2, x + 2, y + 2], fill=INK)
        for k in range(int(l)):
            if (acc + k - off) % 12 < 7: x, y = x0 + (x1 - x0) * k / l, y0 + (y1 - y0) * k / l; d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=c)
        acc += l
    return im
def pin(im, x, y, c, t):
    d = ImageDraw.Draw(im); r = 5 + 2 * math.sin(t * 6); d.ellipse([x - r - 4, (y - (r + 4) * .7), x + r + 4, y + (r + 4) * .7], outline=c, width=2); d.ellipse([x - 5, y - 4, x + 5, y + 4], fill=INK); d.ellipse([x - 3, y - 3, x + 3, y + 2], fill=c); return im
def atlas(n, t): return daylit(view(n).frame(t, clouds=False))
def card(h, t, no, t0, small, large, c=INK):
    """간판: 두 줄 한글 + 영어 한 줄"""
    px._NUM["34,326"] = no; k = pop(t, t0); d = px.sign(h, [34, 104 + k, 326, 190 + k], None); px.text(d, (190, 112 + k), small, INK, FB22, "mt"); px.text(d, (180, 139 + k), large, c, FB22, "mt"); V.sub(h, 180, 167 + k, f"{small} {large}")
NV, GR = (46, 92, 150), (40, 112, 62)
T1, T2, T3, T4, T5, T6, T6b, T7, T7b, T8, T8b, T9, TQ = 3.4, 6.3, 10.2, 12.6, 15.8, 19.2, 20.9, 22.7, 24.4, 26.2, 27.9, 29.7, 32.4
ia = lambda t: fr(t, 0, 42, 12.3)
ic = lambda t: fr(t, T2, 50, 12.8)
id_ = lambda t: fr(t, T3, 30, 12.5)
ie = lambda t: fr(t, T4, 40, 12.5)
if_ = lambda t: fr(t, T5, 42, 12.3)
ig = lambda t: fr(t, T7, 44, 12.5)
ih = lambda t: fr(t, T8, 44, 12.5)
ij = lambda t: fr(t, T9, 34, 12.5)
ii = lambda t: fr(t, TQ, 44, 12.2)
def s1(t): return sea("a", ia(t), t, "dusk", 1, swell=1.1)
def s2(t):
    v = view("m1"); im = atlas("m1", t); a, b = v.px(*SUR), v.px(*GER); u = in_out(seg(t, T1 + .35, T1 + 1.5)); im = dashes(im, [a, (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)], t) if u > .02 else im; im = pin(im, *b, GOLD[2], t) if u > .9 else im; return boat(im, a[0] + 6, a[1] - 4, 0, t)
def s3(t): return sea("c", ic(t), t, "day", dx=t * .6)
def s4(t): return topsea(id_(t), t)
def s5(t):
    u = (t - T4) * 12.5 / 24; im = sea("e", ie(t), t, "day", dx=t * .6); return shadow(im, scout(*local(L.XS, L.YS, -150 + 620 * u, 350 - 60 * u, -6, 150)), .56) if u < 1.1 else im
def s6(t): return sea("f", if_(t), t, "night", 1, swell=1.1)
def s7(t):
    if t < T6b:
        v = view("m0"); im = atlas("m0", t); u = seg(t, T6 + .1, T6b - .1); P = ROUTE[:10]; k = [0, 3, 4, 7, 9]; w = u * 4; j = min(3, int(w)); f = in_out(min(1, (w - j) / .72)); Q_ = P[k[j]:k[j + 1] + 1]; (lo, la), g = along(Q_, f); done = [v.px(*p) for p in P[:k[j]]]; h_ = [along(Q_, f * q / 12)[0] for q in range(13)]; im = dashes(im, done + [v.px(*p) for p in h_], t)
        for q, s in enumerate(STOP): im = pin(im, *v.px(*P[s]), GOLD[2] if j >= q + 1 or (j == q and f > .98) else CREAM[1], t)
        return boat(im, *v.px(lo, la), g, t)
    v = view("m1"); im = atlas("m1", t); u = in_out(seg(t, T6b + .05, T6b + .95)); P = ROUTE[7:]; (lo, la), g = along(P, u); im = dashes(im, [v.px(*p) for p in ROUTE[:8]] + [v.px(*along(P, u * q / 24)[0]) for q in range(25)], t); im = pin(im, *v.px(*GER), GOLD[2], t); x, y = v.px(lo, la); im = boat(im, x - 6 * u, y, g, t)
    return L.debris(im, (t - T6b - .95) * .9, 34, x, y - 14, 5, (40, 110), (-150, -30), 120, 2, (GOLD[2], GOLD[1], CREAM[2], (232, 116, 72))) if t > T6b + .95 else im
def s8(t): return sea("g", ig(t), t, "day", dx=t * .5)
CH, CH2 = ((11.6, -6.8, 5.6), (-.3, .25, 1.05), 54), ((9.8, -5.4, 6.4), (-.3, .35, 1.20), 50)       # 3D 파일 s_h와 같은 값
def s9(t):
    i = ih(t); im = sea("h", i, t, "day", 2, swell=1.25); u = (t - T8b + .15) / (T9 - T8b)
    if u <= 0: return im
    X, Y = ground(CH, CH2, in_out(seg(have("h", i), 18, 32))); w = cut("h", i)[3]; return shadow(im, w & scout(*local(X, Y, -9.5 + 10.5 * u, 3.1 - .6 * u, -4, 2.3)))
def s10(t): return sea("j", ij(t), t, "dawn", 2, swell=1.35)
def s11(t): return sea("i", ii(t), t, "dusk", dx=t * 1.5)
# ---------------- 글자(고정층) ----------------
def two(h, t, hot=-1, t0=-9, y=446): V.badge(h, 72, y, "1", t, t0, 2, "hot" if hot == 0 else "", label="변장"); V.badge(h, 220, y, "2", t, t0 + .14, 2, "hot" if hot == 1 else "", label="도망")
def o1(h, t): V.ask(h, t, -1, "군함이 섬으로", "변장했다고?")
def o2(h, t): card(h, t, 1, T1 + .05, "1942년 자바에서", "호주까지 2,400km", NV); t > T1 + 1.5 and px.tag(h, (22, 446), "직선거리로 약")
def o3(h, t): card(h, t, 2, T2 + .05, "느린 배의 작전", "나무를 심자!", GR); t > T2 + 1.9 and px.tag(h, (22, 446), "그물·가지·위장색")
def o4(h, t): card(h, t, 3, T3 + .05, "낮에는 섬 옆에", "꼼짝 않고 숨기", NV); t > T3 + .5 and px.tag(h, (22, 446), "정찰기 그림자")
PT_ = T4 + 22 / 12.5
def o5(h, t):
    if t < PT_: card(h, t, 4, T4 + .05, "쉿! 낮에는 배의", "모든 것을 껐다", L.RED)
    else: card(h, t, 5, PT_, "딱 한 곳", "주방만 빼고!", GOLD[0])
def o6(h, t): card(h, t, 6, T5 + .05, "해가 지면 그제야", "다시 움직였다", NV); t > T5 + .6 and px.tag(h, (22, 446), "밤에만 항해")
def o7(h, t):
    if t < T6b: card(h, t, 7, T6 + .05, "섬에서 섬으로", "밤마다 조금씩", INK); px.tag(h, (22, 446), "항로는 대략")
    else: card(h, t, 8, T6b, "출발 아흐레 만에", "호주에 닿았다!", L.RED); t > T6b + .9 and px.tag(h, (22, 446), "이런 배 이야기는 프로필에")
def o8(h, t):
    if t < T7b: card(h, t, 9, T7 + .05, "1 섬으로 변장", "들키지 않았다", GR)
    else: card(h, t, 10, T7b, "대신 낮엔 못 가고", "가지도 계속 간다", INK)
    two(h, t, 0, T7 + .3)
def o9(h, t):
    if t < T8b: card(h, t, 11, T8 + .05, "2 전속력으로 도망", "계산으론 약 4일", L.RED)
    else: card(h, t, 12, T8b, "대신 숨을 곳 없고", "비행기가 빠르다", INK)
    two(h, t, 1)
def o10(h, t): card(h, t, 13, T9 + .05, "그런데 실제 선장은", "둘 다 썼다!", L.RED)
def o11(h, t): V.ask(h, t, TQ, "내가 선장이라면", "1번? 2번?"); two(h, t, V.turn(t, TQ + .5, 2, .36), TQ + .2)
ep.scenes = [(0, s1, lambda t: (180, 335, 1.0 + .02 * seg(t, 0, T1)), o1), (T1, s2, lambda t: (180, 335, 1.0 + .05 * in_out(seg(t, T1, T2))), o2), (T2, s3, lambda t: (180, 340, 1.0 + .02 * seg(t, T2, T3)), o3), (T3, s4, lambda t: (180, 340, 1.0), o4), (T4, s5, lambda t: (180, 335, 1.0 + .03 * in_out(seg(t, PT_ - .1, PT_ + .3))), o5),
    (T5, s6, lambda t: (180, 335, 1.0 + .02 * seg(t, T5, T6)), o6), (T6, s7, lambda t: (180, 335, 1.0 + .05 * in_out(seg(t, T6, T6b)) if t < T6b else 1.0 + .05 * in_out(seg(t, T6b, T7))), o7), (T7, s8, lambda t: (180, 335, 1.0 + .02 * seg(t, T7, T8)), o8), (T8, s9, lambda t: (180, 335, 1.0 + .02 * seg(t, T8, T9)), o9), (T9, s10, lambda t: (180, 335, 1.0), o10), (TQ, s11, lambda t: (180, 335, 1.0 + .02 * seg(t, TQ, T)), o11)]
ep.shakes = [(PT_, 2), (T6b + .95, 2), (T9 + .05, 2)]
c_ = lambda i: T2 + i / 12.8
SFX = [(0, "whoosh_rise"), (.2, "pop_low"), (7 / 12.3, "pop_8bit"), (1.1, "blip_soft"), (1.6, "blip_soft"), (24 / 12.3, "whoosh_soft"), (2.5, "blip_soft"), (3.0, "blip_soft"), (T1, "whoosh_soft"), (T1 + .1, "pop_low")] + [(T1 + .4 + .16 * k, "tick") for k in range(7)] + [(T1 + 1.5, "coin_get"), (T1 + 2.0, "blip_soft"), (T1 + 2.45, "blip_soft"),
    (T2, "whoosh_soft"), (T2 + .1, "pop_low")] + [(c_(a), "pop_8bit" if k % 2 else "pop_low") for k, a in enumerate((3, 7, 11, 15, 19))] + [(c_(9 + 2.6 * k), "blip_soft") for k in range(9)] + [(c_(26 + 4 * k), "pop_8bit") for k in range(3)] + [(c_(41), "coin_get"), (c_(45), "blip_soft"), (T3, "whoosh_soft"), (T3 + .1, "pop_low"), (T3 + .5, "buzz_down"), (T3 + .9, "whoosh_soft"), (T3 + 1.4, "blip_soft"), (T3 + 1.9, "blip_soft"),
    (T4, "whoosh_soft"), (T4 + .1, "pop_low"), (T4 + .5, "buzz_down"), (T4 + 1.0, "blip_soft"), (T4 + 1.4, "blip_soft"), (PT_, "clank"), (PT_ + .05, "pop_8bit"), (PT_ + .5, "blip_soft"), (PT_ + .75, "zap"), (PT_ + 1.1, "blip_soft"), (T5, "whoosh_rise"), (T5 + .1, "pop_low"), (T5 + .6, "pop_8bit")] + [(T5 + 1.0 + .42 * k, "blip_soft") for k in range(6)] + [(T6, "whoosh_soft"), (T6 + .1, "pop_low")] + [(T6 + .42 * k + .4, "pop_8bit") for k in range(3)] + [(T6b, "whoosh_rise"), (T6b + .05, "pop_low"), (T6b + .95, "jingle_up"), (T6b + 1.0, "coin_get"), (T6b + 1.45, "blip_soft"),
    (T7, "whoosh_soft"), (T7 + .1, "pop_low"), (T7 + .35, "pop_8bit"), (T7 + .9, "whoosh_soft"), (T7 + 1.3, "blip_soft"), (T7b, "buzz_down"), (T7b + .05, "pop_low"), (T7b + .5, "blip_soft"), (T7b + .85, "tick"), (T7b + 1.2, "blip_soft"), (T7b + 1.5, "tick"), (T8, "whoosh_rise"), (T8 + .1, "pop_low"), (T8 + .6, "whoosh_soft"), (T8 + 1.1, "blip_soft"), (T8b, "buzz_down"), (T8b + .05, "pop_low"), (T8b + .5, "whoosh_soft"), (T8b + .95, "blip_soft"), (T8b + 1.4, "blip_soft"),
    (T9, "whoosh_rise"), (T9 + .05, "hit_crunch"), (T9 + .5, "whoosh_soft"), (T9 + 1.0, "blip_soft"), (T9 + 1.5, "whoosh_soft"), (T9 + 2.0, "blip_soft"), (T9 + 2.4, "blip_soft"), (TQ, "pop_low"), (TQ + .2, "pop_8bit"), (TQ + .34, "pop_8bit")] + [(TQ + .5 + .36 * k, "blip_soft") for k in range(8)] + [(T - .35, "whoosh_rise")]; SFX.sort()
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
