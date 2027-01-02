"""MD181 군대를 제비뽑기로 정한다고? 3D(태국의 입영 추첨을 본뜬 개략: 지붕만 있는 넓은 강당, 항아리, 빨강·검정 카드. 국기·휘장·왕실·종교 그림, 쓰러지거나 다치는 모습 없음). 앞=+X(카메라 쪽), 화면 오른쪽=+Y.
샷: a 항아리에서 반쯤 나온 빨간 카드 / b 강당에 모인 사람들(높은 곳) / c 거대한 두 카드 사이 / d 번쩍 든 손 하나 / e 갈림길 / f 여섯 칸 달력 길 / g 공중에서 도는 카드(위에서) / h 손의 물결 / i 항아리 속(바로 위에서) / j 손안을 엿보는 얼굴 / k 도는 카드와 나
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_lot.py <샷,…> px3/MD181 [장 번호,…]"""
from assets_px_gate import *
from assets_px_isleship import palm as ptree
YO = dict(top="mustard", bot="denim", boot="khaki", sole="boot", hat="hair", nape=-.10, cargo=False, face="none")     # 나(스물한 살)
CLS = (dict(top="teal", bot="khaki"), dict(top="paper", bot="denim"), dict(top="blue", bot="khaki"), dict(top="plum", bot="denim"), dict(top="leaf2", bot="denim"), dict(top="slaw2", bot="khaki"))
NOON = dict(sun=(.55, .85, 1.15), amb=.25, pow=3.3); SIDE = dict(sun=(.50, 1.05, .62), amb=.21, pow=3.5); STAGE = dict(sun=(.85, .55, 1.0), amb=.15, pow=3.5)
def yo(nm, k, M, gear=(), **w): return person(nm, k, {**YO, **w}, gear, M)
# ---------------- 소품 ----------------
def jar(nm="jr", M=None, k=1.0, neck=.19):
    """유약 바른 항아리. 바닥 z 0, 입구 z .60, 반지름 약 .30. 속이 비어 있다"""
    M = (M or Matrix.Identity(4)) @ SC_(k); N = 40; P = [(.0, .0), (.17, 0), (.20, .03), (.275, .14), (.315, .27), (.300, .39), (.235, .48), (neck, .525), (neck, .56), (neck + .045, .585), (neck + .045, .615), (neck, .62), (neck - .02, .58), (neck - .015, .50), (.25, .42), (.27, .27), (.22, .10), (.0, .05)]
    def lathe(nm_, P, c): mesh(nm_, [M @ V((r * math.cos(TAU * j / N), r * math.sin(TAU * j / N), z)) for r, z in P for j in range(N)], [(a * N + j, a * N + (j + 1) % N, (a + 1) * N + (j + 1) % N, (a + 1) * N + j) for a in range(len(P) - 1) for j in range(N)], c, True)
    lathe(nm, P, "copper")
    for q, (z0, r0, z1, r1, c) in enumerate(((.205, .306, .235, .315, "cream"), (.315, .318, .345, .314, "cream"), (.020, .204, .050, .219, "boot"))): lathe(f"{nm}b{q}", [(r0, z0), (r0 + .006, z0 + .004), (r1 + .006, z1 - .004), (r1, z1)], c)
    for j in range(16): a = TAU * (j + .5) / 16; nets(f"{nm}d{j}", lambda p, a=a: np.linalg.norm(p - A_(*(M @ V((.318 * math.cos(a), .318 * math.sin(a), .275)))), axis=-1) - .020 * k, M @ V((.318 * math.cos(a), .318 * math.sin(a), .275)) - V((.03 * k,) * 3), M @ V((.318 * math.cos(a), .318 * math.sin(a), .275)) + V((.03 * k,) * 3), "mustard", .009 * k)
def card_kit():
    """추첨 카드(개략: 색만 다른 종이, 글자 없음). 가운데 원점, 폭 .17 높이 .26, 앞면 +X"""
    for n, c in (("red", "jam"), ("blk", "gun")): group("cd" + n, lambda c=c: (bx("b", I4, (.006, .085, .130), c, .004), [bx(f"e{s}{a}", T3(.0065, *((s * .070, 0) if a else (0, s * .113))), (.0015, *((.004, .113) if a else (.070, .004))), "cream", 0) for s in (-1, 1) for a in (0, 1)], [bx(f"f{s}{a}", T3(-.0065, *((s * .070, 0) if a else (0, s * .113))), (.0015, *((.004, .113) if a else (.070, .004))), "cream", 0) for s in (-1, 1) for a in (0, 1)]))
    group("slip", lambda: (bx("b", I4, (.010, .060, .095), "paper", .004), bx("t", T3(.011, 0, 0), (.002, .062, .014), "mustard", 0), bx("t2", T3(.0115, 0, .05), (.001, .045, .003), "khaki", 0)))
def desk(x, y, w=.85, d=.36, h=.62, c="teal"):
    """천을 덮은 책상"""
    nets(f"dk{x}{y}", lambda p: np.maximum(rbox(p, T3(x, y, h / 2), (d, w, h / 2), .03) - .012 * np.sin((p[..., 1] + p[..., 0]) * 26) * np.clip((h - .05 - p[..., 2]) * 4, 0, 1) - .006 * vn(p / .06), .03 - p[..., 2]), (x - d - .05, y - w - .05, 0), (x + d + .05, y + w + .05, h + .05), c, .020); bx(f"dt{x}{y}", T3(x + d + .006, y, h - .06), (.008, w - .02, .018), "cream", .003)
