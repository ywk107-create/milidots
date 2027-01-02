"""MD180 대대장을 부대 앞에서 막아 세웠다고? 3D(경험담 각색. 실제 부대·초소가 아닌 개략: 벽돌 기둥 둘과 가을 길뿐. 무기·표지·계급·근무 인원·확인 절차는 그리지 않는다). 앞=+X(카메라 쪽), 화면 오른쪽=+Y.
샷: a 손바닥 앞에서 급정거 / b 안개 속에서 뛰어오는 그림자(어깨너머) / c 아는 얼굴이다(얼굴 확대) / d 머릿속 둘의 줄다리기 / e 닮은 사람 셋 / f 매일 아침 지나가는 얼굴 / g 주머니가 비었다(위에서) / h 뒤에 줄이 생겼다(높은 곳) / i 알 수 없는 표정(아래에서) / j 나를 막는 손바닥
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_gate.py <샷,…> px3/MD180 [장 번호,…]"""
from assets_px_habit import *
import assets_px_ghost as GH_
from assets_px_ghost import cap_kit, mix, mixf
from assets_px_pigwar import leaves_
ME_ = dict(top="uni", bot="uni2", boot="boot", hat="hair", nape=-.14, face="none")                     # 나(병사)
CO = dict(top="blue", bot="denim", boot="cream", sole="red", hat="hair", nape=-.10, hair="n2", cargo=False, face="none", scarf="cream")   # 아침 운동 나온 대대장(운동복·머리띠·수건)
DAWN_ = dict(sun=(.50, 1.0, .46), amb=.20, pow=3.5); GOLD_ = dict(sun=(.62, .95, .66), amb=.22, pow=3.5)
AUT = ("rust", "mustard", "gor")
# ---------------- 등장인물 ----------------
def band_kit():
    """머리띠: 원점 = 머리 중심"""
    def g(c): nets("bd", lambda p: np.maximum(np.maximum(AF.skull(p, .026), -AF.skull(p, .004)), np.abs(p[..., 2] - .078 - .10 * p[..., 0]) - .026), (-.30, -.30, .0), (.30, .30, .17), c, .010); nets("bk", lambda p: ell(p, T3(-.26, .05, .03) @ E(20, 0, 0), (.02, .035, .08)), (-.31, -.02, -.07), (-.2, .12, .13), c, .010)
    group("band", lambda: g("red")); group("bandy", lambda: g("mustard")); group("bandt", lambda: g("teal"))
def me(nm, k, M, cap=True, gear=("belt",), **w):
    q = person(nm, k, {**ME_, **w}, gear, M)
    if cap: put("fcap", q["Mh"] @ SC_(q["U"]) @ T3(-.012, 0, .035) @ E(0, -15, 0))
    return q
def co(nm, k, M, band="band", gear=("scarf",), cut=(), **w):
    q = person(nm, k, {**CO, **w}, gear, M, cut=cut); band and put(band, q["Mh"] @ SC_(q["U"])); return q
def hand(nm, at, fwd, up=(0, 0, 1), k=1.9, s=-1, c="skind"):
    """쫙 편 장갑손: at=손목 쪽, fwd=손바닥이 보는 쪽"""
    x = V(fwd).normalized(); z = V(up); z = (z - x * z.dot(x)).normalized(); y = z.cross(x); M = Matrix((x, y, z)).transposed().to_4x4(); M.translation = V(at); return SA.palm(nm, M @ SC_(k), 1.0, s, c, .18, 1.0, .0065)
def drop(nm, p, r=.026): nets(nm, lambda q: smin(np.linalg.norm(q - A_(*p), axis=-1) - r, cone(q, A_(*p), A_(p[0], p[1], p[2] + r * 2.1), r * .7, r * .10), r * .4), V(p) - V((r * 2,) * 3), V(p) + V((r * 2, r * 2, r * 3.4)), "screen", r / 3.2)
def sweat(q, i, n=3):
    """얼굴 옆으로 튀는 땀방울"""
    for j in range(n):
        u = ((i + j * 5) % 13) / 13; s = (-1, 1)[j % 2]; p = q["Mh"] @ V((.13 + .05 * u, s * (.25 + .16 * u), .12 + .10 * u - .34 * u * u)); u < .9 and drop(f"sw{j}", p, .024 * (1 - .4 * u))
# ---------------- 가을 길 ----------------
GR_ = lambda X, Y: .05 * (LD.fb(X * .7, Y * .7, 5) - .5) * 2 - .05 * np.exp(-(Y / .9) ** 2)
gr = lambda x, y: float(GR_(np.array(float(x)), np.array(float(y))))
def pillar(x, y, s=0):
    rn = random.Random(11 + s); bx(f"pb{s}", T3(x, y, .12), (.36, .36, .14), "wall", .02)
    for r in range(11):
        for k in range(2): a = (k * 2 - 1) * .145; M = T3(x + (a if r % 2 else 0), y + (0 if r % 2 else a), .33 + .155 * r); bx(f"pr{s}{r}{k}", M, (.138, .285, .070) if r % 2 else (.285, .138, .070), ("brickw", "rust", "brickw")[rn.randrange(3)], .012)
    bx(f"pm{s}", T3(x, y, 1.12), (.262, .262, .86), "wall", 0); bx(f"pc{s}", T3(x, y, 2.06), (.37, .37, .06), "cream", .02); rod(f"pn{s}", (x, y, 2.10), (x, y, 2.22), .08, "gun", .06, 12); nets(f"pl{s}", lambda p: np.linalg.norm(p - A_(x, y, 2.36), axis=-1) - .165, (x - .2, y - .2, 2.15), (x + .2, y + .2, 2.56), "winl", .02); rod(f"pq{s}", (x, y, 2.51), (x, y, 2.57), .06, "gun", .02, 10)
