"""MD168 군대 버거와 딸기잼 3D(특정 부대가 아닌 개략 식당, 상표 없음). 앞=+X(카메라 쪽), 화면 오른쪽=+Y. 버거는 반지름 1로 만들어 SC_로 줄여 쓴다.
샷: a 잼을 붓는 쪽과 빵을 든 쪽 / b 빵에 잼 바르기(위에서) / c 단짠 한입 / d 치즈가 늘어나며 반으로 / e 잼을 밀어내고 한입 / f 미트볼과 잼, 햄 치즈 샌드위치와 잼 / g 설탕과 소금이 국통에 / i 마주 앉은 두 사람
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_burger.py <샷,…> px3/MD168 [장 번호,…]"""
from assets_px_birds import *
from assets_px_doll import reach
from assets_px_face import face, FACES
from px_food import FM
import assets_px_land as LD
S.M.update({k: c for k, (c, _) in FM.items()})
ss = lambda x, a, b: ease((x - a) / (b - a)); TAU = 2 * math.pi; SC_ = lambda k: Matrix.Scale(k, 4); A_ = lambda *v: np.array(v, float); mix = lambda a, b, u: tuple(x + (y - x) * u for x, y in zip(a, b))
def fix():
    for o in list(bpy.data.objects): o["keep_"] = 1
def mixf(a, b, u):
    A, B = FACES[a], FACES[b]; m = lambda x, y: tuple(p + (q - p) * u for p, q in zip(x, y)); return dict(eL=m(A["eL"], B["eL"]), eR=m(A["eR"], B["eR"]), brow=tuple(m(x, y) for x, y in zip(A["brow"], B["brow"])), mouth=(A if u < .5 else B)["mouth"])

# ---------------- 버거(반지름 1) ----------------
ZB, ZP, ZC = .46, .62, .95                                                                               # 아래 빵 윗면·고기 아랫면·고기 윗면
rad = lambda p: np.hypot(p[..., 0], p[..., 1])
none_ = lambda p: np.full(p.shape[:-1], -9.0)
def bun_low(cut=none_):
    f = lambda p: np.maximum(smin(np.maximum(rad(p) - 1.0 - .02 * vn(p / .5), np.abs(p[..., 2] - .24) - .20), rbox(p, T3(0, 0, .24), (.9, .9, .2), .2) * 0 + 9, .01), cut(p)); g = lambda p: np.maximum(np.maximum(np.sqrt(np.maximum(rad(p) - .80, 0) ** 2 + np.maximum(np.abs(p[..., 2] - .23) - .06, 0) ** 2) - .20 - .020 * (vn(p / .30) - .5), p[..., 2] - ZB + .03), cut(p))
    nets("bl0", lambda p: np.maximum(g(p), p[..., 2] - .15 - .05 * vn(p / .2)), (-1.1, -1.1, 0), (1.1, 1.1, .3), "bunt", .028); nets("bl1", lambda p: np.maximum(g(p), .15 + .05 * vn(p / .2) - p[..., 2]), (-1.1, -1.1, .05), (1.1, 1.1, .5), "buns", .028)
    nets("bl2", lambda p: np.maximum(np.maximum(rad(p) - .97, np.abs(p[..., 2] - ZB + .04) - .035) - .012 * (vn(p / .05) - .5), cut(p) + .01), (-1.05, -1.05, .35), (1.05, 1.05, .52), "crumb", .026); inner("bl3", lambda p: np.sqrt(np.maximum(rad(p) - .80, 0) ** 2 + np.maximum(np.abs(p[..., 2] - .23) - .06, 0) ** 2) - .20, cut, (-1.1, -1.1, 0), (1.1, 1.1, .5))
def inner(nm, d, cut, lo, hi):
    """잘리거나 베어 문 자리에 보이는 빵 속살"""
    if cut is not none_: nets(nm, lambda p: np.maximum(d(p) + .045, cut(p) - .008) - .010 * (vn(p / .045) - .5), lo, hi, "crumb", .024)
def bun_top(cut=none_, face_up=False):
    """위 빵. 원점=잘린 면 가운데, 위로 볼록"""
    R_ = lambda p: np.sqrt((rad(p) / 1.04) ** 2 + (np.maximum(p[..., 2], 0) / .72) ** 2); d = lambda p: np.maximum(np.maximum((R_(p) - 1) * .72 - .016 * (vn(p / .28) - .5), .02 - p[..., 2] + .10 * np.maximum(rad(p) - .9, 0)), cut(p)); ln = lambda p: .17 + .07 * vn(p / .22) + .03 * vn(p / .07)
    nets("bt0", lambda p: np.maximum(d(p), ln(p) - p[..., 2]), (-1.1, -1.1, .1), (1.1, 1.1, .8), "bunt", .026); nets("bt1", lambda p: np.maximum(d(p), p[..., 2] - ln(p)), (-1.1, -1.1, 0), (1.1, 1.1, .34), "buns", .026); nets("bt2", lambda p: np.maximum(np.maximum(rad(p) - .97, np.abs(p[..., 2] - .01) - .025) - .014 * (vn(p / .06) - .5), cut(p) + .01), (-1.05, -1.05, -.06), (1.05, 1.05, .08), "crumb", .026); inner("bt3", lambda p: np.maximum((R_(p) - 1) * .72, .02 - p[..., 2]), cut, (-1.1, -1.1, 0), (1.1, 1.1, .8))
    rn = random.Random(4); k = 0
    while k < 46:
        a, r = rn.uniform(0, TAU), .92 * rn.random() ** .5; x, y = r * math.cos(a), r * math.sin(a)
        if float(cut(A_([x, y, .4]))[0]) > -.06: k += 1; continue
        h = .72 * math.sqrt(max(0, 1 - (r / 1.04) ** 2)); n = V((x / 1.08, y / 1.08, h / .52)).normalized(); M = T3(x, y, h + .004) @ n.to_track_quat("Z", "Y").to_matrix().to_4x4() @ E(0, 0, rn.uniform(0, 360)); nets(f"bs{k}", lambda p, M=M: ell(p, M, (.062, .036, .024)), M.translation - V((.08, .08, .08)), M.translation + V((.08, .08, .08)), "crumb", .016); k += 1
def patty(cut=none_, nm="pt"):
    f = lambda p: np.maximum(np.sqrt(np.maximum(rad(p) - .93 - .05 * vn(p / .3), 0) ** 2 + np.maximum(np.abs(p[..., 2] - (ZP + ZC) / 2) - .05, 0) ** 2) - .115 - .055 * (vn(p / .11) - .5) - .035 * (vn(p / .045) - .5), cut(p))
    w = lambda p: vn(p / .16 + 5) - .50
    nets(nm + "0", lambda p: np.maximum(f(p), w(p)), (-1.2, -1.2, .5), (1.2, 1.2, 1.08), "patty", .024); nets(nm + "1", lambda p: np.maximum(f(p), -w(p) - .01), (-1.2, -1.2, .5), (1.2, 1.2, 1.08), "pattyd", .024)