def hall(x0=-5.5, w=4.6, h=3.5, posts=True, palms=True, seed=2, near=True):
    """지붕만 있는 강당: 반질한 바닥 타일, 초록 기둥, 골함석 지붕, 밖은 야자수와 햇빛"""
    rn = random.Random(seed); nx, ny = int((8 - x0) / .62), int(2 * w / .62)
    SA.merged("ft0", [(x0 + .31 + .62 * a, -w + .31 + .62 * b, -.03, .302, .302, .03) for a in range(nx) for b in range(ny) if (a + b) % 2], "paper"); SA.merged("ft1", [(x0 + .31 + .62 * a, -w + .31 + .62 * b, -.03, .302, .302, .03) for a in range(nx) for b in range(ny) if not (a + b) % 2], "tile"); bx("fb", T3((x0 + 8) / 2, 0, -.08), ((8 - x0) / 2, w, .03), "wall", 0)
    LD.ground(lambda X, Y: .10 * (LD.fb(X * .5, Y * .5, 4) - .5) - .16, (-60, 9), (-26, 26), "leaf", 200, 160); LD.tufts("hg", [(x0 - rn.uniform(.3, 6), rn.uniform(-7, 7), -.13) for _ in range(260)], .24, "leaf2", 8, 4)
    if posts:
        for s in (-1, 1):
            for k, x in enumerate((x0 + .2, x0 + 2.6, x0 + 5.0)): rod(f"po{s}{k}", (x, s * (w - .25), 0), (x, s * (w - .25), h), .085, "leaf2", None, 12); rod(f"pp{s}{k}", (x, s * (w - .25), 0), (x, s * (w - .25), .22), .14, "cream", .12, 12)
        rod("bm", (x0 + .2, -w, h - .2), (x0 + .2, w, h - .2), .07, "leaf2", None, 8); [rod(f"tr{k}", (x0 + .2, -w + .8 * k, h - .2), (x0 + .2, -w + .8 * k + .4, h + .35), .03, "leaf2", None, 6) for k in range(int(2 * w / .8))]; [rod(f"rf{k}", (x0, -w - .3 + .17 * k, h + .40), (2.2, -w - .3 + .17 * k, h + .75), .088, "teal" if k % 2 else "tile", None, 8) for k in range(int((2 * w + .6) / .17) + 1)]
    if palms: [ptree(h_, 30 + k, ("leaf", "leaf2"), at=(x0 - dx, y, -.2), tag=f"q{k}") for k, (dx, y, h_) in enumerate(((1.6, -2.9, 3.7), (2.8, -1.1, 4.5), (3.6, 1.2, 4.9), (1.9, 2.8, 3.9), (5, 4.6, 5.0), (4.6, -5, 5.0)))]
    bx("fw", T3(x0 - .05, 0, .28), (.05, w, .28), "cream", .01); bx("fc", T3(x0 - .05, 0, .59), (.09, w, .035), "leaf2", .01)
def chair(nm, M, c="red"):
    bx(nm + "s", M @ T3(0, 0, .30), (.17, .17, .020), c, .02); bx(nm + "b", M @ T3(-.17, 0, .52) @ E(0, -8, 0), (.018, .17, .17), c, .02); [rod(f"{nm}l{a}{b}", M @ V((a * .15, b * .15, 0)), M @ V((a * .13, b * .13, .30)), .016, c, None, 6) for a in (-1, 1) for b in (-1, 1)]
def fan_(x, y, i, h=1.5):
    rod("fnp", (x, y, 0), (x, y, h), .025, "steel", None, 8); rod("fnb", (x, y, 0), (x, y, .05), .20, "gun", .18, 16); M = T3(x, y, h) @ E(0, 0, -30 * (1 if y > 0 else -1) + 14 * math.sin(i * .12)); [tube(f"fng{r}", [M @ V((.10, r * math.cos(a), r * math.sin(a))) for a in (TAU * k / 24 for k in range(25))], [.008] * 25, "steel", 5) for r in (.10, .19, .28)]; [rod(f"fns{k}", M @ V((.11, .05 * math.cos(k * .7), .05 * math.sin(k * .7))), M @ V((.10, .28 * math.cos(k * .7), .28 * math.sin(k * .7))), .005, "steel", None, 4) for k in range(9)]
    for k in range(3): a = i * 1.9 + k * TAU / 3; u, v = V((0, math.cos(a), math.sin(a))), V((0, -math.sin(a), math.cos(a))); mesh(f"fnv{k}", [M @ (V((.05, 0, 0)) + u * .03 - v * .03), M @ (V((.03, 0, 0)) + u * .24 - v * .07), M @ (V((.07, 0, 0)) + u * .25 + v * .08), M @ (V((.05, 0, 0)) + u * .03 + v * .03)], [(0, 1, 2, 3), (3, 2, 1, 0)], "blue")
def arm_up(q, c):
    """번쩍 든 팔: 머리 위로 보이게 소매와 편 손을 길게"""
    a, b = A_(*q["shoR"]), A_(q["shoR"].x + .03, q["shoR"].y - .17, q["head"].z + .30); nets("au", lambda p: cone(p, a, b, .105, .088) - .006 * vn(p / .05), np.minimum(a, b) - .13, np.maximum(a, b) + .13, c, .016); hand("mh", V(tuple(b)) + V((.0, 0, .07)), (1, 0, 0), k=2.0)