def wall_(x, y0, y1, h=1.0, nm="w"):
    SA.blocks(nm, x + .1, y0, y1, 0, h, .34, .17, ("wall", "rock", "wall"), 3, [], gap=.012, back="wall"); bx(nm + "c", T3(x, (y0 + y1) / 2, h + .04), (.19, abs(y1 - y0) / 2, .045), "cream", .015)
def maple(x, y, h, seed, cols):
    """단풍나무: 갈라진 가지 + 잎 하나하나가 보이는 뭉치"""
    rn = random.Random(seed); t = V((x + rn.uniform(-.1, .1), y, h * .50)); rod(f"mt{seed}", (x, y, -.1), t, .050 * h, "wood", .030 * h, 10); P = [[], [], []]
    for k in range(7):
        a = k * 2.4 + rn.random(); r = h * rn.uniform(.10, .24); c = V((x + r * math.cos(a), y + r * math.sin(a), h * rn.uniform(.62, .92))); rod(f"mb{seed}{k}", t - V((0, 0, h * .06 * (k % 3))), c, .020 * h, "wood", .007 * h, 7)
        for j in range(17): d = V((rn.gauss(0, 1), rn.gauss(0, 1), rn.gauss(0, .8))).normalized() * h * .135 * rn.uniform(.55, 1); P[0 if d.z < -.02 * h else 1 if j % 3 else 2].append((c.x + d.x, c.y + d.y, c.z + d.z, h * .36))
    for k in range(3): leaves_(f"ml{seed}{k}", P[k], cols[k], seed + k)
def leaf_kit():
    for k, c in enumerate(AUT): group(f"lf{k}", lambda c=c: mesh("l", [(-.075, 0, 0), (-.02, .045, .012), (.055, .030, .004), (.085, 0, 0), (.055, -.030, .004), (-.02, -.045, .012), (-.13, 0, .01)], [(0, 1, 2, 3, 4, 5), (5, 4, 3, 2, 1, 0), (0, 6, 1)], c))
def road(seed=3, gate=-2.2, trees=True, x=(-70, 8), gy=1.95, wl=True):
    """흙길·마른풀·떨어진 잎·단풍나무·벽돌 기둥"""
    LD.ground(GR_, x, (-12, 12), (lambda X, Y: (np.abs(Y + .18 * np.sin(X * 1.1)) > 1.35 + .25 * LD.fb(X * 1.6, Y * 1.6, 8)).astype(int), ["khaki", "leaf"]), 300, 240, cx=1); rn = random.Random(seed)
    LD.tufts("gr", [(a, b, gr(a, b)) for a, b in ((rn.uniform(-9, 4.5), rn.choice((-1, 1)) * rn.uniform(1.45, 6.0)) for _ in range(420))], .17, "leaf2", 8, seed); LD.tufts("gr2", [(a, b, gr(a, b)) for a, b in ((rn.uniform(-9, 4.5), rn.choice((-1, 1)) * rn.uniform(1.4, 5.0)) for _ in range(150))], .22, "mustard", 6, seed + 1)
    leaf_kit(); [put(f"lf{k % 3}", T3(rn.uniform(-7, 4), rn.uniform(-3.4, 3.4), .035) @ E(rn.uniform(-12, 12), rn.uniform(-12, 12), rn.uniform(0, 360)) @ SC_(rn.uniform(.9, 1.5))) for k in range(150)]; [LD.stone(rn.uniform(-5, 2.5), rn.choice((-1, 1)) * rn.uniform(1.15, 1.6), .03, rn.uniform(.06, .13), 30 + k) for k in range(9)]
    if gate is not None: [pillar(gate, s * gy, k) for k, s in enumerate((-1, 1))]; wl and [wall_(gate, *(sorted((s * (gy + .4), s * 8))), .95, f"w{k}") for k, s in enumerate((-1, 1))]
    if trees:
        for k, (a, b, h) in enumerate(((-4.4, -3.6, 3.7), (-6.5, -2.9, 4.4), (-9.5, -3.3, 4.8), (-13, -2.8, 5.0), (-4.8, 3.7, 3.9), (-7.2, 3.1, 4.3), (-10.3, 3.0, 4.6), (-14, 3.2, 5.2), (-17, -3.2, 5.2), (-18, 3.4, 5.0))): maple(a, b, h * 1.05, 400 + k + seed * 20, (AUT[k % 2 * 0], AUT[k % 2 + 1 if k % 2 else 0], AUT[1]) if k % 3 else ("rust", "gor", "mustard"))
def leaves(i, n=14, seed=1, x=(-3, 2.2), y=(-2.2, 2.2), sp=1.0):
    """바람에 날리는 잎"""
    rn = random.Random(seed)
    for k in range(n): a, b, z, v, ph = rn.uniform(*x), rn.uniform(*y), rn.uniform(.3, 3.2), rn.uniform(.03, .055) * sp, rn.uniform(0, 6); z2 = (z - v * i) % 3.2; yy = y[0] + (b - y[0] - .035 * sp * i + .2 * math.sin(i * .25 + ph)) % (y[1] - y[0]); put(f"lf{k % 3}", T3(a, yy, z2 + .05) @ E(70 * math.sin(i * .3 + ph), 60 * math.cos(i * .22 + ph), 30 * ph + 8 * i) @ SC_(1.25))