def slaw(cut=none_, n=210, seed=3, z=ZB, h=.15, r1=1.06, nm="sl"):
    """가늘게 썬 양배추·당근 + 마요네즈"""
    rn = random.Random(seed); G_ = {"slaw": ([], []), "slaw2": ([], []), "mayo": ([], [])}
    for k in range(n):
        a = rn.uniform(0, TAU); r = r1 * rn.random() ** .33; x, y = r * math.cos(a), r * math.sin(a)
        if float(cut(A_([x, y, .5]))[0]) > -.05: continue
        c = "slaw2" if k % 6 == 0 else "mayo" if k % 4 == 1 else "slaw"; vs, fs = G_[c]; L_ = rn.uniform(.16, .34); b = rn.uniform(0, TAU); zz = z + rn.uniform(.01, h); w = rn.uniform(.022, .040); cu = rn.uniform(-2.5, 2.5); dr = -.16 * max(0, r - .92) / .14
        for q in range(6): u = q / 5; an = b + cu * (u - .5); px_, py = x + (u - .5) * L_ * math.cos(an), y + (u - .5) * L_ * math.sin(an); nx, ny = -math.sin(an) * w, math.cos(an) * w; zq = zz + .05 * math.sin(u * 3.14 + k) + dr * u; vs += [(px_ - nx, py - ny, zq), (px_ + nx, py + ny, zq + .012), (px_ + nx, py + ny, zq - .030), (px_ - nx, py - ny, zq - .036)]; i = len(vs) - 8; fs += [] if q == 0 else [(i + j, i + (j + 1) % 4, i + 4 + (j + 1) % 4, i + 4 + j) for j in range(4)]
    for c, (vs, fs) in G_.items(): vs and mesh(nm + c, vs, fs, c)
def cheese(u=1.0, cut=none_, nm="ch"):
    """고기 위에서 녹아내리는 네모 치즈. u=녹은 정도(늘어진 길이)"""
    def f(p):
        r = rad(p); a = np.arctan2(p[..., 1], p[..., 0]); q = np.abs(np.cos(2 * (a - .5))); ed = .99 + .22 * q ** 4; z0 = ZC + .045 + .02 * vn(p / .3); zs = z0 - np.maximum(r - .93, 0) * 1.0; top = np.maximum(np.abs(p[..., 2] - zs) - .036, r - 1.03); L_ = u * (.05 + .30 * np.clip(q, 0, 1) ** 5 + .17 * np.clip(np.sin(a * 7 + 1), 0, 1) ** 3); side = np.maximum(np.maximum(np.abs(r - 1.045 - .03 * vn(p / .2)) - .036, p[..., 2] - z0 + .01), z0 - L_ - p[..., 2]); return np.maximum(smin(top, side, .05), cut(p))
    nets(nm, f, (-1.25, -1.25, .45), (1.25, 1.25, 1.10), "chz", .020)
def ham_(cut=none_): nets("hm", lambda p: np.maximum(np.maximum(np.abs(p[..., 2] - ZC - .10 - .05 * np.sin(np.arctan2(p[..., 1], p[..., 0]) * 9) * np.clip(rad(p) - .6, 0, 1) * 2) - .024, rad(p) - 1.06 - .04 * np.sin(np.arctan2(p[..., 1], p[..., 0]) * 5)), cut(p)), (-1.15, -1.15, .9), (1.15, 1.15, 1.2), "ham", .024)
DR = [(-.35, .62, .095), (.10, .44, .080), (.55, .78, .100), (-.85, .40, .085), (1.05, .36, .080), (-1.35, .55, .090), (1.55, .50, .090), (2.3, .3, .08), (3.2, .3, .08), (-2.3, .3, .08)]                            # (각도, 흘러내린 길이, 굵기). 각도 0=카메라 쪽
def jam(M, k, z=ZC + .16, r=.90, u=1.0, t=0.0, src=None, cut=none_, nm="jm", th=.085, lump=.05):
    """흐르는 잼: 윗면 웅덩이 + 옆으로 흘러내리는 방울 + 붓는 줄기(src=줄기 시작점, 버거 좌표). M·k=버거 자리와 크기"""
    B = M @ SC_(k); zt = z + .03; D = [(a, max(0, L_ * u * (1 + .10 * math.sin(t * 2 + j * 1.9))), w) for j, (a, L_, w) in enumerate(DR)]
    def f(p_):
        p = loc(p_, B); rr = rad(p); an = np.arctan2(p[..., 1], p[..., 0]); rr_ = r * (.93 + .07 * np.sin(an * 5 + .6) + .04 * np.sin(an * 11)); d = np.sqrt(np.maximum(rr - rr_, 0) ** 2 + np.maximum(np.abs(p[..., 2] - z) - .01, 0) ** 2) - th
        for a, L_, w in D:
            if L_ > .04: c, s = math.cos(a), math.sin(a); d = smin(d, cone(p, A_(.82 * c, .82 * s, z + .01), A_(1.13 * c, 1.13 * s, z - .05), w, w), .07); d = smin(d, cone(p, A_(1.13 * c, 1.13 * s, z - .05), A_(1.16 * c, 1.16 * s, z - .05 - L_), w * .80, w * 1.15), .05)
        if src is not None:
            s0 = A_(*src); m = A_(.02 * math.sin(t * 5), .03 * math.sin(t * 4), z + .10); q = s0 + (m - s0) * .5 + A_(0, .025 * math.sin(t * 7), 0); d = smin(d, np.minimum(cone(p, s0, q, .105, .070), cone(p, q, m, .070, .115)) - .012 * np.sin(p[..., 2] * 16 + t * 14), .09); d = smin(d, ell(p, T3(0, 0, z + .07), (.34, .34, .10)), .10)
        d = d - lump * np.clip(vn(p / .17 + 3) - .52, 0, 1) * (rr < 1.05); return np.maximum(d, cut(p)) * k
    lo, hi = A_(-1.35, -1.35, z - .95), A_(1.35, 1.35, z + .25)
    if src is not None: lo, hi = np.minimum(lo, A_(*src) - .2), np.maximum(hi, A_(*src) + .15)
    C_ = np.array([tuple(B @ V((x, y, zz))) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for zz in (lo[2], hi[2])]); nets(nm, f, C_.min(0), C_.max(0), "jam", .030 * k)
    rn = random.Random(12)                                                                               # 딸기 씨와 과육: 피처럼 보이지 않게
    for j in range(40):
        if j % 3 == 2 and L_sum(D): a, L_, w = D[j % 7]; aa = a + rn.uniform(-.05, .05); zz = z - .05 - L_ * rn.uniform(.05, .95); P_ = A_(1.16 * math.cos(a), 1.16 * math.sin(a), zz) + w * 1.10 * A_(math.cos(aa * 1.0 + rn.uniform(-.8, .8)), math.sin(aa + rn.uniform(-.8, .8)), 0) if L_ > .2 else None
        else: aa, rr_ = rn.uniform(0, TAU), .84 * rn.random() ** .5; P_ = A_(rr_ * math.cos(aa), rr_ * math.sin(aa), z + th + .020)
        if P_ is None or float(cut(A_([P_[0], P_[1], .9]))[0]) > -.05: continue
        bx(f"{nm}s{j}", B @ T3(*P_) @ E(rn.uniform(0, 90), 0, rn.uniform(0, 180)), (.034 * k, .020 * k, .020 * k), "seed", .004 * k)
    H_ = [(.42, .30, .10), (.50, -.16, .07), (.30, .55, .06), (.22, -.52, .07)] + [(1.17 * math.cos(a + .05), 1.17 * math.sin(a + .05), -.10 - L_ * .55) for a, L_, w in D[:7] if L_ > .2]                                          # 반짝임: 윗면 둘, 방울마다 하나
    for j, (x, y, dz) in enumerate(H_):
        if float(cut(A_([x, y, .9]))[0]) > -.05: continue
        side = math.hypot(x, y) > 1; Q_ = B @ (T3(x, y, z + dz) @ E(0, 0, math.degrees(math.atan2(y, x))) @ T3(.060, .03, 0) if side else T3(x, y, z + .088)); nets(f"{nm}h{j}", lambda p, Q_=Q_: ell(p, Q_, (.030, .022, .085) if side else (.030, .10, .014)) * k, Q_.translation - V((.12, .12, .12)) * k, Q_.translation + V((.12, .12, .12)) * k, "jamh", .014 * k)
def L_sum(D): return sum(q[1] for q in D) > .5
def kit(cut=none_, tag_="", hm=True):
    group("low" + tag_, lambda: (bun_low(cut), slaw(cut))); group("meat" + tag_, lambda: (patty(cut), cheese(1, cut), hm and ham_(cut))); group("top" + tag_, lambda: bun_top(cut))