def mini_kit(poses, sets=CLS, tag="mn"):
    """여러 사람을 한 메시로 합쳐 많이 찍어 낸다. poses={이름: 자세}"""
    for pn, k in poses.items():
        for j, c in enumerate(sets):
            o0 = set(bpy.data.objects); q_ = person("m", k, {**YO, **c, "face": "dot"}, (), I4.copy(), res=.014, cut=("hand1",) if pn == "u" else ()); pn == "u" and arm_up(q_, c["top"]); bpy.context.view_layer.update(); ob = [o for o in bpy.data.objects if o not in o0]; vs, fs, mi, ms = [], [], [], []
            for o in ob:
                b = len(vs); vs += [tuple(o.matrix_world @ v.co) for v in o.data.vertices]; sl = [s.material for s in o.material_slots] or [None]; [ms.append(s_) for s_ in sl if s_ not in ms]
                for pl in o.data.polygons: fs.append([b + v for v in pl.vertices]); mi.append(ms.index(sl[min(pl.material_index, len(sl) - 1)]))
            me_ = bpy.data.meshes.new("mini"); me_.from_pydata(vs, [], fs); [me_.materials.append(m_) for m_ in ms]; me_.polygons.foreach_set("material_index", mi); me_.polygons.foreach_set("use_smooth", [True] * len(mi)); me_.update(); clear(ob); o = bpy.data.objects.new("mini", me_); bpy.context.collection.objects.link(o); keep(f"{tag}{pn}{j}", [o])

def slips():
    """책상 위에 흩어진 접힌 종이와 부채"""
    rn = random.Random(12); [put("slip", T3(.50 + rn.uniform(-.2, .2), y, DH + .015) @ E(0, 90, rn.uniform(0, 360)) @ SC_(.9)) for y in (.10, .24, .42, .55, .70, -.86, -1.0)]
# a) 항아리 너머: 빨간 카드가 반쯤 올라온다
JX = .52; JY_ = -.36; JK = .74; DH = .40
CA, CA1 = ((5.9, -.50, 1.30), (0, .02, 1.17), 62), ((4.9, -.12, 1.22), (0, .0, 1.19), 62)
def s_a(n=40):
    hall(); card_kit(); desk(.50, 0, 1.25, .30, DH); jar("jr", T3(JX, JY_, DH), JK); slips(); fix(); JT = V((JX, JY_, DH + .62 * JK))
    def build(p, i):
        up = .50 + .50 * hop(i, 0, 7, 1.2); sh = math.sin(i * 2.7) * .008; C_ = JT + V((.0, sh, -.06 + .17 * up)); lean = ss(i, 3, 9); M = T3(.0, .13 + .010 * math.sin(i * 2.9), .03 * math.sin(math.pi * ss(i, 3, 9))) @ E(0, 0, -3)
        H_ = C_ + V((-.01, -.03, .20)); k = pose(chest=(5 - 9 * lean, 0, 0), head=(10 - 15 * lean, -5 * lean, 3 * math.sin(i * .5)), hl=(.20 + .10 * lean, .40, 1.05 + .30 * lean), el=(0, 1, -.2), er=(.1, -1, .4), gr=(0, 0, -1)); k = reach(k, M, hr=H_); q = yo("me", k, M); put("cdred", Matrix.Translation(q["hr"] + V((.045, .03, -.165))) @ E(5 * math.sin(i * 2.7), 4, 0) @ SC_(1.75)); c = q["hr"] + V((.045, .03, -.165))
        f = dict(FACES["shock"]); u = ss(i, 1, 5); f["eL"] = (1.24, 0, 0, -.030, -.020, .026 - .008 * u); f["eR"] = (1.24, 0, 0, -.030, -.020, .026 - .008 * u); f["mouth"] = "o" if i < 4 else "O" if i < 22 else "wob"; face(q, nm="f", **f); i > 6 and sweat(q, i, 3); fan_(-2.6, 2.2, i); [chair(f"ch{k}", T3(-2.6 - .2 * (k % 2), -2.6 + .55 * k, 0) @ E(0, 0, 8 * (-1) ** k), ("red", "blue")[k % 2]) for k in range(8)] if False else None
        return dict(a=dict(head=q["head"], card=c, jar=JT), cam=mixc(CA, CA1, ss(i, 2, 30)))
    return loop(n, build, CA, a=dict(hz=HZ(CA)), **STAGE)

# b) 높은 곳에서 본 강당: 줄지어 선 사람들과 앞쪽 책상
CB, CB1 = ((10.6, 3.0, 6.6), (-1.6, .1, .35), 56), ((10.0, -1.4, 5.2), (-2.0, .0, .55), 56)
def s_b(n=40):
    hall(-7.5, 4.8, 3.6, posts=False); card_kit(); mini_kit(dict(a=pose(hl=(.06, .27, .84), hr=(.06, -.27, .84)), b=pose(hl=(.22, .10, .98), hr=(.22, -.10, 1.02), head=(4, 6, 10)))); [rod(f"po{s}{k}", (x, s * 4.5, 0), (x, s * 4.5, 3.6), .085, "leaf2", None, 12) for s in (-1, 1) for k, x in enumerate((-7.2, -4, -.8))]
    nets("sg", lambda p: rbox(p, T3(-5.6, 0, .14), (1.0, 3.2, .16), .05), (-6.8, -3.4, 0), (-4.4, 3.4, .36), "wood", .05); group("dk", lambda: desk(0, 0, .7, .30, .55)); put("dk", T3(-5.1, 0, .30)); group("jr", lambda: jar("j", None, .85)); put("jr", T3(-5.05, 0, .85)); fix(); rn = random.Random(4); OB = []
    for r in range(13):
        for c in range(14): y = (c - 6.5) * .56 + .28 * (r % 2); OB.append((-3.6 + .70 * r + rn.uniform(-.05, .05), y + rn.uniform(-.05, .05), rn.choice("aab"), rn.randrange(6), rn.uniform(0, 6)))
    def build(p, i):
        for x, y, k, j, ph in OB:
            if abs(y) < .30: continue
            w = max(0, math.sin(i * .45 - x * .9 + ph * .25)) ** 6; put(f"mn{k}{j}", T3(x, y, .05 * w) @ E(2.5 * math.sin(i * .3 + ph), 0, 180 + 24 * math.sin(i * .11 + ph)) @ SC_(.58))
        u = i / n; q = yo("me", walk((i / 9) % 1, .30, .12, 4), T3(2.2 - 3.6 * u, 0, 0) @ E(0, 0, 180), size=.62); return dict(a=dict(me=q["head"], jar=V((-5.05, 0, 1.4))), cam=mixc(CB, CB1, ease(u)))
    return loop(n, build, CB, a=dict(hz=HZ(CB)), **NOON)