def puffs(nm, c, u, n=7, k=1.0, seed=1):
    """발밑 흙먼지: u 0~1"""
    rn = random.Random(seed)
    if 0 < u < 1:
        for j in range(n): a = rn.uniform(0, TAU); d = (.12 + .5 * u) * rn.uniform(.5, 1) * k; r = .11 * k * rn.uniform(.6, 1) * math.sin(math.pi * min(1, u + .15)); p = A_(c[0] + d * math.cos(a), c[1] + d * math.sin(a), c[2] + .06 + .22 * u * rn.random()); r > .02 and nets(f"{nm}{j}", lambda q, p=p, r=r: np.linalg.norm(q - p, axis=-1) - r * (.75 + .5 * vn(q / (r * .8) + j)), p - r * 1.5, p + r * 1.5, "paper", max(.012, r / 6))
def co_all(*a, **k):
    """cached()에 넣을 때: 머리띠까지 함께 옮겨지게 obj에 담는다"""
    o0 = set(bpy.data.objects); q = co(*a, **k); return {**q, "obj": [o for o in bpy.data.objects if o not in o0]}
def jog(ph, **k): return dict(walk(ph % 1, .42, .17, 7, arm=.20), **{**dict(hl=(.30 - .16 * math.cos(TAU * ph), .22, 1.06 + .07 * math.cos(TAU * ph)), hr=(.30 + .16 * math.cos(TAU * ph), -.22, 1.06 - .07 * math.cos(TAU * ph)), el=(-1, .5, -.5), er=(-1, -.5, -.5)), **k})
def kit(): cap_kit(); band_kit()

# a) 손바닥 앞에서 급정거: 아래에서 올려다본다
CA, CA1 = ((7.3, -.35, .58), (0, .10, 1.33), 62), ((6.0, .20, .80), (0, .08, 1.36), 62)
def s_a(n=40):
    kit(); road(3, -2.6); fix()
    def build(p, i):
        sk = ss(i, 0, 5); bal = ss(i, 4, 7) * (1 - ss(i, 30, 38)); w = math.sin(i * 1.15) * bal; sh = math.sin(i * 2.7) * .010
        G_ = T3(.10, -.60 - .03 * ss(i, 2, 6), 0) @ E(0, 0, 34); P_ = V((.38, -.04 + sh, 1.20 + sh)); k = pose(hip=(-5, 0, 0), chest=(-6, 0, 10), head=(7, -7, -14 + 3 * math.sin(i * .6)), hl=(.02, .36, .86), el=(0, 1, -.3), er=(.2, -.6, -1), fl=(-.10, .15, .09), fr=(.16, -.13, .09)); k = reach(k, G_, hr=P_ - V((0, .03, .07)))
        q = person("g", k, ME_, ("belt",), G_, cut=("hand1",)); put("fcap", q["Mh"] @ SC_(q["U"]) @ T3(-.012, 0, .035) @ E(0, -15, 0)); hand("gp", q["hr"] + V((.02, .09, .03)), (.72, .70, .05), k=1.95)
        pk = ss(i, 13, 17) * (1 - ss(i, 33, 37)); f = dict(FACES["shock"]); f["mouth"] = "grit"; f["brow"] = ((-.6, .018), (-.6, .018))
        if pk < .5: f["eL"] = f["eR"] = None
        else: f["eR"] = None; f["eL"] = (1.16, .20 * (1 - pk), 0, .030, .004, .022)
        face(q, nm="fg", **f); sweat(q, i)
        y = .36 + .50 * (1 - sk) + .035 * w; B_ = T3(.02, y, .03 * (1 - sk)) @ E(0, 0, -32) @ E(5 * w, -13 * bal - 4, 0); leg = .5 + .5 * math.sin(i * .9)
        kc = pose(hip=(-4, 0, 0), chest=(-8 * bal, 0, 8 * w), head=(-7 + 3 * w, 5 * w, 3), hl=(.10 + .25 * w, .62, 1.24 + .28 * math.sin(i * 1.15 + 1)), hr=(.10 - .25 * w, -.62, 1.24 - .28 * math.sin(i * 1.15 + 1)), el=(0, 1, 0), er=(0, -1, 0), fl=(.0, .12, .09), fr=(.34 + .05 * w, -.12, .24 + .05 * leg), tr=(-26, 8))
        c = co("c", kc, B_); face(c, nm="fc", **{**FACES["shock"], "mouth": "O" if i < 26 else "o"}, look=(-.030, -.006)); puffs("pu", (.15, .95, .02), (i + 1.5) / 11, 9, 1.15); leaves(i, 14, 2, (-3, -.5), sp=1.8)
        return dict(a=dict(head=q["head"], co=c["head"], palm=P_), cam=mixc(CA, CA1, ss(i, 2, 30)))
    return loop(n, build, CA, a=dict(hz=HZ(CA)), **DAWN_)