def burger(M, k, tag_="", top=True, gap=0.0):
    B = M @ SC_(k); put("low" + tag_, B); put("meat" + tag_, B); top and put("top" + tag_, B @ T3(0, 0, ZC + .20 + gap))
def hand(nm, M, sl="uni", s=1.0, L_=.9):
    """장갑손(원점=손바닥 가운데, +X=손끝, -X로 소매가 화면 밖까지)"""
    nets(nm + "h", lambda p: smin(smin(ell(p, M @ T3(.01, 0, 0), (.098, .078, .060)), ell(p, M @ T3(.03, .070 * s, .006) @ E(0, 0, 40 * s), (.058, .030, .032)), .025), ell(p, M @ T3(-.07, 0, 0), (.07, .058, .055)), .04) - .004 * vn(p / .04), M.translation - V((.22,) * 3), M.translation + V((.22,) * 3), "skind", .010)
    a, b = M @ V((-.10, 0, 0)), M @ V((-L_, 0, 0)); rod(nm + "c", M @ V((-.145, 0, 0)), M @ V((-.10, 0, 0)), .092, sl, .088, 18); nets(nm + "s", lambda p: cone(p, A_(*a), A_(*b), .080, .125) - .016 * np.abs(vn(p / A_(.05, .05, .05)) - .5) * 2 + .006, np.minimum(A_(*a), A_(*b)) - .16, np.maximum(A_(*a), A_(*b)) + .16, sl, .016)

# ---------------- 식당 ----------------
WX = -3.2
def hall(wy=-.9, ww=1.15, sky="winl", wall="crumb", dado="denim", w=4.8, x1=3.4, tables=True, pots=True):
    """장병 식당(개략): 바둑판 바닥, 큰 창, 긴 식탁, 배식대의 국통"""
    n = int((x1 - WX) / .5) + 1
    for i in range(n):
        for j in range(-9, 10): bx(f"fl{i}_{j}", T3(WX + .25 + i * .5, j * .5, -.03), (.245, .245, .03), ("tile", "steel")[(i + j) % 2], .010)
    z0, z1 = 1.25, 2.95
    for nm, (y0, y1, a, b) in dict(l=(-w, wy - ww, 0, 4.4), r=(wy + ww, w, 0, 4.4), u=(wy - ww, wy + ww, z1, 4.4), d=(wy - ww, wy + ww, 0, z0)).items(): bx("w" + nm, T3(WX, (y0 + y1) / 2, (a + b) / 2), (.05, (y1 - y0) / 2, (b - a) / 2), wall, 0)
    bx("dd", T3(WX + .07, 0, .55), (.04, w, .55), dado, .01); bx("dr", T3(WX + .11, 0, 1.12), (.07, w, .045), "cream", .01); [bx(f"dv{k}", T3(WX + .12, -w + .62 * k, .55), (.014, .018, .53), "cream", 0) for k in range(int(2 * w / .62) + 1)]
    if sky: bx("sk", T3(WX - .9, wy, 2.1), (.02, ww + 1.2, 1.5), sky, 0)
    for s in (-1, 1): bx(f"wv{s}", T3(WX + .04, wy + s * ww, (z0 + z1) / 2), (.10, .055, (z1 - z0) / 2 + .06), "cream", .01)
    for z in (z0, z1): bx(f"wh{z}", T3(WX + .04, wy, z), (.11, ww + .08, .055), "cream", .01)
    for y in (-1 / 3, 1 / 3): bx(f"wm{y}", T3(WX + .02, wy + ww * y, (z0 + z1) / 2), (.04, .028, (z1 - z0) / 2), "cream", .005)
    bx("wn", T3(WX + .02, wy, 2.3), (.035, ww, .024), "cream", .005); bx("ws", T3(WX + .20, wy, z0 - .06), (.22, ww + .14, .035), "wood", .01)
    if pots:
        cy = wy + ww + 1.25 if wy < 0 else wy - ww - 1.25; bx("ct", T3(WX + .55, cy, .92), (.42, 1.05, .04), "steel", .02); bx("cb", T3(WX + .55, cy, .45), (.38, 1.0, .44), "teal", .02)
        for k, (dy, r, h) in enumerate(((-.55, .30, .46), (.20, .25, .36), (.72, .18, .28))): rod(f"po{k}", (WX + .55, cy + dy, .96), (WX + .55, cy + dy, .96 + h), r, "steel", r * 1.03, 24); rod(f"pl{k}", (WX + .55, cy + dy, .96 + h), (WX + .55, cy + dy, 1.0 + h), r * 1.07, "steel", r * .9, 24); rod(f"pk{k}", (WX + .55, cy + dy, 1.0 + h), (WX + .55, cy + dy, 1.05 + h), .035, "gun", None, 10)
        bx("sh", T3(WX + .25, cy, 2.25), (.20, 1.0, .03), "wood", .01); [rod(f"bw{k}", (WX + .27, cy - .8 + .32 * k, 2.28), (WX + .27, cy - .8 + .32 * k, 2.28 + .10 + .05 * (k % 3)), .09, ("cream", "tile", "red")[k % 3], .13, 16) for k in range(6)]
    if tables:
        for k, x in enumerate((-1.9,)): bx(f"tb{k}", T3(x, 0, .78), (.34, w, .035), "buns", .02); [bx(f"tl{k}{y}", T3(x, y, .38), (.05, .05, .38), "steel", .01) for y in (-2, 0, 2)]
def table(x=1.2, z=.88, hx=.55, w=3.0, c="wood"):
    for k in range(5): bx(f"tt{k}", T3(x - hx + hx * (2 * k + 1) / 5, 0, z - .03), (hx / 5 - .006, w, .03), c, .010)
    bx("te", T3(x + hx, 0, z - .07), (.02, w, .05), "gravy", .01)
def spoon_kit():
    def s(): nets("so", lambda p: np.maximum(np.abs(ell(p, T3(0, 0, 0), (.135, .100, .055))) - .010, p[..., 2] - .012), (-.16, -.13, -.08), (.16, .13, .03), "steel", .010); tube("sh", [(-.125, 0, .005), (-.20, 0, .035), (-.34, 0, .075), (-.52, 0, .085)], [.020, .015, .016, .024], "steel", 10)
    group("spoon", s)
    def j(): nets("sj", lambda p: smin(ell(p, T3(0, 0, .0), (.120, .088, .046)), ell(p, T3(.01, 0, .035), (.080, .062, .040)), .03) - .010 * vn(p / .05), (-.14, -.11, -.06), (.14, .11, .10), "jam", .010); nets("sg", lambda p: ell(p, T3(.03, .025, .072), (.030, .016, .010)), (-.02, -.02, .05), (.08, .06, .10), "jamh", .006)
    group("sjam", j)
    def jar():                                                                                           # 잼 단지(상표 없음): 잼 덩이 + 유리 테 + 뚜껑 천
        nets("ja", lambda p: np.maximum(np.hypot(p[..., 0], p[..., 1]) - .150 - .004 * vn(p / .06), np.abs(p[..., 2] - .15) - .135), (-.17, -.17, 0), (.17, .17, .30), "jam", .013); rod("jb", (0, 0, 0), (0, 0, .03), .165, "glass", None, 28); rod("jc", (0, 0, .285), (0, 0, .315), .165, "glass", .150, 28); rod("jd", (0, 0, .315), (0, 0, .36), .150, "red", .145, 28); [bx(f"jh{k}", T3(.152 * math.cos(a), .152 * math.sin(a), .17) @ E(0, 0, math.degrees(a)), (.006, .012, h), "jamh", .002) for k, (a, h) in enumerate(((.55, .08), (.78, .05)))]
        bx("jl", T3(.160, -.02, .14), (.008, .085, .055), "cream", .003); nets("jr", lambda p: smin(ell(p, T3(.170, -.02, .145), (.012, .034, .030)), ell(p, T3(.170, -.02, .122), (.012, .018, .024)), .01), (.15, -.07, .08), (.19, .03, .19), "red", .006); nets("jq", lambda p: ell(p, T3(.172, -.02, .176), (.010, .026, .008)), (.15, -.06, .16), (.19, .02, .19), "leaf", .005)
    group("jar", jar)