# c) 내 키보다 큰 두 카드
CC_, CC1_ = ((8.4, .0, .95), (0, .06, 1.34), 62), ((7.4, .25, 1.10), (0, .06, 1.36), 62)
def s_c(n=44):
    hall(-6, 4.6, 3.6); card_kit(); leaf_kit(); group("bird", lambda: (nets("b", lambda p: smin(ell(p, T3(0, 0, .07), (.085, .060, .060)), ell(p, T3(.06, 0, .135), (.045, .042, .042)), .03), (-.12, -.09, -.02), (.14, .09, .2), "screen", .009), rod("bk", (.10, 0, .135), (.145, 0, .128), .014, "slaw2", .002, 6), [nets(f"e{s}", lambda p, s=s: np.linalg.norm(p - A_(.085, s * .034, .148), axis=-1) - .010, (.06, s * .034 - .02, .12), (.11, s * .034 + .02, .17), "eye", .005) for s in (-1, 1)], mesh("t", [(-.07, .02, .07), (-.07, -.02, .07), (-.19, 0, .09)], [(0, 1, 2), (2, 1, 0)], "blue"))); fix(); K_ = 6.4
    def build(p, i):
        out = {}; fl = .04 * math.sin(i * .35); dr = ss(i, 12, 16) ** 2; bz = .05 * abs(math.sin(math.pi * ss(i, 16, 21))); zr = 2.6 * (1 - dr) + bz; ld = ss(i, 26, 38)
        B_ = T3(-.25, -.80, .90 + .10 + fl) @ E(2 * math.sin(i * .3), 0, 16); put("cdblk", B_ @ SC_(K_)); put("bird", B_ @ T3(0, .10, .84) @ E(0, 0, -30 + 30 * math.sin(i * .25)) @ SC_(1.25)); out["blk"] = B_ @ V((.05, 0, .1))
        R_ = T3(-.25, .84, .88 + zr) @ E(5 * ld, 0, -16); put("cdred", R_ @ SC_(K_)); out["red"] = R_ @ V((.05, 0, .1)); puffs("pu", (-.1, .84, .02), (i - 15) / 12, 11, 1.5)
        for j in range(24): u = (i - 17 - .55 * j) / 13; a = j * 2.4; 0 < u < 1 and bx(f"pg{j}", T3(.1 + .7 * u, .70 + .75 * math.cos(a) * u, 1.3 + .9 * u - 2.1 * u * u + .25 * math.sin(a)) @ E(170 * u + 40 * j, 120 * u, 30 * j), (.006, .060, .075), "mayo", .003)
        lk = ss(i, 9, 13) ; jp = .10 * math.sin(math.pi * ss(i, 15, 20)); M = T3(.35, .02 - .07 * ld, jp) @ E(-3 * ld, 0, 0); q = yo("me", pose(head=(-3, -6 * (1 - lk) + 6 * lk, -24 * (1 - lk) + 28 * lk), chest=(0, 0, -6 + 12 * lk), hl=(.14, .34, .98 + .22 * lk), hr=(.14, -.30, 1.0 + .08 * (1 - lk)), el=(0, 1, -.3), er=(0, -1, -.3)), M); f = {**JOY, "mouth": "smile"} if i < 10 else {**FACES["shock"], "mouth": "O" if i < 28 else "wob"}; face(q, nm="f", **f, look=(-.030 if i < 10 else .032, .012)); i > 16 and sweat(q, i, 3); out["head"] = q["head"]
        return dict(a=out, cam=mixc(CC_, CC1_, ss(i, 14, 40)))
    return loop(n, build, CC_, a=dict(hz=HZ(CC_)), **SIDE)