# b) 어깨너머: 안개 낀 길 끝에서 누가 뛰어온다
CB, CB1 = ((5.6, .30, 2.35), (-5.2, -.10, 1.45), 60), ((4.9, .25, 2.20), (-5.2, -.05, 1.42), 66)
def s_b(n=38):
    kit(); road(8, -2.4, gy=1.75); fix()
    def build(p, i):
        x = -11.0 + 7.8 * (i / n) ** 1.05; b = int(i * 1.05) % 12; M = T3(x, .38 + .05 * math.sin(i * .3), 0); q = cached(f"j{b}", M, lambda: co_all("j", jog(b / 12), I4.copy(), face="dot")); G_ = T3(.9, -.52, 0) @ E(0, 0, 180 - 8); st = ss(i, 8, 16)
        g = me("g", pose(head=(4 - 3 * st, 7 * ss(i, 20, 27), 4 * math.sin(i * .25)), chest=(2 + 6 * st, 0, 0), hl=(.06, .28, .84), hr=(.24 + .16 * st, -.12, .90 + .62 * st), er=(.2, -1, -.2)), G_, nape=-.19); leaves(i, 12, 5, (-6, 1), (-2.5, 2.5)); puffs("pu", (x - .25, 0, .02), ((i % 6) + 1) / 7, 4, .8, i // 6)
        return dict(a=dict(run=q["head"], foot=V((x, 0, 0)), head=g["head"], path=V((-9, 0, 0))), cam=mixc(CB, CB1, i / n))
    return loop(n, build, CB, a=dict(hz=HZ(CB)), sun=(-.35, 1.0, .40), amb=.19, pow=3.6)

# c) 얼굴 확대: 가늘게 뜬 눈 → 어? → 커진 눈 → 식은땀
CC, CC1 = ((4.0, .62, 1.10), (.6, .03, 1.34), 60), ((3.05, .12, 1.06), (.6, .0, 1.35), 58)
def s_c(n=36):
    kit(); road(12, -2.9); fix()
    def build(p, i):
        u = ss(i, 12, 14.5); jp = .06 * math.sin(math.pi * ss(i, 12, 17)); sh = .006 * math.sin(i * 2.7) * u; M = T3(.60, .012 * math.sin(i * 2.9) * u, jp); hv = 1 - ss(i, 11, 14); k = pose(head=(9 * hv - 7 * u + 3 * ss(i, 20, 26), 7 * hv, -6 * hv + 4 * math.sin(i * .4)), chest=(5 * hv - 4 * u, 0, 0), hl=(.05, .28, .84), hr=(.05, -.28, .84), er=(.2, -1, -.2), el=(.2, 1, -.5))
        if hv > .3: k = reach(k, M, hr=M @ V((.34, -.20, 1.42)))
        q = me("g", k, M); a = {**mixf("glare", "shock", u)}; sq = .34 * hv
        f = dict(eL=(1.16, .40 * hv, .34 * hv, .010 * hv, .0, .024 - .010 * u), eR=(1.16, .44 * hv, .34 * hv, .010 * hv, .0, .024 - .010 * u), brow=((.25 * hv - .25 * u, .006 + .030 * u), (.35 * hv - .25 * u, -.006 + .036 * u)), mouth="wob" if hv > .5 else "O" if i < 25 else "grit")
        dx = .030 * math.sin((i - 24) * .9) * (i > 24); f["eL"] = (*f["eL"][:3], f["eL"][3] + dx, 0, f["eL"][5]); f["eR"] = (*f["eR"][:3], f["eR"][3] + dx, 0, f["eR"][5]); face(q, nm="f", **f); i > 15 and sweat(q, i, 4); leaves(i, 12, 9, (-2.5, .0), (-1.8, 1.8)); return dict(a=dict(head=q["head"]), cam=mixc(CC, CC1, ss(i, 9, 16) * .8 + .2 * p))
    return loop(n, build, CC, a=dict(hz=HZ(CC)), **DAWN_)

# d) 머릿속 둘: 규칙 수첩을 든 나 / 깃발로 보내 주는 나
CD, CD1 = ((8.0, .0, 1.80), (0, .08, 1.30), 62), ((7.3, .10, 1.62), (0, .08, 1.32), 62)
def book():
    bx("c0", T3(0, 0, 0), (.022, .125, .165), "red", .008); bx("p", T3(0, .010, 0), (.016, .122, .152), "paper", .003); bx("c1", T3(.020, 0, 0), (.006, .130, .170), "red", .004); bx("l", T3(.028, 0, .06), (.003, .080, .026), "cream", 0); [bx(f"k{k}", T3(.028, 0, -.02 - .035 * k), (.003, .060, .007), "mustard", 0) for k in range(3)]; bx("s", T3(.0, -.128, 0), (.024, .010, .168), "brickw", .004)
def flag(M, i):
    rod("fs", M @ V((0, 0, -.16)), M @ V((0, 0, .52)), .015, "wood", None, 8); vs = []; N = 9
    for a in range(N): w = .045 * math.sin(a * .9 - i * .9) * a / N; vs += [M @ V((w, .012 + .045 * a, .50)), M @ V((w * 1.1, .012 + .045 * a, .24))]
    mesh("fc", vs, [(2 * a, 2 * a + 1, 2 * a + 3, 2 * a + 2) for a in range(N - 1)] + [(2 * a, 2 * a + 2, 2 * a + 3, 2 * a + 1) for a in range(N - 1)], "mustard", True)
def s_d(n=52):
    kit(); road(21, -3.2); group("book", book); group("cl", lambda: cloud("c", "snow", 1)); fix()
    def build(p, i):
        f = math.sin(TAU * i / 26); pl = -f; M = T3(.10, .03 * f, 0) @ E(-4 * f, 0, 0); q = me("g", pose(head=(-1, -9 * f, 16 * f), chest=(2, 0, 4 * f), hl=(.26, .26, 1.02 + .02 * math.sin(i)), hr=(.26, -.26, 1.02 - .02 * math.sin(i)), el=(.2, 1, -.6), er=(.2, -1, -.6)), M); face(q, nm="f", **{**mixf("sad", "shock", .5 + .5 * math.cos(TAU * i / 13)), "mouth": "wob"}, look=(.033 * f, .004)); sweat(q, i, 2); out = dict(head=q["head"]); ap = hop(i, 1, 7, 1.6); aq = hop(i, 4, 10, 1.6)
        for s, u in ((-1, ap), (1, aq)):
            hot = max(0, s * f); y = s * (.74 - .03 * hot); z = 1.08 + .035 * math.sin(i * .5 + s) + .06 * hot; S_ = T3(.10, y + s * 1.3 * (1 - u), z); put("cl", S_ @ T3(0, 0, -.075) @ Matrix.Diagonal((1.3, .46, .40, 1))); Mm = S_ @ E(0, 0, -s * 30) @ T3(.05, 0, .03 + .06 * abs(math.sin(i * .9)) * hot) @ SC_(.50)
            if s < 0: k = pose(head=(-4 - 6 * hot, 0, 0), chest=(4, 0, 0), hl=(.20, .34, .96), hr=(.30, -.10, 1.34 + .16 * hot), er=(.1, -1, -.2), el=(0, 1, -.4)); m = person("ma", k, {**ME_, "boot": "boot"}, ("belt",), Mm); put("fcap", m["Mh"] @ SC_(m["U"] * .5) @ T3(-.012, 0, .035) @ E(0, -15, 0)); face_s(m, .5, "glare" if hot > .2 else "sad", "fa"); put("book", Matrix.Translation(m["hr"] + V((.04, .0, .06))) @ E(0, 8, 8) @ SC_(.90))
            else: k = pose(head=(-6, 5 * math.sin(i * .7), 0), hr=(.20, -.34, .96), hl=(.24, .30, 1.38 + .05 * math.sin(i * .9)), el=(.1, 1, -.2), er=(0, -1, -.4)); m = person("mb", k, {**ME_, "top": "khaki"}, ("belt",), Mm); put("fcap", m["Mh"] @ SC_(m["U"] * .5) @ T3(-.012, 0, .035) @ E(0, -15, 0)); face_s(m, .5, "smug", "fb"); flag(Matrix.Translation(m["hl"]) @ E(-14 + 20 * math.sin(i * .45), 0, 0) @ SC_(.72), i)
            out["mb" if s > 0 else "ma"] = m["head"]
        leaves(i, 10, 4, (-3, -1)); return dict(a=out, cam=mixc(CD, CD1, p))
    return loop(n, build, CD, a=dict(hz=HZ(CD)), **DAWN_)
def face_s(q, k, name, nm):
    """작게 줄인 사람의 표정(크기 k): 표정 부품을 제 크기로 만든 뒤 머리 자리로 줄여 옮긴다"""
    return face(q if abs(q["Mh"].to_3x3().col[0].length - 1) > .01 else {**q, "U": q["U"] * k}, name, nm=nm)

# e) 얼굴만 보면? 똑같은 얼굴 셋. 가운데가 가발을 벗는다
CE, CE1 = ((9.0, -.70, 1.20), (0, .14, 1.22), 62), ((6.7, .10, 1.34), (0, .12, 1.33), 62)
def wig():
    nets("w", lambda p: np.maximum(np.maximum(AF.skull(p, .030) - .006 * vn(p / A_(.04, .025, .04)), -AF.skull(p, .006)), np.where(p[..., 0] > .05, .075 - p[..., 2] + .10 * np.abs(p[..., 1]), -.10 - p[..., 2])), (-.30, -.30, -.16), (.30, .30, .30), "n2", .010)
def s_e(n=50):
    kit(); road(31, -3.0); group("wig", wig); fix()
    def build(p, i):
        out = {}; off = ss(i, 20, 26); lk = ss(i, 27, 30)
        for j, y in enumerate((-.72, 0, .72)):
            x = -.35 if j != 1 else .18; b = (i / 9 + j * .5) % 1; hopz = .055 * abs(math.sin(math.pi * 2 * b)) * (1 - ss(i, 14, 18)); M = T3(x, y, hopz) @ E(0, 0, -y * 9)
            if j == 1:
                R0, R1 = V((.28, -.24, 1.05)), V((.05, -.42, 2.02)); k = pose(head=(-3 - 4 * lk, 7 * off, 0), hl=(.05, .36, .92 + .1 * off), el=(0, 1, -.3), er=(0, -1, 0)); k = reach(k, M, hr=M @ R0.lerp(V((.06, -.34, 1.74)), ss(i, 14, 19)).lerp(R1, off)); q = co("c1", k, M, band=None, hair="hair"); H_ = q["Mh"] @ SC_(q["U"]); W1 = Matrix.Translation(q["hr"] + V((.0, .20, .0))) @ E(18, 0, 0) @ SC_(q["U"]); W = Matrix.Translation(H_.translation.lerp(W1.translation, off)) @ (H_ if off < .5 else W1).to_3x3().to_4x4(); put("wig", W); put("band", W)
                f = {**FACES["smug"]} if off > .4 else mixf("smug", "shock", .0); f = {**f, "mouth": "smile"}; off > .4 and f.update(JOY); face(q, nm="f1", **f); out["wig"] = W.translation
            else:
                arm_ = ss(i, 27, 31); k = pose(head=(-3, (4 * math.sin(i * .5 + j)) * (1 - arm_), (22 if j == 0 else -22) * arm_), hl=(.28, .24, 1.05 - .0), hr=(.28, -.24, 1.05), el=(-.2, 1, -.5), er=(-.2, -1, -.5)); q = co(f"c{j}", k, M); f = {**FACES["smug"]} if i < 27 else {**FACES["shock"], "mouth": "o"}; face(q, nm=f"f{j}", **f, look=((.032 if j == 0 else -.032) * arm_, 0))
            out[f"h{j}"] = q["head"]
        leaves(i, 12, 14, (-3, -.8)); return dict(a=out, cam=mixc(CE, CE1, ss(i, 8, 30)))
    return loop(n, build, CE, a=dict(hz=HZ(CE)), **GOLD_)

# f) 매일 아침 인사하며 지나가는 그 얼굴(네 번의 아침: 맑음·비·눈·꽃가루 대신 옷차림으로)
CF, CF1 = ((8.0, -1.35, 2.05), (0, -.10, 1.34), 62), ((7.4, .75, 1.78), (0, -.12, 1.36), 62)
DAYS = (dict(top="blue", bot="denim"), dict(top="mustard", bot="uni2"), dict(top="red", bot="denim", hat="beanie", hatc="cream"), dict(top="teal", bot="khaki"))
def brolly():
    for k in range(8):
        a, b = k * TAU / 8, (k + 1) * TAU / 8; R_ = [(0, 0, .30), *[(r * math.cos(t), r * math.sin(t), z) for r, z in ((.34, .22), (.60, .02)) for t in (a, b)]]; mesh(f"u{k}", R_, [(0, 1, 2), (1, 3, 4, 2), (2, 1, 0), (2, 4, 3, 1)], ("red", "cream")[k % 2])
    rod("us", (0, 0, .34), (0, 0, -.92), .014, "steel", None, 8); tube("uh", [(0, 0, -.9), (0, 0, -1.0), (.03, 0, -1.05), (.07, 0, -1.03)], [.02] * 4, "wood", 8)
def s_f(n=50):
    kit(); road(41, -3.0); group("umb", brolly); fix(); N_ = 12.5
    def build(p, i):
        d = min(3, int(i / N_)); u = (i - d * N_) / N_; x = .15 + .12 * math.sin(math.pi * u); y = 1.60 - 2.75 * (.15 * u + .85 * (3 * u * u - 2 * u ** 3)) if d < 3 else 1.95 - 1.75 * ss(u, 0, .7); b = i / 6.5; z = .05 * abs(math.sin(TAU * b)); wv = .10 * math.sin(i * 1.5); out = {}
        M = T3(x, y, z) @ E(0, 0, -50 if d < 3 or u < .6 else -50 + 46 * ss(u, .6, .9)); k = jog(b, head=(-6, 5 * math.sin(i * .6), 34 if d < 3 else 20 * (1 - ss(u, .6, .9)))); k["hr"] = (.22, -.50 + wv, 1.55); k["er"] = (0, -1, -.3)
        if d == 1: k["hl"] = (.24, .16, 1.16)
        q = co("c", k, M, band=None if d == 2 else "band", **DAYS[d]); face(q, nm="f", **{**JOY, "mouth": "O" if (i // 3) % 2 else "smile"}, look=(0, 0)); d == 1 and put("umb", Matrix.Translation(q["hl"] + V((-.05, .10, .88))) @ E(6 * math.sin(i * .5), 4, 0)); out["co"] = q["head"]
        G_ = T3(-.75, -.92, 0) @ E(0, 0, 24); nod = 14 * math.sin(math.pi * max(0, min(1, (u - .25) / .5))); g = me("g", pose(head=(nod - 2, 0, 20 - 46 * u), chest=(nod * .4, 0, 0), hl=(.04, .28, .84), hr=(.04, -.28, .84)), G_, face="dot"); out["head"] = g["head"]
        rn = random.Random(5)
        if d == 1: [rod(f"rn{k}", p_, p_ + V((0, -.03, -.22)), .007, "screen", .004, 5) for k in range(60) for p_ in [V((rn.uniform(-2, 1.8), rn.uniform(-2, 2), (rn.uniform(0, 3.2) - .42 * i) % 3.2 + .1))]]
        elif d == 2: [nets(f"sn{k}", lambda q_, c=c: np.linalg.norm(q_ - c, axis=-1) - .026, c - .035, c + .035, "snow", .014) for k in range(55) for c in [A_(rn.uniform(-2, 1.8), rn.uniform(-2, 2) + .1 * math.sin(i * .3 + k), (rn.uniform(0, 3.2) - .09 * i) % 3.2 + .05)]]
        else: leaves(i, 12, 3 + d)
        out["day"] = V((d, 0, 0)); return dict(a=out, cam=mixc(CF, CF1, p))
    return loop(n, build, CF, a=dict(hz=HZ(CF)), **GOLD_)

# g) 위에서: 운동복 주머니를 뒤집으니 아무것도 없다. 나비만 나온다
CG, CG1 = ((4.7, -1.05, 3.4), (.05, .05, .97), 60), ((4.2, .50, 3.2), (.05, .05, 1.0), 60)
def bug():
    for s in (1, -1): group(f"bw{s}", lambda s=s: (mesh("w", [(0, 0, 0), (.07, s * .05, 0), (.10, s * .13, 0), (.02, s * .15, 0), (-.03, s * .07, 0)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], "mustard"), mesh("v", [(-.01, 0, 0), (-.03, s * .07, 0), (-.06, s * .11, 0), (-.10, s * .07, 0), (-.07, s * .01, 0)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], "red")))
    group("bb", lambda: (rod("b", (-.06, 0, 0), (.06, 0, 0), .012, "gun", .009, 8), [rod(f"a{s}", (.06, 0, 0), (.11, s * .03, .03), .003, "gun", None, 4) for s in (1, -1)]))
def s_g(n=38):
    kit(); road(52, -2.6); bug(); fix()
    def build(p, i):
        u = ss(i, 7, 11); pt = .5 + .5 * math.sin(i * 1.6) if i < 7 else 0; sg = ss(i, 20, 25); M = T3(.05, 0, 0) @ E(0, 0, 4); hp = V((.16, .30, .60)); hn = V((.16, -.30, .60)); out_ = V((.06, .24, .0)) * u
        L_ = hp.lerp(hp + V((.10, .20, .02)), u).lerp(V((.24, .50, 1.02)), sg); R_ = hn.lerp(hn + V((.10, -.20, .02)), u).lerp(V((.24, -.50, 1.02)), sg); k = pose(head=(-20 + 15 * (1 - u) + 4 * math.sin(i * .5), 8 * sg, 3 * math.sin(i * .4)), chest=(-2, 0, 0), el=(0, 1, -.2), er=(0, -1, -.2), gl=(0, .5, 1), gr=(0, -.5, 1)); k = reach(k, M, hl=M @ (L_ + V((0, 0, .03 * pt))), hr=M @ (R_ + V((0, 0, .03 * (1 - pt) * (i < 7))))); q = co("c", k, M)
        for s in (1, -1):                                                                                  # 뒤집힌 주머니 안감
            if u > .1: a = M @ V((.13, s * .185, .56)); b = a + M.to_3x3() @ V((.05, s * .15 * u, -.17 * u + .012 * math.sin(i * .9))); nets(f"pk{s}", lambda p_, a=a, b=b: smin(cone(p_, A_(*a), A_(*b), .050, .078), np.linalg.norm(p_ - A_(*b), axis=-1) - .080, .02) - .010 * vn(p_ / .03), np.minimum(A_(*a), A_(*b)) - .11, np.maximum(A_(*a), A_(*b)) + .11, "mayo", .010)
        f = {**FACES["smug"], "mouth": "smile"} if i < 6 else {**FACES["shock"], "mouth": "O"} if i < 20 else {**FACES["sad"], "mouth": "wob"}; lk = (.0, -.034) if 6 <= i < 14 else (.0, .0) if i >= 20 else (.01, -.01); t = max(0, i - 11) / 26
        if t > 0: c = V((.45 + .05 * t, .46 + .16 * t + .07 * math.sin(i * .7), .66 + 1.05 * t + .05 * math.sin(i * 1.3))); B_ = Matrix.Translation(c) @ E(0, -35, 120 + 60 * math.sin(i * .2)) @ SC_(1.0); put("bb", B_); [put(f"bw{s}", B_ @ E(s * (18 + 52 * abs(math.sin(i * 1.5))), 0, 0)) for s in (1, -1)]; lk = (max(-.03, min(.03, (c.y - .05) * .07)), .012) if i < 20 else lk
        face(q, nm="f", **f, look=lk); leaves(i, 8, 23, (-2.5, .2)); return dict(a=dict(head=q["head"], pk=M @ V((.18, .36, .46))), cam=mixc(CG, CG1, p))
    return loop(n, build, CG, sun=(.55, .95, .72), amb=.22, pow=3.5)

# h) 높은 곳에서: 뒤에 아침 운동 줄이 차곡차곡 밀린다
CH, CH1 = ((10.2, 3.6, 5.6), (.35, .25, .95), 60), ((9.0, 3.9, 7.0), (-.35, .15, .95), 60)
def s_h(n=40):
    kit(); road(63, 1.9, gy=2.05, wl=False); fix(); CL = (dict(), dict(top="red", bot="khaki", hair="hair"), dict(top="mustard", bot="denim", hair="gor"), dict(top="teal", bot="uni2", hair="hair"), dict(top="cream", bot="denim", hair="hair"), dict(top="plum", bot="khaki", hair="gor")); BD = ("band", "bandy", "bandt", "band", "bandt", "bandy"); AR = (0, 3, 10, 16, 22, 28)
    def build(p, i):
        out = {}; G_ = T3(2.15, 0, 0) @ E(0, 0, 180); sh = math.sin(i * 2.6); g = person("g", reach(pose(head=(-3, 0, 4 * sh), hip=(-3, 0, 0), hl=(.02, .34, .9), er=(0, -1, -.3)), G_, hr=V((1.74, .14, 1.12 + .01 * sh))), ME_, ("belt",), G_, cut=("hand1",)); put("fcap", g["Mh"] @ SC_(g["U"]) @ T3(-.012, 0, .035) @ E(0, -15, 0)); hand("gp", g["hr"] + V((-.05, 0, .03)), (-1, 0, .05), k=1.9); out["head"] = g["head"]
        for j, a in enumerate(AR):
            x1 = 1.02 - .74 * j; u = min(1, max(0, (i - a + 9) / 9)) if j else 1; x = x1 - 3.4 * (1 - u) ** 1.3; push = sum(max(0, 1 - abs(i - b - .7 * (l - j)) / 2.2) for l, b in enumerate(AR) if l > j) ; x += .07 * min(1, push); sq = .06 * min(1, push) + .07 * max(0, 1 - abs(i - a) / 2.5)
            if x < -7.5: continue
            M = T3(x, .05 * (-1) ** j, 0) @ E(0, 7 * min(1, push), 0) @ Matrix.Diagonal((1 - sq * .6, 1 + sq, 1 - sq, 1)); pk = math.sin(i * .35 + j * 1.7)
            if u < 1: q = co(f"c{j}", jog(i / 7 + j * .3, head=(-6, 0, 0)), M, BD[j], face="dot", **CL[j])
            else: q = co(f"c{j}", pose(head=(-10, 16 * pk * (j > 0), 8 * pk), chest=(2, 12 * pk * (j > 0), 0), hl=(.10, .30 + .1 * max(0, push), .92), hr=(.10, -.30 - .1 * max(0, push), .92)), M, BD[j], face="dot", **CL[j])
            out[f"h{j}"] = q["head"]; puffs(f"pu{j}", (x1 + .2, 0, .02), (i - a + 1) / 8, 5, .9, j) if j else None
        leaves(i, 16, 33, (-5, 3), (-3, 3)); return dict(a=out, cam=mixc(CH, CH1, ss(i, 4, 34)))
    return loop(n, build, CH, a=dict(hz=HZ(CH)), **GOLD_)

# i) 아래에서: 웃을까 찡그릴까, 알 수 없는 표정
CI, CI1 = ((3.55, -.75, .98), (.55, .02, 1.33), 58), ((3.0, .25, .92), (.55, .0, 1.37), 56)
def s_i(n=44):
    kit(); road(71, -2.8); fix()
    KEY = [(0, "blank"), (7, "up"), (14, "glare"), (22, "joy"), (28, "glare"), (34, "one")]
    FS = dict(blank=dict(eL=(1.10, .16, .06, 0, 0, .024), eR=(1.10, .16, .06, 0, 0, .024), brow=((0, .004), (0, .004)), mouth="wob"), up=dict(eL=(1.14, .06, .0, .030, .030, .024), eR=(1.14, .06, .0, .030, .030, .024), brow=((-.15, .030), (-.15, .018)), mouth="o"), glare={**FACES["glare"], "eL": (1.16, .26, .16, 0, -.004, .024), "eR": (1.16, .26, .16, 0, -.004, .024), "brow": ((.42, .0), (.42, .0)), "mouth": "frown"}, joy={**JOY, "eL": (1.12, .0, .16, 0, 0, .030), "eR": (1.12, .0, .16, 0, 0, .030)}, one=dict(eL=(1.18, .0, .0, 0, 0, .024), eR=(1.06, .34, .18, 0, 0, .024), brow=((-.25, .046), (.38, -.004)), mouth="wob"))
    def build(p, i):
        m = lambda x, y, u: tuple(a + (b - a) * u for a, b in zip(x, y)); j = max(k for k, (a, _) in enumerate(KEY) if i >= a); a, nm_ = KEY[j]; B = FS[nm_]; A0 = FS[KEY[max(0, j - 1)][1]]; u = ss(i, a - .5, a + 2.5); f = dict(eL=m(A0["eL"], B["eL"], u), eR=m(A0["eR"], B["eR"], u), brow=tuple(m(x, y, u) for x, y in zip(A0["brow"], B["brow"])), mouth=(A0 if u < .5 else B)["mouth"]); up = 1 if nm_ == "up" else 0; lean = ss(i, 14, 20) * .10
        M = T3(.50 + lean, 0, 0) @ E(0, 0, 3 * math.sin(i * .3)); k = pose(head=(3 - 5 * up + (5 if nm_ == "glare" else -3) * u, (9 if nm_ in ("up", "one") else 0) * u, 0), chest=(3 + 30 * lean, 0, 0), el=(0, 1, -.5), er=(.2, -1, -.6)); k = reach(k, M, hl=M @ V((.26, .10, .90)), hr=M @ V((.20, -.13, .96 if nm_ not in ("up", "one") else 1.00 + .012 * math.sin(i * 1.2)))); q = co("c", k, M); face(q, nm="f", **f); leaves(i, 12, 43, (-2.2, .2), sp=.6); return dict(a=dict(head=q["head"]), cam=mixc(CI, CI1, p))
    return loop(n, build, CI, a=dict(hz=HZ(CI)), sun=(.30, 1.0, .55), amb=.20, pow=3.6)

# j) 이번엔 보는 사람을 막는다: 앞으로 내민 손바닥, 뒤에서 고개를 내미는 대대장
CJ, CJ1 = ((6.6, -.10, 1.36), (0, .10, 1.38), 60), ((6.0, .10, 1.44), (0, .08, 1.38), 60)
def s_j(n=58):
    kit(); road(81, -2.8); fix()
    def build(p, i):
        f = math.sin(TAU * i / 29); sh = .008 * math.sin(i * 2.6); in_ = hop(i, 0, 5, 1.5); G_ = T3(.0, -.08, 0) @ E(0, 0, 3); P_ = V((.46 + .10 * in_, -.56, .92 + .22 * in_ + sh)); k = pose(chest=(-3, 0, 6), head=(3, -6 * f, 14 * f), hl=(.16, .32, .96), el=(0, 1, -.4), er=(.1, -1, -.3)); k = reach(k, G_, hr=P_ - V((.06, 0, .04))); q = person("g", k, ME_, ("belt",), G_, cut=("hand1",)); put("fcap", q["Mh"] @ SC_(q["U"]) @ T3(-.012, 0, .035) @ E(0, -15, 0)); hand("gp", q["hr"] + V((.05, 0, .02)), (1, .05, .05), (.0, -.10, 1), k=2.5)
        bl = i % 23 in (11, 12); face(q, nm="fg", **({**FACES["sad"], "eL": None, "eR": None, "mouth": "wob"} if bl else {**mixf("sad", "shock", .5 + .5 * f), "mouth": "wob"}), **({} if bl else dict(look=(.032 * f, 0)))); sweat(q, i, 3); pe = hop(i, 6, 13, 1.3); C_ = T3(-.52, .20 + .42 * pe, 0) @ E(-9 * pe, 0, -8); c = co("c", pose(head=(0, -12 * pe + 4 * math.sin(i * .35), -12), hl=(.06, .34, .88), hr=(.10, -.22, .9)), C_); face(c, nm="fc", eL=(1.16, .0, .0, -.02 * f, 0, .024), eR=(1.08, .30, .14, -.02 * f, 0, .024), brow=((-.22, .042), (.32, .0)), mouth="wob" if (i // 15) % 2 else "o"); leaves(i, 12, 53, (-3, -.6)); return dict(a=dict(head=q["head"], co=c["head"], palm=P_), cam=mixc(CJ, CJ1, p))
    return loop(n, build, CJ, a=dict(hz=HZ(CJ)), **DAWN_)
def shot(f): KIT.clear(); return f()
SHOTS = {k: (lambda f=f: shot(f)) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i, j=s_j).items()}
if __name__ == "__main__": main(SHOTS)