HA = dict(hat="hair", nape=-.10, face="none", cargo=False)

# a) 왼쪽은 잼을 붓고 오른쪽은 위 빵을 든 채 얼어붙는다
CA = ((4.25, 0, 1.62), (0, 0, 1.16), 62); BA = T3(1.25, 0, .90); KA = .315
def s_a(n=42):
    hall(-.2, 1.25, None); table(1.50, .88, .85); bx("tf", T3(2.33, 0, .55), (.02, 3, .30), "wood", .01); kit(); spoon_kit(); rod("pl", (1.25, 0, .88), (1.25, 0, .90), .40, "cream", .47, 40); rod("pm", (1.25, 0, .900), (1.25, 0, .903), .36, "tile", None, 40); put("jar", T3(.95, -.62, .88) @ SC_(.9)); [LD.pine(-9 - 2 * k, -5 + 2.2 * k, -1.2, 5.5 + k % 2, 30 + k, "leaf") for k in range(5)]; fix()
    def build(p, i):
        w = math.sin(TAU * p); w2 = math.sin(TAU * p * 2); sp = V((1.25 + .01 * w2, -.03 + .03 * w, 1.50 + .02 * w2)); burger(BA, KA, top=False)
        M = T3(.05, -.47, .20) @ E(0, 0, 16); hd = sp + V((-.10, -.42, .09)); q = person("j", reach(pose(head=(3 + 2 * w, -5, 12), hip=(8, 0, 0), hl=(.1, .2, 1.0)), M, hr=hd), {**HA, "top": "uni"}, (), M); face(q, nm="fj", eL=(1.06, .24, .22, .022, -.028, .027), eR=(1.06, .24, .22, .022, -.028, .027), brow=((-.30, .030), (-.30, .030)), mouth="smile")
        h_ = q["hr"]; d = (sp - h_); Ms = Matrix.Translation(sp) @ E(0, 0, math.degrees(math.atan2(d.y, d.x))) @ E(0, 22 + 4 * w2, 0); put("spoon", Ms); put("sjam", Ms); tip = Ms @ V((.10, 0, -.01)); jam(BA, KA, t=TAU * p * 1.0, src=tuple((BA @ SC_(KA)).inverted() @ tip))
        M2 = T3(.0, .50, .20) @ E(0, 0, -14); tr = V((.62, .46 + .012 * w2, 1.06 + .01 * w2)); q2 = person("n", pose(head=(4, 6 + 2 * w, -6), hip=(-3, 0, 0), hl=(.34, .30, 1.12), hr=(.34, -.06, 1.12), el=(0, 1, -.4), er=(0, -1, -.6), gl=(1, 0, .4), gr=(1, 0, .4)), {**HA, "top": "khaki"}, (), M2); face(q2, "shock", nm="fn", look=(-.026, -.026 + .004 * w2)); c = (q2["hl"] + q2["hr"]) / 2 + V((.16, .02, .0)); put("top", Matrix.Translation(c) @ E(4 * w2, 14, 0) @ SC_(.285))
        return dict(a=dict(j=q["head"], n=q2["head"], jam=BA @ V((.3, 0, .36))))
    return loop(n, build, CA, sun=(.75, .95, .85), amb=.20, pow=3.1)

# b) 위에서: 빵 안쪽에 딸기잼을 쓱쓱
CB = ((1.25, .02, 2.55), (.10, .0, .30), 66)
def tray(M):
    """스테인리스 식판: 칸 다섯"""
    bx("ty", M @ T3(0, 0, .0), (.50, .72, .012), "steel", .01); [bx(f"tr{k}", M @ T3(x, y, .022), h, "steel", .010) for k, (x, y, h) in enumerate(((.49, 0, (.014, .72, .022)), (-.49, 0, (.014, .72, .022)), (0, .71, (.50, .014, .022)), (0, -.71, (.50, .014, .022)), (-.17, 0, (.012, .71, .018)), (-.33, -.22, (.16, .012, .018)), (-.33, .24, (.16, .012, .018))))]
def s_b(n=32):
    table(.1, .20, 1.2, 3.0); kit(); spoon_kit(); W_ = T3(.0, .0, .222); tray(W_); put("jar", T3(-.56, .60, .20) @ SC_(.85))
    B0 = W_ @ T3(.14, -.06, .012) @ SC_(.305); group("half", lambda: bun_low()); put("half", B0); put("meat", W_ @ T3(-.06, .56, -.17) @ SC_(.25)); slaw(nm="hs", n=1) if 0 else None
    o0 = set(bpy.data.objects); slaw(n=230, seed=8, z=0, h=.34, r1=.8, nm="hp"); M_ = W_ @ T3(-.33, 0, .012) @ SC_(.17); [setattr(o, "matrix_world", M_ @ o.matrix_world) for o in bpy.data.objects if o not in o0]
    rod("mk", W_ @ V((-.33, -.47, .012)), W_ @ V((-.33, -.47, .13)), .115, "cream", .145, 28); rod("ml", W_ @ V((-.33, -.47, .118)), W_ @ V((-.33, -.47, .122)), .132, "mayo", None, 28); nets("eg", lambda p: smin(ell(p, W_ @ T3(-.33, .48, .020), (.13, .17, .016)), ell(p, W_ @ T3(-.30, .42, .018), (.11, .12, .014)), .03) - .006 * vn(p / .06), W_ @ V((-.5, .26, -.02)), W_ @ V((-.16, .69, .08)), "mayo", .010); nets("ey", lambda p: ell(p, W_ @ T3(-.32, .47, .034), (.062, .062, .034)), W_ @ V((-.42, .38, 0)), W_ @ V((-.22, .56, .09)), "chz", .008); fix()
    PT = [(-.62, -.42), (-.50, .50), (-.22, -.74), (-.06, .78), (.20, -.76), (.36, .68), (.58, -.48), (.66, .30)]; L_ = [0]
    for a, b in zip(PT, PT[1:]): L_.append(L_[-1] + math.dist(a, b))
    def at(u): s = u * L_[-1]; k = next(j for j in range(1, len(L_)) if s <= L_[j] + 1e-9); q = (s - L_[k - 1]) / (L_[k] - L_[k - 1]); return mix(PT[k - 1], PT[k], q)
    def build(p, i):
        u = max(.02, min(1, i / 26)); N_ = 46; P = [at(u * j / N_) for j in range(N_ + 1)]; z = ZB + .02; I_ = B0.inverted(); e = P[-1]
        def f(p_):
            q = loc(p_, B0); d = np.full(q.shape[:-1], 9.0)
            for a, b in zip(P[::3], P[3::3] + [P[-1]]): d = smin(d, cone(q, A_(*a, z), A_(*b, z), .150, .150), .06)
            d = smin(d, ell(q, T3(e[0] + .03, e[1], z + .06), (.24, .20, .15)), .08) if i < 27 else d; zz = np.abs(q[..., 2] - z - .03) - .055 - .05 * (vn(q / .16) - .4) - .020 * np.sin(q[..., 0] * 24 + 3 * np.sin(q[..., 1] * 3)); return np.maximum(np.maximum(d, rad(q) - .95), np.maximum(zz, -9)) * .305
        nets("jb", f, B0 @ V((-1, -1, .3)), B0 @ V((1, 1, .9)), "jam", .0085)
        for j, a in enumerate(P[2:-3:5]): Q_ = B0 @ T3(a[0] + .03, a[1] + .05, z + .115) @ E(0, 0, 20 * j); nets(f"jg{j}", lambda p, Q_=Q_: ell(p, Q_, (.030, .085, .016)) * .305, Q_.translation - V((.04,) * 3), Q_.translation + V((.04,) * 3), "jamh", .005)
        lift = ss(i, 26, 31); tp = B0 @ V((e[0], e[1], z + .17 + .9 * lift)); Ms = Matrix.Translation(tp) @ E(0, 0, 222 + 16 * math.sin(i * .8)) @ E(0, 16, 0) @ SC_(.92); put("spoon", Ms); put("sjam", Ms @ T3(0, 0, .01)); hp = Ms @ V((-.50, 0, .09)); hand("hd", Matrix.Translation(hp) @ E(0, 0, 222 + 8 * math.sin(i * .8)) @ E(0, 22, 0) @ T3(-.03, 0, .02), "uni", -1)
        return dict(a=dict(jam=tp, bun=B0 @ V((0, .6, .5))), cam=(mix(CB[0], (1.02, 0, 2.20), ss(i, 0, 30)), CB[1], 66))
    return loop(n, build, CB, sun=(-.25, 1.0, .75), amb=.20, pow=3.1)