# d) 뽑기 전에 번쩍 든 손 하나
CD_, CD1_ = ((6.9, -.9, 1.05), (.2, .05, 1.38), 62), ((6.0, .25, 1.00), (.2, .08, 1.46), 62)
def s_d(n=38):
    hall(-6, 4.6, 3.6); fix(); PP_ = [(-.75, -.68), (-.75, .70), (-1.5, -.15), (-1.55, -1.15), (-1.5, 1.20), (-2.3, .55), (-2.3, -.65)]
    def build(p, i):
        up = hop(i, 7, 12, 1.5); M = T3(.35, .0, .05 * math.sin(math.pi * ss(i, 7, 12))); sh = math.sin(i * 2.5) * .01 * (i > 12); k = pose(head=(4 - 10 * max(0, up), -6 * up, 0), chest=(2, 5 * up, 0), hl=(.06, .29, .86), er=(0, -1, .2), hr=(.10, -.30 - .03 * up, .86 + 1.02 * up + sh), gr=(0, 0, 1 if up > .5 else -1)); up > .6 and k.update(hr=(.06, -.36 + sh, 1.95)); q = yo("me", k, M, cut=("hand1",) if up > .6 else ()); H_ = q["hr"]
        up > .6 and hand("gp", H_ + V((0, 0, -.02)), (1, 0, 0), k=1.75); f = {**FACES["glare"], "eL": (1.1, .2, .1, 0, 0, .024), "eR": (1.1, .2, .1, 0, 0, .024), "mouth": "grit"} if i < 7 else dict(FACES["shock"], eL=None, eR=None, brow=((-.6, .02), (-.6, .02)), mouth="grit") if i < 17 else {**mixf("sad", "smug", ss(i, 18, 23)), "mouth": "wob" if i < 24 else "smile"}; face(q, nm="f", **f); i > 6 and sweat(q, i, 2); out = dict(head=q["head"], hand=H_ + V((0, 0, .1)))
        for j, (x, y) in enumerate(PP_): t = ss(i, 10 + 1.2 * j, 14 + 1.2 * j); y0 = y + (.0 if abs(y) > .3 else .3); an = math.degrees(math.atan2(.0 - y0, .35 - x)); c = yo(f"o{j}", pose(head=(-4 * t + 2 * math.sin(i * .3 + j), 0, max(-62, min(62, an)) * t), chest=(0, 0, max(-20, min(20, an * .3)) * t), hl=(.06, .27, .84), hr=(.06, -.27, .84)), T3(x, y0, .02 * math.sin(math.pi * t)), **{**CLS[j % 6], "face": "none" if j < 2 else "dot"}); j < 2 and face(c, nm=f"fo{j}", **{**FACES["shock"], "mouth": "o"} if t > .5 else {**FACES["sleepy"]}, look=((.03 if y < 0 else -.03) * t, .01 * t))
        return dict(a=out, cam=mixc(CD_, CD1_, ss(i, 6, 20)))
    return loop(n, build, CD_, a=dict(hz=HZ(CD_)), **SIDE)

# e) 갈림길: 뒤에서 본 나, 그리고 돌아본다
CE_, CE1_ = ((8.2, .0, 3.3), (-1.0, .02, 1.05), 60), ((7.0, .10, 2.75), (-1.0, .04, 1.12), 60)
def signp(M, c, s): rod("sp", M @ V((0, 0, 0)), M @ V((0, 0, 1.25)), .045, "wood", .040, 8); mesh("sa", [M @ V(v) for v in [(x, s * y, z) for x in (.03, .075) for y, z in ((-.18, .92), (.30, .92), (.46, 1.07), (.30, 1.22), (-.18, 1.22))]], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)] + [(a, (a + 1) % 5, 5 + (a + 1) % 5, 5 + a) for a in range(5)], c)
def s_e(n=48):
    h = lambda X, Y: .10 * (LD.fb(X * .5, Y * .5, 4) - .5) * 2; w_ = lambda X: np.clip((-X + .2) / 5.5, 0, 1.4) * 2.1
    def cl(X, Y): a = np.abs(np.abs(Y) - w_(X)); return (a > .40 + .10 * LD.fb(X * 2, Y * 2, 7)).astype(int)
    LD.ground(h, (-60, 9), (-26, 26), (cl, ["khaki", "leaf"]), 420, 420, cx=0, cy=0); rn = random.Random(5); LD.tufts("tf", [(x, y, 0) for x, y in ((rn.uniform(-7, 3.5), rn.uniform(-4, 4)) for _ in range(900)) if abs(abs(y) - float(w_(np.array(x)))) > .55], .18, "leaf2", 8, 3); [ptree(hh, 60 + k, ("leaf", "leaf2"), at=(x, y, -.1), tag=f"q{k}") for k, (x, y, hh) in enumerate(((-7.5, 0, 4.6), (-4.6, -3.4, 3.8), (-4.4, 3.5, 3.8), (-10, -4.5, 5.4), (-10, 4.4, 5.4), (-12, -1.4, 5.6), (-12, 1.6, 5.2)))]
    card_kit(); group("sl", lambda: signp(T3(-2.1, -.62, 0) @ E(0, 0, 8), "leaf2", -1)); group("sr", lambda: signp(T3(-2.1, .62, 0) @ E(0, 0, -8), "slaw2", 1)); put("sl", I4); put("sr", I4)
    for k in range(6): u = (k + 1) / 7; x = -1.0 - 4.6 * u; bx(f"st{k}", T3(x, -float(w_(np.array(x))), .05), (.18, .24, .05), "cream", .03)                                                # 왼쪽: 여섯 칸 디딤돌
    fix()
    def build(p, i):
        tn = ss(i, 20, 26); hs = .5 + .5 * math.sin(i * .5); hd = 34 * math.sin(TAU * i / 20) * (1 - tn); M = T3(.35, .0, .04 * math.sin(math.pi * tn)) @ E(0, 0, 180 * (1 - tn) + 0); sg = ss(i, 27, 31); k = pose(head=(-4, 8 * sg * math.sin(i * .4), hd + 10 * math.sin(i * .42) * tn), hl=(.18 * sg + .05, .30 + .22 * sg, .86 + .34 * sg + .03 * math.sin(i * .9) * sg), hr=(.18 * sg + .05, -.30 - .22 * sg, .86 + .34 * sg + .03 * math.sin(i * .9 + 2) * sg), el=(0, 1, -.3), er=(0, -1, -.3)); q = yo("me", k, M, nape=-.17); tn > .6 and face(q, nm="f", **{**mixf("sad", "shock", .5 + .5 * math.sin(i * .42)), "mouth": "wob"}, look=(.032 * math.sin(i * .42), 0)); tn > .9 and sweat(q, i, 2); out = dict(head=q["head"]); a = i * 24
        C_ = T3(-3.5, 1.06, 1.32 + .06 * math.sin(i * .4)) @ E(0, 0, a); put("cdred" if math.cos(R(a)) > 0 else "cdblk", C_ @ SC_(2.9)); out["card"] = C_.translation; return dict(a=out, cam=mixc(CE_, CE1_, ss(i, 16, 34)))
    return loop(n, build, CE_, a=dict(hz=HZ(CE_)), **SIDE)