def bitef(x=.95, r=.50):
    """한입 베어 문 자국(카메라 반대쪽이 아니라 -X쪽, 얼굴 쪽)"""
    C_ = [(-x, 0, .42), (-x + .12, .42, .30), (-x + .12, -.42, .30), (-x + .05, .2, .33), (-x + .05, -.2, .33)]; return lambda p: np.max([rr - np.hypot(p[..., 0] - a, p[..., 1] - b) for a, b, rr in C_], axis=0)
def cheeks(q, l, r, nm="ck"):
    """볼록한 볼"""
    U = q["U"]
    for s, k in ((1, l), (-1, r)):
        if k > .05: C_ = q["Mh"] @ T3(.155 * U, s * .135 * U, -.115 * U); nets(f"{nm}{s}", lambda p, C_=C_, k=k: ell(p, C_, (.070 * U * k ** .5, .085 * U * k ** .5, .075 * U * k ** .5)), C_.translation - V((.2,) * 3), C_.translation + V((.2,) * 3), "skind", .010)
def blob(q, c, y, z, r_, nm="b1"):
    """얼굴에 묻은 잼"""
    U = q["U"]; C_ = q["Mh"] @ T3(.205 * U, y * U, z * U); nets("fb" + nm, lambda p: ell(p, C_, (.030 * U, r_ * U, r_ * U * .85)), C_.translation - V((.08,) * 3), C_.translation + V((.08,) * 3), c, .006)
def trees(wy, n=5, h=5.0):
    """창밖 나무(하늘과 먼 산은 2D에서)"""
    [LD.pine(-9 - 2 * (k % 3), wy - 4 + 8 * k / (n - 1), -1.6, h + k % 2, 30 + k, "leaf") for k in range(n)]
# c) 단짠 한입: 기대 → 덥석 → 황홀
CC = ((3.35, -.75, 1.30), (.10, -.02, 1.13), 64)
def s_c(n=32):
    hall(.5, 1.2, None); trees(.5); kit(); kit(bitef(), "b"); spoon_kit(); table(.95, .72, .32); put("jar", T3(.92, .52, .72) @ SC_(.85)); fix(); BT_ = 10
    def build(p, i):
        ap = ss(i, 2, BT_ - 1); dn = ss(i, BT_ + 3, BT_ + 9); ch = (i - BT_ - 2) * .9; cw = math.sin(ch) * (i > BT_ + 2); k = .165; c = V((.56 - .10 * ap + .04 * dn, 0, .97 + .10 * ap - .17 * dn)); M = T3(0, 0, 0)
        q = person("s", reach(pose(head=(-4 + 9 * ap - 12 * dn + 2.5 * cw, 7 * dn * math.sin(i * .35), 3 * math.sin(i * .3)), hip=(3 + 5 * ap - 6 * dn, 0, 0), el=(-.1, 1, -.7), er=(-.1, -1, -.7), gl=(.6, -1, .2), gr=(.6, 1, .2)), M, hl=c + V((0, .19, 0)), hr=c + V((0, -.19, 0))), {**HA, "top": "uni"}, (), M)
        if i < BT_ - 1: face(q, eL=(1.30, .0, .10, 0, -.030, .034), eR=(1.30, .0, .10, 0, -.030, .034), brow=((-.30, .040), (-.30, .040)), mouth="O")
        elif i < BT_ + 3: face(q, "sleep", brow=((.30, .0), (.30, .0)), mouth=None)
        else: face(q, "sleep", mouth="smile", brow=((-.34, .045), (-.34, .045))); cheeks(q, .55 + .45 * max(0, cw), .55 + .45 * max(0, -cw)); blob(q, "jam", -.075, -.128, .022); blob(q, "jam", -.060, -.160, .013, "b2")
        tg = "" if i < BT_ + 1 else "b"; Mb = Matrix.Translation(c - V((0, 0, .15))) @ E(0, -4 + 12 * dn, 0); burger(Mb, k, tg, gap=.04 * (i < BT_)); jam(Mb, k, u=.75, t=i * .25, cut=bitef() if tg else none_, r=.98, th=.07); return dict(a=dict(h=q["head"], b=c), cam=(mix(CC[0], (2.85, -.62, 1.26), ss(i, BT_ + 1, 28)), mix(CC[1], (.10, -.02, 1.15), ss(i, BT_, 28)), 64))
    return loop(n, build, CC, sun=(.55, 1.0, .55), amb=.20, pow=3.2)

def strand(nm, pt, rs, c, m=10):
    """좌우로 늘어진 가닥(고리 방향을 고정해 가운데가 꼬여 뾰족해지지 않는다)"""
    vs = [tuple(q + V((w * 1.25 * math.cos(TAU * j / m), 0, w * .8 * math.sin(TAU * j / m)))) for q, w in zip(pt, rs) for j in range(m)]; n = len(pt)
    mesh(nm, vs, [(k * m + j, k * m + (j + 1) % m, (k + 1) * m + (j + 1) % m, (k + 1) * m + j) for k in range(n - 1) for j in range(m)], c, True)
# d) 반으로 쪼개면 치즈가 쭈욱
CD = ((2.45, .0, .74), (0, 0, .56), 62)
def s_d(n=32):
    half = lambda s: (lambda p: -s * p[..., 1] + .03 * np.sin(p[..., 2] * 19 + p[..., 0] * 6) + .03 * (vn(p / .12) - .5)); [kit(half(s), "LR"[s > 0], True) for s in (-1, 1)]; table(0, .20, .75); WXb = -2.2
    for k in range(9): bx(f"kw{k}", T3(WXb, -2 + .5 * k, 1.2), (.05, .24, 1.6), ("denim", "asph")[k % 2], .01)
    bx("kc", T3(WXb + .6, 0, .55), (.45, 3, .04), "steel", .01); [rod(f"kp{k}", (WXb + .6, y, .78), (WXb + .6, y, .78 + h), r, "steel", r * 1.05, 24) for k, (y, r, h) in enumerate(((-.80, .28, .34), (.78, .32, .26)))]; bx("kb", T3(WXb + .35, 0, 1.62), (.05, 1.4, .02), "gun", .01); [(rod(f"ku{k}", (WXb + .36, y, 1.62), (WXb + .36, y, 1.30), .012, "steel"), rod(f"kv{k}", (WXb + .36, y, 1.30), (WXb + .36, y, 1.24), .07, "steel", .04, 14)) for k, y in enumerate((-1.1, -.7, .55, 1.0))]; fix(); k = .285
    def build(p, i):
        o = ss(i, 3, 20); g = .030 + .135 * o; tl = 20 * o; out = {}
        for s in (-1, 1):
            M = T3(.02 * math.sin(i * 1.1) * (i < 6), s * g, .22 + .07 * o) @ E(s * -9 * o, 0, s * 30 * o); burger(M, k, "LR"[s > 0]); hand(f"h{s}", M @ T3(.06, s * .34, .17) @ E(0, 0, -90 * s) @ E(-20 * s, 0, 0) @ T3(-.02, 0, 0), "khaki", s, .8)
        R0, R1 = [T3(0, s * g, .22 + .07 * o) @ E(s * -9 * o, 0, s * 30 * o) @ SC_(k) for s in (-1, 1)]; rn = random.Random(6)
        for j in range(8):
            x = -.70 + .20 * j + rn.uniform(-.05, .05); z = ZC + .05 + rn.uniform(-.02, .05); a, b = R0 @ V((x, -.03, z)), R1 @ V((x, .03, z)); D_ = (b - a).length; sg = .02 * o + .10 * o * rn.random(); r0 = .030 - .006 * rn.random(); mn = r0 * (1 - o * rn.uniform(.40, .66)); br = rn.choice((24, 27, 99, 99, 99))
            pt = [a.lerp(b, q / 10) - V((0, 0, sg * math.sin(math.pi * q / 10) * (1 + .1 * math.sin(i * .9 + j)))) for q in range(11)]; rs = [mn + (r0 * 1.5 - mn) * abs(2 * q / 10 - 1) ** 3 for q in range(11)]
            if i < br: strand(f"cs{j}", pt, rs, "chz")
            else:
                e = min(1, (i - br) / 3)
                for nm, e0, v in (("a", a, 1), ("b", b, -1)): L_ = .10 * (1 - .4 * e); tube(f"cs{j}{nm}", [e0 + V((0, v * .035 * q / 4, -L_ * (q / 4))) for q in range(5)], [.030, .020, .015, .014, .020], "chz", 9)
        return dict(a=dict(mid=V((0, 0, .50)), l=R0 @ V((0, -.5, 1.0)), r=R1 @ V((0, .5, 1.0))), cam=(mix(CD[0], (2.20, 0, .84), ss(i, 4, 31)), CD[1], 62))
    return loop(n, build, CD, sun=(.75, .85, .50), amb=.11, pow=3.5)

# e) 잼 단지는 저리 가라, 고기 맛 그대로 한입(아래에서 올려다봄)
CE = ((3.0, .62, .90), (.05, .06, 1.13), 62)
def s_e(n=32):
    hall(-1.1, 1.0, None); trees(-1.8); kit(); kit(bitef(), "b"); spoon_kit(); table(.95, .72, .32); fix(); BT_ = 17
    def build(p, i):
        ps = ss(i, 2, 9); ap = ss(i, 11, BT_ - 1); dn = ss(i, BT_ + 3, BT_ + 8); ch = (i - BT_ - 2) * .9; cw = math.sin(ch) * (i > BT_ + 2); k = .165; jy = .10 + .42 * ps; M = T3(0, 0, 0); two_ = ss(i, 9, 13)
        c = V(mix((.50, -.22, .98), (.56 - .10 * ap + .04 * dn, 0, .97 + .10 * ap - .17 * dn), two_)); hl_ = V(mix((.60, jy - .17, .92), c + V((0, .19, 0)), two_))
        q = person("s", reach(pose(head=(-2 + 9 * ap - 12 * dn + 2.5 * cw, -6 * dn, 16 * (1 - ss(i, 7, 12))), hip=(3 + 4 * ap - 6 * dn, 0, 0), el=(-.1, 1, -.7), er=(-.1, -1, -.7), gl=(.8, .8 * (1 - two_) - two_, .2), gr=(.5, 1, .2)), M, hl=hl_, hr=c + V((-.02, -.19, 0))), {**HA, "top": "khaki"}, (), M)
        if i < 11: face(q, "glare", look=(.030, -.028))
        elif i < BT_ + 3: face(q, "sleep", brow=((.34, .0), (.34, .0)), mouth="O" if i < BT_ - 1 else None)
        else: face(q, "smug", look=(-.010, .004)); cheeks(q, .55 + .45 * max(0, cw), .55 + .45 * max(0, -cw))
        put("jar", T3(.68, jy, .72) @ E(-9 * ps * (1 - ps) * 4, 0, 0) @ SC_(.85)); burger(Matrix.Translation(c - V((0, 0, .15))) @ E(0, -4 + 12 * dn, 0), k, "" if i < BT_ + 1 else "b"); return dict(a=dict(h=q["head"], jar=V((.68, jy, 1.0))), cam=(mix(CE[0], (2.62, .30, .98), ss(i, 9, 28)), CE[1], 62))
    return loop(n, build, CE, sun=(.45, -1.0, .60), amb=.17, pow=3.3)

# f) 미트볼 접시에서 샌드위치 접시로
CF = ((3.15, -.60, 1.78), (.55, -.60, .98), 62)
def s_f(n=50):
    hall(.0, 1.5, None, "buns", "plum", pots=False); trees(0); table(.75, .80, .60, 3.0); spoon_kit(); rn = random.Random(3)
    for s in (-1, 1): rod(f"d{s}", (.80, s * .58, .80), (.80, s * .58, .825), .34, "cream", .43, 40); rod(f"e{s}", (.80, s * .58, .822), (.80, s * .58, .828), .33, "tile", None, 40)
    nets("gv", lambda p: smin(ell(p, T3(.86, -.66, .835), (.21, .20, .022)), ell(p, T3(.94, -.52, .835), (.13, .14, .018)), .05) - .008 * vn(p / .06), (.5, -1, .8), (1.2, -.25, .88), "gravy", .010); BL = [(.98, -.74, .895), (.90, -.56, .895), (.80, -.76, .895), (1.04, -.58, .895), (.74, -.60, .895), (.90, -.67, 1.005)]
    for k, (x, y, z) in enumerate(BL): nets(f"mb{k}", lambda p, x=x, y=y, z=z: np.linalg.norm(p - A_(x, y, z), axis=-1) - .078 - .020 * (vn(p / .030 + k) - .5) - .010 * vn(p / .012), A_(x, y, z) - .11, A_(x, y, z) + .11, ("patty", "gravy")[k % 2], .0075); nets(f"mg{k}", lambda p, x=x, y=y, z=z: ell(p, T3(x + .035, y + .030, z + .070), (.022, .026, .008)), A_(x, y, z), A_(x + .08, y + .08, z + .1), "crumb", .006)
    nets("ms", lambda p: ell(p, T3(.62, -.72, .86), (.13, .15, .11)) - .030 * (vn(p / .06) - .4), (.4, -.95, .8), (.8, -.5, 1.02), "mayo", .011)
    def dish(y, x=1.05, r=.13, s=5):
        rod(f"jd{y}", (x, y, .80), (x, y, .90), r * .72, "cream", r, 28); nets(f"jj{y}", lambda p: ell(p, T3(x, y, .905), (r * .9, r * .9, .040)) - .016 * vn(p / .035 + s), (x - r, y - r, .86), (x + r, y + r, .98), "jam", .008); [nets(f"jk{y}{k}", lambda p, a=a: ell(p, T3(x + .05 * math.cos(a), y + .06 * math.sin(a), .950), (.014, .026, .008)), (x - .1, y - .1, .92), (x + .1, y + .1, .98), "jamh", .005) for k, a in enumerate((.4, 2.4))]
    dish(-.22, 1.08); dish(.96, 1.08, s=9); put("spoon", T3(1.06, -.20, .945) @ E(0, 0, 130) @ E(0, -12, 0) @ SC_(.55))
    for j, (y, r0) in enumerate(((.44, 9), (.70, -12))):                                                    # 달걀물 입혀 부친 햄 치즈 샌드위치 반쪽 둘(잘린 면이 카메라 쪽)
        W_ = T3(.82 + .03 * j, y, .83) @ E(0, 0, r0) @ E(0, -10, 0); L_ = [("bunt", .0, .062), ("crumb", .012, .052), ("ham", .066, .020), ("chz", .090, .018), ("ham", .110, .020), ("jam", .132, .014), ("crumb", .148, .052), ("bunt", .160, .062)]
        for q, (c, z, h) in enumerate(L_): e = .012 if c in ("ham", "chz", "jam") else .0; rw = c == "crumb"; nets(f"sw{j}{q}", lambda p, z=z, h=h, e=e, rw=rw: rbox(p, W_ @ T3(.006 if rw else 0, 0, z + h / 2), (.17 + e, (.108 if not rw else .096) + e * .7, h / 2), .012) - (.010 * (vn(p / .03 + q) - .5)), W_ @ V((-.25, -.2, -.05)) - V((.05,) * 3), W_ @ V((.25, .2, .3)) + V((.05,) * 3), c, .0075)
        for q in range(26): bx(f"ps{j}{q}", W_ @ T3(rn.uniform(-.15, .15), rn.uniform(-.09, .09), .226), (rn.uniform(.004, .012), rn.uniform(.004, .012), .003), "mayo", 0)
    rod("cu", (.48, .0, .80), (.48, 0, 1.0), .085, "blue", .10, 24); put("jar", T3(.36, .96, .80) @ SC_(.8)); fix()
    def build(p, i):
        v = ss(i, 20, 30); y = -.60 + 1.20 * v; q = person("s", pose(head=(-4 + 2 * math.sin(i * .3), 0, 0), hl=(.3, .2, .9), hr=(.3, -.2, .9)), {**HA, "top": "uni"}, (), T3(-.42, y * .55, -.16) @ E(0, 0, 8 * (y / .6))); face(q, eL=(1.24, 0, 0, .004, -.034, .024), eR=(1.24, 0, 0, .004, -.034, .024), brow=((-.28, .036), (-.28, .036)), mouth="O" if (6 < i < 16 or i > 33) else "o")
        st = .05 * math.sin(i * .5); return dict(a=dict(h=q["head"], mb=V((.92, -.66, 1.02)), j1=V((1.08, -.22, .95)), sw=V((.86, .58, 1.04)), j2=V((1.08, .96, .95))), cam=((3.15 - .012 * i * .6, y * .92 + .02, 1.80), (.55, y * .92, 1.08), 62))
    return loop(n, build, CF, sun=(.30, 1.0, .60), amb=.26, pow=3.3)