# f) 자원: 끝이 보이는 여섯 칸
CF_, CF1_ = ((7.4, -3.4, 3.0), (.0, -2.25, .86), 58), ((7.2, .95, 2.7), (.0, 1.32, .90), 58)
def s_f(n=42):
    hall(-5.5, 6.5, 3.6, posts=False); group("page", lambda: (bx("b", T3(0, 0, .02), (.30, .30, .022), "mayo", .01), bx("h", T3(-.235, 0, .045), (.060, .298, .006), "leaf2", .004), [bx(f"d{a}{b}", T3(-.08 + .11 * a, -.20 + .10 * b, .044), (.030, .032, .003), "n3", 0) for a in range(3) for b in range(5)])); group("chk", lambda: tube("c", [(.02, -.17, .07), (.16, -.04, .07), (-.16, .20, .07)], [.026] * 3, "red", 8)); group("bag", lambda: (nets("b", lambda p: rbox(p, T3(0, 0, .16), (.10, .20, .16), .05) - .006 * vn(p / .04), (-.14, -.25, 0), (.14, .25, .36), "blue", .013), tube("h", [(0, -.08, .30), (0, -.07, .38), (0, .07, .38), (0, .08, .30)], [.014] * 4, "gun", 8))); Y_ = [-2.1 + .72 * k for k in range(6)]; [put("page", T3(.25, y, .0)) for y in Y_]; leaf_kit(); fix()
    def build(p, i):
        u = i / 6.0; k = min(5, int(u)); f = min(1, u - k) if u < 6 else 1; h_ = ss(f, .15, .85); pos = -2.82 + .72 * (k + h_) if u < 6 else Y_[5]; z = .045 + .26 * math.sin(math.pi * h_); out = {}; dn = k + (h_ > .9)
        [put("chk", T3(.25, Y_[j], .0) @ SC_(min(1.0, .5 + .5 * ss(i, 6 * j + 5, 6 * j + 7)))) for j in range(min(6, dn))]; lg = math.sin(math.pi * h_); e_ = ss(i, 35, 38); M = T3(.25, pos, z) @ E(0, 0, 52 * (1 - e_)); q = yo("me", pose(head=(-4, 5 * math.sin(i * .5), -34 * (1 - e_)), hl=(.20, .30 + .2 * lg, 1.0 + .30 * lg + .55 * e_), hr=(.04, -.27, .86), el=(0, 1, 0), fl=(.12 * lg, .11, .09 + .12 * lg), fr=(-.10 * lg, -.11, .09 + .05 * lg)), M); put("bag", T3(*(q["hr"] - V((0, 0, .40))))); face(q, nm="f", **({**JOY, "mouth": "smile"} if (k % 2 == 0 or e_ > .3) else {**FACES["smug"]})); out["head"] = q["head"]; out["pg"] = V((.3, Y_[min(5, k)], .1)); puffs("pu", (.25, pos, .05), (i % 6 - 4.5) / 3 if i % 6 > 4 else 0, 4, .6, k)
        return dict(a=out, cam=mixc(CF_, CF1_, ss(i, 2, 38)))
    return loop(n, build, CF_, a=dict(hz=HZ(CF_)), **NOON)