# g) 국통 물에 뛰어든 설탕과 소금: 소금만 쪼그라든다
CG = ((4.3, .0, 3.15), (.0, .0, 1.30), 60); WZ = .90
def cube_kit():
    for nm, c in (("sug", "sugar"), ("sal", "saltb")):
        def g(c=c, nm=nm):
            nets("cb", lambda p: rbox(p, T3(0, 0, .30), (.27, .27, .30), .05) - (.030 * (vn(p / .035) - .5) if nm == "sug" else 0), (-.34, -.34, -.04), (.34, .34, .66), c, .014); rn = random.Random(4)
            if nm == "sal": [bx(f"cf{k}", T3(.262, y, z) @ E(r, 0, 0), (.014, a, .012), "mayo", 0) for k, (y, z, r, a) in enumerate(((.14, .52, 40, .06), (.17, .47, 40, .04), (-.18, .10, 40, .05)))]; bx("cx", T3(0, 0, .601), (.20, .20, .010), "mayo", .004)
            else: [bx(f"cs{k}", T3(rn.uniform(-.22, .22), rn.uniform(-.22, .22), .605), (.016, .016, .010), "mayo", .003) for k in range(16)]
        group(nm, g)
def cface(M, mood, nm, blink=0, look=(0, 0)):
    """각설탕·소금 알갱이 얼굴(앞면 x=.27)"""
    W_ = lambda x, y, z: M @ V((x, y, z)); k = M.to_3x3().col[0].length
    def el(n, y, z, ry, rz, c, x=.285): Q_ = M @ T3(x, y, z); nets(nm + n, lambda p: ell(p, Q_, (.020, ry, rz)) * k, Q_.translation - V((max(ry, rz) * 1.4 * k,) * 3), Q_.translation + V((max(ry, rz) * 1.4 * k,) * 3), c, max(.0035, .010 * k))
    for s in (-1, 1):
        if blink: tube(f"{nm}b{s}", [W_(.292, s * .10 - .045, .36), W_(.294, s * .10, .385), W_(.292, s * .10 + .045, .36)], [.011 * k] * 3, "eye", 7)
        else: el(f"w{s}", s * .10, .37, .066, .078, "white_"); el(f"p{s}", s * .10 + look[0], .365 + look[1], .034, .042, "eye", .296); el(f"g{s}", s * .10 + look[0] + .014, .382 + look[1], .011, .013, "mayo", .306)
        if mood == "mad": tube(f"{nm}r{s}", [W_(.296, s * .045, .440), W_(.296, s * .165, .490)], [.014 * k] * 2, "eye", 7)
        if mood == "sad": tube(f"{nm}r{s}", [W_(.296, s * .045, .500), W_(.296, s * .165, .450)], [.014 * k] * 2, "eye", 7)
    if mood == "joy": tube(nm + "m", [W_(.290, -.07, .235), W_(.294, 0, .195), W_(.290, .07, .235)], [.013 * k] * 3, "eye", 7)
    elif mood in ("sad", "o"): el("m", 0, .205, .034, .040, "eye")
    else: tube(nm + "m", [W_(.290, -.06, .205), W_(.294, 0, .225), W_(.290, .06, .205)], [.013 * k] * 3, "eye", 7)
    [el(f"c{s}", s * .185, .245, .030, .018, "red" if mood != "sad" else "blue", .276) for s in (-1, 1)] if mood == "joy" else None
def limbs(M, nm, c, a=(0, 0)):
    k = M.to_3x3().col[0].length
    for s in (-1, 1): p0, p1 = M @ V((.02, s * .27, .28)), M @ V((.08, s * (.27 + .15 * math.cos(R(a[s > 0]))), .28 + .17 * math.sin(R(a[s > 0])))); rod(f"{nm}a{s}", p0, p1, .032 * k, c, .030 * k, 10); nets(f"{nm}n{s}", lambda p, p1=p1: np.linalg.norm(p - A_(*p1), axis=-1) - .052 * k, p1 - V((.07,) * 3) * k, p1 + V((.07,) * 3) * k, c, max(.004, .014 * k))
def s_g(n=90):
    hall(.3, 1.3, None, "tile", "teal"); bx("st", T3(0, 0, .20), (1.3, 2.4, .20), "gun", .02); cube_kit(); RP = 1.14
    nets("pt", lambda p: np.maximum(np.abs(np.hypot(p[..., 0], p[..., 1]) - RP) - .035, np.abs(p[..., 2] - .74) - .36), (-1.25, -1.25, .36), (1.25, 1.25, 1.14), "steel", .030); torus = [(RP * math.cos(a), RP * math.sin(a), 1.10) for a in (TAU * k / 48 for k in range(49))]; tube("pr", torus, [.055] * 49, "steel", 10); [tube(f"ph{s}", [(-.16, s * 1.17, .92), (-.16, s * 1.36, .95), (.16, s * 1.36, .95), (.16, s * 1.17, .92)], [.035] * 4, "gun", 10) for s in (-1, 1)]
    fix(); J = 12
    def build(p, i):
        out = {}; sh = ss(i, 30, 52); ks = 1 - .826 * sh
        for nm, s, kk in (("sug", -1, 1.0), ("sal", 1, ks)):
            if i < J: u = i / J; x, y, z = -.96, s * .50, 1.15; sq = 1 - .12 * ss(i, 6, 10) + .1 * ss(i, 10, 12); rt = 0
            elif i < J + 10: u = (i - J) / 10; x, y, z = -.96 * (1 - u), s * (.50 - .06 * u), 1.15 + 2.0 * u * (1 - u) * .9 - .44 * u; sq = 1.08; rt = -s * 360 * ease(u)
            else: v = (i - J - 10) / 12; x, y, z = .0, s * .44, .70 + .07 * math.sin(i * .45 + s) * math.exp(-v * .5) + .16 * (1 - kk) + .012 * math.sin(i * .4 + s); sq = 1 - .14 * math.exp(-v * 5); rt = 0
            M = T3(x, y, z) @ T3(0, 0, .3) @ E(rt + 3 * math.sin(i * .5 + s), 0, -s * 6) @ T3(0, 0, -.3) @ Matrix.Diagonal((kk / sq ** .5, kk / sq ** .5, kk * sq, 1)) @ SC_(1.22); put(nm, M)
            if s < 0: md = "joy"; bl = (i % 23) in (11, 12); cface(M, md, nm, bl, (.018 * ss(i, 44, 54), -.022 * ss(i, 44, 54))); limbs(M, nm, "sugar", (30 + 30 * math.sin(i * .6), 30 - 30 * math.sin(i * .6)) if i > J else (60, 60))
            else: md = "o" if i < 30 else "sad" if i < 62 else "mad"; cface(M, md, nm, 0, (-.018 * (i > 40), .012 * sh)); limbs(M, nm, "saltb", (30, 30) if i < 30 else (50 + 40 * math.sin(i * 1.5), 50 + 40 * math.sin(i * 1.5 + 2)) if i > 62 else (-30, -30))
            out[nm] = M @ V((.27, 0, .62)); out[nm + "b"] = M @ V((.27, 0, .0))
        sp = (i - J - 9) / 12                                                                            # 물(가운데가 출렁) + 튀는 물방울
        rp = lambda X, Y: WZ + .018 * np.sin(np.hypot(X, Y + .46) * 17 - i * .9) * np.exp(-np.hypot(X, Y + .46) * 1.2) * (.25 + 2.6 * (sp > 0) * math.exp(-max(0, sp) * 1.4)) + .018 * np.sin(np.hypot(X, Y - .46) * 17 - i * .9) * np.exp(-np.hypot(X, Y - .46) * 1.2) * (.25 + 2.6 * (sp > 0) * math.exp(-max(0, sp) * 1.4))
        nr, na = 30, 64; rr = np.linspace(0, RP - .03, nr)[:, None]; aa = np.linspace(0, TAU, na, endpoint=False)[None]; X, Y = rr * np.cos(aa), rr * np.sin(aa); vs = np.stack([X, Y, rp(X, Y)], -1).reshape(-1, 3); ix = np.arange(nr * na).reshape(nr, na); fs = np.stack([ix[:-1], ix[1:], np.roll(ix[1:], -1, 1), np.roll(ix[:-1], -1, 1)], -1).reshape(-1, 4); mesh("wt", vs.tolist(), fs.tolist(), "water", True)
        if 0 < sp < 1.1:
            rn = random.Random(7)
            for k in range(46): s = (-1, 1)[k % 2]; a = rn.uniform(0, TAU); v = rn.uniform(.5, 1.3); up = rn.uniform(1.6, 3.4); zz = WZ + up * sp - 4.9 * sp * sp; zz > WZ - .05 and nets(f"dp{k}", lambda p, c=A_(.35 * math.cos(a) + v * sp * math.cos(a), s * .46 + .30 * math.sin(a) + v * sp * math.sin(a) * .7, zz), r=rn.uniform(.025, .06): np.linalg.norm(p - c, axis=-1) - r, (.35 * math.cos(a) + v * sp * math.cos(a) - .07, s * .46 + .30 * math.sin(a) + v * sp * math.sin(a) * .7 - .07, zz - .07), (.35 * math.cos(a) + v * sp * math.cos(a) + .07, s * .46 + .30 * math.sin(a) + v * sp * math.sin(a) * .7 + .07, zz + .07), ("screen", "water")[k % 2], .016)
        v = ss(i, 54, 70); cm = lambda a, b: mix(a, b, v); return dict(a=out, cam=(cm(CG[0], (3.45, .05, 2.25)), cm(CG[1], (.0, .05, 1.08)), 60))
    return loop(n, build, CG, sun=(.55, .95, 1.0), amb=.19, pow=3.1)

# i) 같은 결과를 놓고 마주 앉은 두 사람
CI, CI1 = ((2.55, 1.10, 1.52), (.0, -.28, 1.26), 62), ((2.55, -1.10, 1.52), (.0, .28, 1.26), 62)
def s_i(n=72):
    hall(.0, 1.6, None, "buns", "denim", pots=False); table(.15, .74, .42); kit(); kit(bitef(), "b"); spoon_kit(); [LD.pine(-8 - k, -4 + 2.6 * k, -1.5, 5 + k % 2, 50 + k, "leaf") for k in range(4)]; put("jar", T3(.15, .0, .74) @ SC_(.8)); fix(); H_ = n // 2
    def build(p, i):
        out = {}; v = ss(i, H_ - 5, H_ + 3); w = math.sin(i * .5)
        for s in (-1, 1):
            on = (i < H_) == (s < 0); M = T3(.05, s * .66, .02) @ E(0, 0, -s * 62); tk = (.5 + .5 * math.sin(i * 1.1)) * on
            q = person(f"p{s}", pose(head=(-3 + 4 * tk, 5 * tk * s, 8 * math.sin(i * .3) * on), hip=(9 * on + 2, 0, 0), hl=(.40, .20, 1.03 + .05 * tk), hr=(.40, -.20, 1.03 + .05 * tk), el=(-.1, 1, -.7), er=(-.1, -1, -.7), gl=(.5, -1, .2), gr=(.5, 1, .2)), {**HA, "top": ("uni", "khaki")[s > 0]}, (), M)
            if s < 0: face(q, nm="fl", eL=(1.06, .22 - .1 * on, .22 * on, .012, -.006, .027), eR=(1.06, .22 - .1 * on, .22 * on, .012, -.006, .027), brow=((-.34, .036), (-.10, .046)), mouth=("smile" if tk < .5 else "O") if on else "wob")
            else: face(q, nm="fr", **{**FACES["glare"], "eL": (1.16, .14, .12, -.014, -.010, .024), "eR": (1.16, .14, .12, -.014, -.010, .024), "brow": ((.34, .012), (.34, .012)), "mouth": ("grit" if tk < .5 else "O") if on else "frown"})
            c = (q["hl"] + q["hr"]) / 2; f = (M.to_3x3() @ V((1, 0, 0))); Mb = Matrix.Translation(c + f * .05 - V((0, 0, .13))) @ E(0, 0, -s * 62); burger(Mb, .19, "b"); s < 0 and jam(Mb, .19, u=.8, t=i * .25, cut=bitef(), r=.96, th=.07); out[f"h{s > 0:d}"] = q["head"]
        z_ = .25 * math.sin(math.pi * v); return dict(a=out, cam=(tuple(V(mix(CI[0], CI1[0], v)) + V((z_, 0, 0))), mix(CI[1], CI1[1], v), 62))
    return loop(n, build, CI, sun=(.35, .9, .50), amb=.30, pow=3.6)
def s_z(): k = s_a(); c = k["cam"]; k["cam"] = (c[0], (c[1][0], c[1][1], c[1][2] + .16), c[2] * .92); return k                            # 표지 전용: 명판 아래로 얼굴이 보이게 내린 첫 장면
def shot(f): KIT.clear(); return f()
SHOTS = {k: (lambda f=f: shot(f)) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, i=s_i, z=s_z).items()}
if __name__ == "__main__": main(SHOTS)