# g) 위에서: 머리 위로 던진 카드가 눈앞에서 돈다
CG_, CG1_ = ((4.0, -.35, 5.2), (.02, .10, 1.22), 58), ((3.7, .30, 4.9), (.02, .12, 1.26), 58)
def s_g(n=42):
    hall(-5.5, 4.6, 3.6, posts=False, palms=False); card_kit(); rn = random.Random(7); fix(); SL_ = [(rn.uniform(-1.6, 1.4), rn.uniform(-1.3, 1.3), rn.uniform(0, 360)) for _ in range(0)]
    def build(p, i):
        t = i / n; w = math.sin(i * .35); M = T3(-.05, .0, 0); k = pose(head=(-30 + 4 * w, 5 * w, 5 * w), chest=(-6, 0, 0), hl=(.30, .34 + .04 * w, 1.34 + .06 * math.sin(i * .8)), hr=(.30, -.34 + .04 * w, 1.34 - .06 * math.sin(i * .8)), el=(0, 1, -.2), er=(0, -1, -.2), gl=(.3, 0, 1), gr=(.3, 0, 1)); q = yo("me", k, M); a = i * 27; C_ = T3(.62, .56 + .05 * w, 1.98 + .10 * math.sin(math.pi * 4 * t)) @ E(0, 42, 0) @ E(0, 0, a) ; put("cdred" if math.cos(R(a)) > 0 else "cdblk", C_ @ SC_(1.9)); face(q, nm="f", **{**FACES["shock"], "mouth": "O" if (i // 6) % 2 else "wob"}, look=(.030, .018)); i > 4 and sweat(q, i, 2)
        for j in range(24): an = TAU * j / 24 + i * .012; r = 1.18 + .05 * math.sin(i * .4 + j); u = ss(i, 4 + .8 * j, 8 + .8 * j); u > .02 and bx(f"pg{j}", T3(-.05 + r * math.cos(an), r * math.sin(an), .05 + .04 * math.sin(i * .5 + j)) @ E(0, 0, math.degrees(an)), (.14 * u, .125 * u, .012), ("mayo", "slaw")[j % 2], .006) or (u > .9 and bx(f"ph{j}", T3(-.05 + (r - .10) * math.cos(an), (r - .10) * math.sin(an), .070 + .04 * math.sin(i * .5 + j)) @ E(0, 0, math.degrees(an)), (.028, .12, .006), "red", .002))
        return dict(a=dict(head=q["head"], card=C_.translation), cam=mixc(CG_, CG1_, t))
    return loop(n, build, CG_, **SIDE)

# h) 손의 물결
CH_, CH1_ = ((9.2, -1.0, 4.0), (-1.0, .10, 1.10), 62), ((9.8, .9, 5.3), (-1.6, .10, .95), 62)
def s_h(n=42):
    hall(-9, 5.0, 3.8, posts=False); mini_kit(dict(a=pose(hl=(.06, .27, .84), hr=(.06, -.27, .84), head=(-4, 0, 0)), u=pose(hl=(.06, .27, .84), hr=(.04, -.36, 1.95), er=(0, -1, .2), head=(-8, -5, 0)))); fix(); rn = random.Random(8); OB = [(1.5 - .80 * r, (c - 5.5) * .62 + .31 * (r % 2), rn.randrange(6), rn.uniform(0, 6), rn.random()) for r in range(13) for c in range(12)]; order = sorted(range(len(OB)), key=lambda k: OB[k][4]); UP_ = {k for k in order if k not in (3, 5, 8, 10)}; UP_ = set([3, 5, 8, 10] + [k for k in order if k in UP_][:int(round(.444 * len(OB))) - 4])
    def build(p, i):
        for k, (x, y, j, ph, rr) in enumerate(OB):
            t0 = 4 + (1.5 - x) * 1.9 + 3 * rr; u = ss(i, t0, t0 + 3) if k in UP_ else 0; h_ = .09 * math.sin(math.pi * min(1, max(0, (i - t0) / 5))) if k in UP_ else 0; put(f"mn{'u' if u > .5 else 'a'}{j}", T3(x, y, h_ + .012 * math.sin(i * .5 + ph)) @ E(3 * math.sin(i * .4 + ph) * (1 if u > .5 else .4), 0, 8 * math.sin(ph + i * .1)) @ Matrix.Diagonal((1, 1, 1 + .05 * u * math.sin(i * .9 + ph), 1)))
        return dict(a=dict(c=V((0, 0, 1.2))), cam=mixc(CH_, CH1_, ease(i / n)))
    return loop(n, build, CH_, a=dict(hz=HZ(CH_)), **SIDE)

# i) 항아리 속: 손이 종이를 휘젓는다(색은 접혀 있어 보이지 않는다)
CI_, CI1_ = ((1.15, -.2, 5.3), (.0, .0, .80), 62), ((.75, .05, 4.3), (.0, .0, .80), 62)
def s_i2(n=30):
    hall(-5.5, 4.6, 3.6, posts=False, palms=False); card_kit(); desk(0, 0, 1.3, .8, .02, "teal"); jar("jr", T3(0, 0, .0), 1.9, .275); rn = random.Random(3); SL_ = [(rn.uniform(0, .36) ** .8 * 1.0, rn.uniform(0, TAU), rn.uniform(.40, .62), rn.uniform(-50, 50), rn.uniform(-50, 50), rn.uniform(0, 360)) for _ in range(95)]; fix()
    def build(p, i):
        a = i * .42; dv = ss(i, 0, 5) - ss(i, 22, 28); c = V((.16 * math.cos(a), .16 * math.sin(a), 1.02 - .36 * dv))
        for j, (r, t, z, x1, x2, x3) in enumerate(SL_):
            x, y = r * math.cos(t + .10 * i * dv), r * math.sin(t + .10 * i * dv); d = math.hypot(x - c.x, y - c.y); pu = max(0, 1 - d / .22) * dv; x += (x - c.x) * pu * .5; y += (y - c.y) * pu * .5; hh = math.hypot(x, y); s_ = min(1, .38 / max(hh, .01)); put("slip", T3(x * s_, y * s_, z + .05 * pu) @ E(x1 + 30 * math.sin(a + j) * pu, 90 + x2 * .5, x3 + 9 * i * pu) @ SC_(1.15))
        hd = V((1.15, .18, 1.75)); M = Matrix.Translation(c) @ (c - hd).to_track_quat("Z", "Y").to_matrix().to_4x4() @ E(0, 0, 25 * math.sin(a)); SA.palm("gp", M @ SC_(1.9), 1.0, -1, "skind", .30); nets("arm", lambda q: cone(q, A_(*c), A_(*hd), .095, .125), (-.5, -.5, .3), (1.5, .6, 2.1), "skind", .018); s0 = c.lerp(hd, .42); nets("slv", lambda q: cone(q, A_(*s0), A_(*hd), .145, .19) - .010 * vn(q / .05), (-.1, -.4, .9), (1.6, .7, 2.2), "mustard", .02)
        return dict(a=dict(hand=c), cam=mixc(CI_, CI1_, ss(i, 0, 26)))
    return loop(n, build, CI_, sun=(.55, .55, 1.3), amb=.22, pow=3.4)

# j) 손안을 엿보는 얼굴, 뒤에서 숨죽인 가족
CJ_, CJ1_ = ((5.1, -.50, 1.25), (.45, .06, 1.34), 62), ((4.0, .05, 1.20), (.50, .05, 1.33), 60)
def s_j2(n=36):
    hall(-5.5, 4.6, 3.6); group("bun", lambda: nets("b", lambda p: ell(p, T3(-.02, 0, .285), (.105, .115, .095)) - .010 * np.sin(np.arctan2(p[..., 1], p[..., 2] - .285) * 5 + p[..., 0] * 40), (-.17, -.17, .15), (.13, .17, .42), "hair", .010)); fix()
    def build(p, i):
        sh = math.sin(i * 2.7) * .008; op = ss(i, 16, 24); M = T3(.60, sh * .6, 0); P_ = V((.97, .0, 1.02 + .03 * op + sh)); k = pose(head=(9 - 2 * op, 0, 2 * math.sin(i * .5)), chest=(6, 0, 0), el=(.1, 1, -.7), er=(.1, -1, -.7), gl=(0, -1, .4), gr=(0, 1, .4)); k = reach(k, M, hl=P_ + V((0, .055 + .025 * op, 0)), hr=P_ + V((0, -.055 - .025 * op, 0))); q = yo("me", k, M); f = dict(FACES["shock"]); e = .0 if i > 14 else .35; f["eL"] = None if i < 13 else (1.16, .30 * (1 - op), 0, -.008, -.032, .022); f["eR"] = None if i < 18 else (1.10, .45 * (1 - op), 0, .008, -.032, .022); f["brow"] = ((-.5, .024), (-.5, .024)); f["mouth"] = "grit" if i < 15 else "wob"; face(q, nm="f", **f); sweat(q, i, 4); out = dict(head=q["head"], hand=P_)
        for j, (x, y, c) in enumerate(((-.55, -.66, MOM), (-.62, .68, CLS[0]), (-1.25, -.05, CLS[2]))): s_ = math.sin(i * 1.9 + j) * .006; m = person(f"fm{j}", pose(head=(-5 + 3 * math.sin(i * .4 + j), 8 * (-1) ** j, 0), hl=(.27, .05, 1.10), hr=(.27, -.05, 1.10), el=(.1, 1, -.6), er=(.1, -1, -.6), gl=(0, -1, .5), gr=(0, 1, .5)), {**YO, **c, "hair": "hair", "face": "none"}, (), T3(x, y + s_, .05 * (j == 2) + .03 * op)); face(m, nm=f"fm{j}", **{**FACES[("sad", "shock", "sad")[j]], "mouth": ("wob", "o", "grit")[j]}, look=((.016, -.016, 0)[j], -.014)); j == 0 and put("bun", m["Mh"] @ SC_(m["U"]))
        return dict(a=out, cam=mixc(CJ_, CJ1_, ss(i, 2, 26)))
    return loop(n, build, CJ_, a=dict(hz=HZ(CJ_)), **STAGE)

# k) 눈앞에서 도는 카드와 나
CK_, CK1_ = ((6.9, .20, 1.10), (.1, .10, 1.36), 62), ((6.2, -.10, 1.25), (.1, .10, 1.36), 62)
def s_k2(n=58):
    hall(); card_kit(); desk(.50, 0, 1.25, .30, DH); jar("jr", T3(JX, JY_, DH), JK); slips(); fix()
    def build(p, i):
        sp = 30 + 8 * math.sin(i * .2); a = 30 * i + 8 * math.sin(i * .5); z = 1.62 + .07 * math.sin(i * .45); C_ = T3(JX, JY_, z - .18) @ E(0, 0, a); put("cdred" if math.cos(R(a)) > 0 else "cdblk", C_ @ SC_(1.85)); w = math.sin(i * .45)
        M = T3(-.02, .20 + .012 * math.sin(i * 2.8), 0) @ E(0, 0, -14); k = pose(head=(0, 5 * w, -14 + 3 * w), chest=(-3, 0, 4), hl=(.30, .30 + .03 * w, 1.20 + .05 * w), hr=(.28, -.34, 1.16 - .05 * w), el=(0, 1, -.4), er=(0, -1, -.4)); q = yo("me", k, M); bl = i % 24 in (11, 12); face(q, nm="f", **(dict(FACES["shock"], eL=None, eR=None, mouth="grit") if bl else {**mixf("shock", "sad", .5 + .5 * math.sin(i * .22)), "mouth": ("O", "wob", "o")[(i // 9) % 3]}), **({} if bl else dict(look=(-.028, .0)))); sweat(q, i, 3); return dict(a=dict(head=q["head"], card=C_.translation), cam=mixc(CK_, CK1_, p))
    return loop(n, build, CK_, a=dict(hz=HZ(CK_)), **STAGE)
SHOTS = {k: (lambda f=f: shot(f)) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i2, j=s_j2, k=s_k2).items()}
if __name__ == "__main__": main(SHOTS)
