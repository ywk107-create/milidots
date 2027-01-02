"""MD169 돼지 전쟁 3D(1859년 산후안 섬, 개략). 국기·휘장·총에 맞는 모습은 만들지 않는다. 앞=+X(카메라 쪽), 화면 오른쪽=+Y.
샷: a 감자 먹는 돼지와 그 뒤의 두 나라 군인·군함 / c 감자밭을 헤집는 돼지와 놀란 밭 주인 / d 소나무 숲에서 날아오르는 새와 굴러온 감자 / e 코앞 말다툼 / f 병사 461명과 군함 5척 / g 모닥불 앞의 두 병사 / i 밭 주인 / k 돼지 주인
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_pigwar.py <샷,…> px3/MD169 [장 번호,…]   ·   지도: … mil/assets_px_pigwar.py map px3/MD169"""
import sys, json, os
import numpy as np
def use_map():
    """공용 지도 코드에 산후안 제도 해안선(Natural Earth 1:10m)과 언덕 개략을 끼운다"""
    import assets_px_map as MP
    MP._P[:] = [np.array(p, float) for p in json.load(open(os.path.join(MP.ROOT, "mil/data/sanjuan_land.json")))["polys"] if len(p) > 2]
    MP.RIDGE = [(.75, .035, [(-123.15, 48.53), (-123.11, 48.57)]), (.95, .05, [(-122.83, 48.67), (-122.84, 48.64)]), (.6, .03, [(-122.95, 48.64), (-122.97, 48.67)]), (.5, .03, [(-122.88, 48.50), (-122.87, 48.45)]), (1.3, .22, [(-124.3, 48.9), (-123.7, 48.6), (-123.6, 48.45)]), (1.2, .2, [(-122.1, 48.9), (-122.1, 48.3)]), (1.3, .2, [(-123.9, 47.8), (-123.1, 47.8)])]
    return MP
if __name__ == "__main__" and sys.argv[1] == "map":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); MP = use_map(); o = os.path.abspath(sys.argv[2])
    MP.render("m0", o, (-123.02, 48.56), .86, 64, 0, 50, .8, 1100); MP.render("m1", o, (-123.14, 48.53), .48, 52, -14, 50, .8, 1100); sys.exit()
from assets_px_birds import *
from assets_px_doll import reach
from assets_px_face import face, FACES
from px_food import FM
import assets_px_land as LD
S.M.update({k: c for k, (c, _) in FM.items()})
ss = lambda x, a, b: ease((x - a) / (b - a)); TAU = 2 * math.pi; SC_ = lambda k: Matrix.Scale(k, 4); A_ = lambda *v: np.array(v, float); mix = lambda a, b, u: tuple(x + (y - x) * u for x, y in zip(a, b))
HZ = lambda cam: (lambda a, b: V((a.x + (b.x - a.x) * 9000, a.y + (b.y - a.y) * 9000, a.z)))(V(cam[0]), V(cam[1]))
def fix():
    for o in list(bpy.data.objects): o["keep_"] = 1
HA = dict(hat="hair", nape=-.10, face="none", cargo=False)

# ---------------- 돼지(길이 약 1.3) ----------------
NK = (.44, 0, .60)
def pig_kit():
    def body():
        nets("pb", lambda p: smin(ell(p, T3(.10, 0, .54), (.48, .32, .30)), ell(p, T3(-.24, 0, .53), (.36, .345, .32)), .10) - .012 * vn(p / A_(.10, .05, .05)), (-.72, -.45, .12), (.68, .45, .95), "pig", .020)
        shag("pbm", [((x, .02 * math.sin(x * 40), .845 - .10 * abs(x) ** 2), (-.2, 0, 1)) for x in np.linspace(-.42, .42, 26)], "pig", .09, .022, 3)
    group("pb", body)
    def leg(): nets("plg", lambda p: cone(p, A_(0, 0, -.02), A_(0, 0, -.30), .115, .070), (-.15, -.15, -.38), (.15, .15, .14), "pig", .016); rod("pls", (0, 0, -.27), (0, 0, -.345), .074, "mayo", .078, 14); rod("plh", (.008, 0, -.34), (.012, 0, -.385), .078, "boot", .082, 14)
    group("pl", leg)
    def head():
        nets("ph", lambda p: smin(ell(p, T3(.14, 0, .06), (.27, .275, .25)), ell(p, T3(.30, 0, -.03), (.19, .17, .15)), .08) - .008 * vn(p / .05), (-.2, -.36, -.28), (.56, .36, .40), "pig", .014)
        nets("phw", lambda p: np.maximum(smin(ell(p, T3(.14, 0, .06), (.275, .28, .255)), ell(p, T3(.30, 0, -.03), (.197, .177, .157)), .08), np.abs(p[..., 1]) - .035 - .10 * np.clip(.05 - p[..., 2], 0, .2)), (.2, -.2, -.20), (.56, .2, .33), "mayo", .010)
        nets("sn", lambda p: np.maximum(ell(p, T3(.50, 0, -.03), (.080, .150, .118)), -ell(p, T3(.585, 0, -.03), (.03, .11, .08))), (.38, -.18, -.18), (.62, .18, .12), "pigs", .010); [nets(f"sh{s}", lambda p, s=s: ell(p, T3(.568, s * .052, -.025), (.020, .022, .038)), (.52, s * .052 - .04, -.09), (.61, s * .052 + .04, .04), "eye", .006) for s in (-1, 1)]
    group("ph", head)
    def ear(): nets("er", lambda p: np.maximum(ell(p, T3(0, 0, .10), (.035, .115, .17)) , -p[..., 2] - .02), (-.06, -.14, -.05), (.06, .14, .30), "pig", .010); nets("eri", lambda p: ell(p, T3(.022, 0, .09), (.022, .075, .12)), (-.03, -.1, -.05), (.06, .1, .24), "pigs", .010)
    group("pe", ear)
    def jaw(): nets("pj", lambda p: np.maximum(ell(p, T3(.19, 0, -.015), (.20, .135, .075)), p[..., 2] - .005), (-.05, -.16, -.12), (.42, .16, .03), "pig", .011); nets("pjt", lambda p: ell(p, T3(.20, 0, .004), (.15, .095, .022)), (0, -.12, -.04), (.38, .12, .05), "red", .008)
    group("pj", jaw)
def pig(M, head=(0, 0, 0), jaw=0, legs=None, look=(0, 0), lid=.0, brow=None, tail=0, nm="p", ears=0):
    """head=(숙임, 기울임, 돌림)도, jaw=입 벌림도, legs=걷기 박자, lid=윗눈꺼풀 0~1"""
    put("pb", M); out = {}
    for k, (x, y) in enumerate(((.27, .17), (.27, -.17), (-.34, .18), (-.34, -.18))): a = 24 * math.sin(TAU * (legs + (.5 if k in (1, 2) else 0))) if legs is not None else 0; put("pl", M @ T3(x, y, .385) @ E(0, a, 0))
    Mh = M @ T3(*NK) @ E(0, 0, head[2]) @ E(0, head[0], 0) @ E(head[1], 0, 0); put("ph", Mh); put("pj", Mh @ T3(.16, 0, -.115) @ E(0, 8 + jaw, 0))
    for s in (-1, 1):
        put("pe", Mh @ T3(.10, s * .175, .235) @ E(-s * 24, 34 + ears * (1 + .2 * s), s * 22))
        def el(n, x, y, z, r, c, top=None): Q_ = Mh @ T3(x, s * y, z); Ki = Mh.to_3x3().col[0].length; nets(f"{nm}{n}{s}", lambda p: np.maximum(ell(p, Q_, r), -9 if top is None else top(loc(p, Mh))) * Ki, Q_.translation - V((.11 * Ki,) * 3), Q_.translation + V((.11 * Ki,) * 3), c, .0075 * Ki)
        el("w", .355, .125, .135, (.046, .070, .078), "white_"); el("q", .385 + .002, .125, .135, (.026, .036, .043), "eye") if False else None
        yy, zz = .125 + s * look[0], .135 + look[1]; el("u", .390, yy, zz, (.018, .034, .042), "eye"); el("g", .403, yy + s * .012, zz + .016, (.010, .011, .013), "mayo")
        if lid > 0: el("l", .357, .125, .137, (.056, .080, .088), "pigs", lambda q: .135 + .088 - 2 * .088 * lid - q[..., 2])
        if brow is not None: tube(f"{nm}b{s}", [Mh @ V((.385, s * .065, .235 - brow * .035)), Mh @ V((.370, s * .185, .235 + brow * .035))], [.016] * 2, "mayo", 7)
    a = [M @ V((-.58 - .05 * u - .03 * math.sin(u * 9), .055 * math.sin(u * 9 + tail), .66 + .15 * u + .045 * math.cos(u * 9))) for u in np.linspace(0, 1, 14)]; tube(nm + "tl", a, [.020 - .009 * k / 13 for k in range(14)], "pig", 7); out.update(head=Mh @ V((.2, 0, .1)), snout=Mh @ V((.58, 0, -.03)), mouth=Mh @ V((.46, 0, -.18)), Mh=Mh); return out

# ---------------- 밭·감자·배·모자 ----------------
def spud_kit():
    for n, cut in (("pt", 0), ("pc", 1)):
        def g(cut=cut):
            f = lambda p: ell(p, I4, (.125, .095, .085)) - .022 * (vn(p / .07 + 3) - .5); b = lambda p: np.max([.055 - np.linalg.norm(p - A_(.115, y, z), axis=-1) for y, z in ((-.05, .03), (.03, .05), (.05, -.03), (-.02, -.04), (0, .01))], axis=0)
            nets("pt", (lambda p: np.maximum(f(p), b(p))) if cut else f, (-.16,) * 3, (.16,) * 3, "pota", .009); cut and nets("ptc", lambda p: np.maximum(f(p) + .010, b(p) - .008), (-.16,) * 3, (.16,) * 3, "crumb", .008)
            for k, (a, e) in enumerate(((.4, .5), (1.9, .3), (3.3, .7), (4.6, .2), (5.5, .6))): d = V((math.cos(a) * math.cos(e) * .118, math.sin(a) * math.cos(e) * .090, math.sin(e) * .080)); (not cut or d.x < .02) and nets(f"pi{k}", lambda p, d=d: np.linalg.norm(p - A_(*d), axis=-1) - .013, d - V((.02,) * 3), d + V((.02,) * 3), "wood", .006)
        group(n, g)
def leaves_(name, P, c, seed):
    """감자 잎: 통통한 잎을 줄기마다"""
    rn = random.Random(seed); vs, fs = [], []
    for x, y, z, k in P:
        for q in range(15):
            a = rn.uniform(0, TAU); el = rn.uniform(.25, 1.35); r = .30 * k * rn.uniform(.5, 1); c0 = V((x + r * math.cos(a) * math.cos(el) * .8, y + r * math.sin(a) * math.cos(el) * .8, z + r * math.sin(el) * 1.05)); d = V((math.cos(a), math.sin(a), rn.uniform(-.35, .25))).normalized(); w = V((-d.y, d.x, rn.uniform(-.3, .3))).normalized(); l, b = .15 * k * rn.uniform(.8, 1.3), .052 * k; i = len(vs); n = V((0, 0, .02))
            vs += [c0, c0 + d * l * .45 + w * b - n, c0 + d * l - n * 1.5, c0 + d * l * .45 - w * b - n, c0 + d * l * .45 + n]; fs += [(i, i + 1, i + 4), (i + 1, i + 2, i + 4), (i + 2, i + 3, i + 4), (i + 3, i, i + 4)]
    return mesh(name, vs, fs, c) if vs else None
furr = lambda X, Y: .055 * np.sin(Y * TAU / .80) + .035 * (LD.fb(X * 2.2, Y * 2.2, 5) - .5) * 2
def field(x=(-7, 6), y=(-6, 6), skip=None, seed=3, edge=None, cam=2.0):
    """고랑 진 감자밭. edge=이 x보다 멀면 바다 쪽으로 꺼진다"""
    h = lambda X, Y: furr(X, Y) - (0 if edge is None else 3.5 * np.clip((edge - X) / 3, 0, 1) ** 1.5) - (.10 * (LD.fb(X * 4, Y * 4, 9) > .5) * 0); LD.ground(h, x, y, "soil", 320, 300, cx=cam, cy=0); rn = random.Random(seed); P = [[], []]
    for r in range(int(y[0] / .8) - 1, int(y[1] / .8) + 2):
        for xx in np.arange(x[0] + .5, x[1], .62):
            X, Y = xx + rn.uniform(-.12, .12), r * .8 + .2 + rn.uniform(-.06, .06)
            if (skip and skip(X, Y)) or (edge is not None and X < edge + .4): continue
            P[rn.random() < .35].append((X, Y, float(h(np.array(X), np.array(Y))) - .01, rn.uniform(.8, 1.25)))
    [leaves_(f"lf{k}", p, ("leaf", "leaf2")[k], seed + k) for k, p in enumerate(P)]; LD.tufts("gr", [(rn.uniform(*x), rn.uniform(*y), 0) for _ in range(140) if 1], .10, "grass", 6, seed + 5) if edge is None else None; return h
def fence(x, ys, gap=(), h=.95, seed=2):
    """허술한 통나무 울타리: gap 칸은 비거나 떨어져 있다"""
    rn = random.Random(seed)
    for k, (a, b) in enumerate(zip(ys, ys[1:] + [None])):
        rod(f"fp{x}{k}", (x, a, -.2), (x + rn.uniform(-.08, .08), a + rn.uniform(-.06, .06), h), .060, "wood", .048, 9)
        if b is None: break
        for z in (.38, .74):
            if k in gap:
                if z > .5: rod(f"fq{x}{k}", (x + .1, a + .05, .74), (x + .32, b - .35, .03), .038, "wood", .034, 8)
            else: rod(f"fr{x}{k}{z}", (x + .03, a - .12, z + rn.uniform(-.03, .03)), (x + .03, b + .12, z + rn.uniform(-.04, .04)), .040, "wood", .034, 8)
def ship_kit():
    """1850년대 돛 달린 군함(개략): 길이 10, 물에 잠기는 줄 z=0, 앞=+X"""
    def g():
        xs = np.linspace(-5, 5, 27); wd = lambda x: 1.12 * max(.03, 1 - abs(x / 5.05) ** (2.6 if x > 0 else 4)) ** .8; sh = lambda x: 1.28 + .022 * x * x
        def band(nm, z0, z1, c, g_=0):
            vs, fs = [], []
            for x in xs:
                H_ = sh(x)
                for s in (-1, 1):
                    for q in (z0, z1): zz = H_ * q; vs.append((x + (.25 * q if x > 4 else 0), s * (wd(x) * (.80 + .24 * math.sin(min(1, q + .15) * 1.9)) + g_), zz))
            n = len(xs)
            for i in range(n - 1): a = i * 4; b = a + 4; fs += [(a, b, b + 1, a + 1), (a + 2, a + 3, b + 3, b + 2)]
            return mesh(nm, vs, fs, c, True)
        band("hu", -.08, 1.0, "asph"); band("hb", .50, .76, "mayo", .014); band("hc", .0, .10, "brickw", .012); vs = []; [vs.extend([(x, -wd(x) * 1.03, sh(x) * .97), (x, wd(x) * 1.03, sh(x) * .97)]) for x in xs]; mesh("dk", vs, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(len(xs) - 1)], "wood")
        for x in np.arange(-3.9, 3.8, .78):
            for s in (-1, 1): bx(f"gp{x}{s}", T3(x, s * (wd(x) * 1.035 + .01), sh(x) * .63), (.12, .03, .10), "eye", 0)
        rod("bs", (4.8, 0, 1.6), (7.0, 0, 2.5), .07, "wood", .03)
        for k, (x, h) in enumerate(((3.0, 6.4), (.1, 7.3), (-3.0, 5.7))):
            rod(f"ms{k}", (x, 0, 1.2), (x - .1, 0, h + 1), .095, "wood", .04, 9)
            for j, (z0, z1, w) in enumerate(((2.2, 3.9, 1.95), (4.1, 5.5, 1.55), (5.65, 6.6, 1.1))):
                f = h / 7.3; z0, z1, w = z0 * f, z1 * f, w * f; rod(f"yd{k}{j}", (x + .1, -w, z1), (x + .1, w, z1), .045, "wood", None, 7); m = 7; vs = [(x + .12 + .42 * math.sin(math.pi * v / 4 * .92) * (1 - .25 * abs(2 * u / m - 1)), (w * (1 - .0 * v) * (2 * u / m - 1)) * (1 + .05 * v / 4), z1 + (z0 - z1) * v / 4) for v in range(5) for u in range(m + 1)]; mesh(f"sl{k}{j}", vs, [(v * (m + 1) + u, v * (m + 1) + u + 1, (v + 1) * (m + 1) + u + 1, (v + 1) * (m + 1) + u) for v in range(4) for u in range(m)], "mayo", True)
            [rod(f"rg{k}{s}{d}", (x + d, s * wd(x + d) * 1.0, 1.35), (x - .05, 0, h * .80), .018, "eye", None, 5) for s in (-1, 1) for d in (-.5, .1)]
        for a, b in (((6.9, 0, 2.45), (2.95, 0, 6.3)), ((2.95, 0, 7.0), (.05, 0, 5.2)), ((.05, 0, 8.0), (-3.05, 0, 4.6))): rod(f"st{a[0]}", a, b, .018, "eye", None, 5)
        rod("fn", (1.5, 0, 1.2), (1.5, 0, 3.0), .24, "asph", .22, 14)
    group("ship", g)
def waterline(M, n=7): return [M @ V((5.1 * math.cos(a), 1.15 * math.sin(a), .02)) for a in (TAU * k / (2 * n) for k in range(2 * n + 1))]
def hats():
    def st(): nets("ht", lambda p: np.minimum(np.maximum(ell(p, T3(-.01, 0, .10), (.215, .215, .215)), .085 - p[..., 2]), np.maximum(np.abs(np.hypot(p[..., 0], p[..., 1]) - .26) - .09, np.abs(p[..., 2] - .105 + .10 * np.hypot(p[..., 0], p[..., 1]) ** 2) - .014)), (-.44, -.44, -.02), (.44, .44, .34), "mustard", .011); nets("hr", lambda p: np.maximum(ell(p, T3(-.01, 0, .10), (.224, .224, .224)), np.abs(p[..., 2] - .125) - .026), (-.25, -.25, .06), (.25, .25, .18), "brickw", .010)
    group("straw", st)
    def tp(): rod("tb", (-.01, 0, .085), (-.01, 0, .105), .345, "boot", .345, 40); rod("tc", (-.01, 0, .10), (-.02, 0, .44), .215, "boot", .235, 36); rod("tr", (-.01, 0, .105), (-.012, 0, .165), .222, "plum", .224, 36)
    group("top", tp)
    def cp(): nets("kp", lambda p: np.maximum(ell(p, T3(-.005, 0, .05), (.250, .252, .235)), .07 - p[..., 2]), (-.28, -.28, .04), (.28, .28, .31), "denim", .011); nets("kv", lambda p: np.maximum(np.abs(p[..., 2] - .085 + .9 * np.clip(p[..., 0] - .18, 0, 1)) - .012, ell(p, T3(.14, 0, .08), (.22, .19, .2))), (.0, -.22, -.1), (.40, .22, .14), "boot", .009)
    group("cap", cp)
    def sk(): nets("sk", lambda p: np.maximum(ell(p, T3(-.005, 0, .04), (.250, .252, .28)), .07 - p[..., 2]), (-.28, -.28, .04), (.28, .28, .36), "brickw", .011); rod("sb", (-.005, 0, .072), (-.005, 0, .112), .250, "mayo", .246, 36)
    group("cap2", sk)
def man(nm, k, M, hat, top, **w): q = person(nm, k, {**HA, "top": top, **w}, (), M); put(hat, q["Mh"] @ SC_(q["U"])); return q
FM_ = lambda **k: k

# a) 감자를 우적우적. 뒤에서는 두 나라가 으르렁
CA = ((5.3, .10, 1.02), (1.6, 0, .74), 62)
def s_a(n=42):
    field((-5.5, 5), (-5, 5), lambda x, y: abs(y) < 1.15 and x > .2 or x > 3.1, edge=-3.5); pig_kit(); spud_kit(); ship_kit(); hats(); nets("hp", lambda p: ell(p, T3(1.5, 0, -.10), (1.0, .85, .34)) - .07 * (vn(p / .10) - .5) - .03 * vn(p / .035), (.3, -1.1, -.1), (2.7, 1.1, .36), "soil", .022); [put("pt", T3(x, y, z) @ E(20 * k, 0, 70 * k) @ SC_(s)) for k, (x, y, z, s) in enumerate(((2.55, -.42, .09, 1.15), (2.75, .46, .09, 1.1), (2.3, .62, .08, 1.0), (2.9, -.12, .07, .9), (2.2, -.70, .08, 1.0)))]
    SH = [T3(-95, 2, 0) @ E(0, 0, 78) @ SC_(1.25), T3(-120, -24, 0) @ E(0, 0, 100) @ SC_(1.3), T3(-130, 27, 0) @ E(0, 0, 80) @ SC_(1.3)]; fix()
    def build(p, i):
        w, w2 = math.sin(TAU * p), math.sin(TAU * p * 2); ch = max(0, math.sin(TAU * p * 5)); out = {}; [put("ship", M @ T3(0, 0, .08 * math.sin(TAU * p + k)) @ E(1.5 * math.sin(TAU * p + k), 0, 0)) for k, M in enumerate(SH)]
        for k, M in enumerate(SH): out.update({f"w{k}{j}": v for j, v in enumerate(waterline(M))})
        q = pig(T3(1.45, .0, .20 + .010 * ch) @ E(0, 0, 4 * w) @ SC_(.84), head=(6 + 3 * ch, 7 * w, -3 * w), jaw=17 * ch, look=(.018 * math.sin(TAU * p + .6), .004), lid=.30 + .10 * w2, tail=TAU * p * 3, ears=7 * ch); Mh = q["Mh"]; put("pc", Mh @ T3(.56, .10 * 0, -.165) @ E(0, 0, 200) @ SC_(1.0))
        for k in range(5): a = (i * .9 + k * 1.7) % 6 / 6; g_ = Mh @ V((.50, (k - 2) * .07, -.20)); put("pt", Matrix.Translation(g_ + V((.10 * a, (k - 2) * .10 * a, .16 * a - .75 * a * a))) @ SC_(.16))
        for s, top, hat in ((-1, "denim", "cap"), (1, "red", "cap2")):
            M = T3(-.9, s * .82, .0) @ E(0, 0, -s * 38); hp = {("hr" if s > 0 else "hl"): (.46, -s * .06, 1.16 + .03 * w2), ("hl" if s > 0 else "hr"): (.05, s * .34, 1.02)}; r = man(f"m{s}", pose(head=(4 + 3 * w2 * s, 0, 4 * w * s), hip=(7 + 2 * w2, 0, 0), **hp), M, hat, top)
            face(r, "glare" if s < 0 else "shock", nm=f"f{s}", look=(-s * .024 - .004 * w, -.020)); out[f"m{s > 0:d}"] = r["head"]
        out["pig"] = q["head"]; return dict(a=out)
    return loop(n, build, CA, a=dict(hz=HZ(CA)), sun=(.65, .95, .70), amb=.22, pow=3.2)

# c) 밭을 헤집는 돼지(뒤에서)와 얼어붙은 밭 주인
CC = ((4.9, .55, 1.80), (.0, .05, .86), 62)
def s_c(n=42):
    field((-9, 5), (-7, 7), lambda x, y: (x + .2) ** 2 + (y + .1) ** 2 < 1.7 or x > 2.6 or x < -2.0); pig_kit(); spud_kit(); hats(); fence(-1.95, [-6, -4.6, -3.2, -1.8, -.55, .9, 2.3, 3.7, 5.1], (3, 4))
    H_ = -6.6                                                                                             # 통나무집
    for k in range(9): rod(f"hl{k}", (H_, -3.4, .16 + .30 * k), (H_, .3, .16 + .30 * k), .165, "wood", None, 10)
    vs = [(H_ + .5, -3.9, 2.6), (H_ + .5, .8, 2.6), (H_ - 1.6, .8, 4.2), (H_ - 1.6, -3.9, 4.2)]; mesh("rf", vs, [(0, 1, 2, 3)], "brickw"); bx("wn", T3(H_ + .17, -.9, 1.5), (.03, .42, .42), "winl", 0); [bx(f"wf{k}", T3(H_ + .20, -.9 + y, 1.5 + z), (.03, a, b), "cream", 0) for k, (y, z, a, b) in enumerate(((0, .44, .48, .05), (0, -.44, .48, .05), (.44, 0, .05, .48), (-.44, 0, .05, .48), (0, 0, .03, .42), (0, 0, .42, .03)))]
    [LD.pine(-13 - k % 3, -7 + 2.0 * k, 0, 6.5 + k % 2, 40 + k, "leaf") for k in range(8)]; [put("pt", T3(x, y, .07) @ E(30 * k, 0, 50 * k)) for k, (x, y) in enumerate(((1.6, .55), (1.3, -.9), (1.9, -.25), (.5, .95), (2.1, .9), (.9, 1.2)))]; fix(); rn = random.Random(8); DR = [(rn.uniform(0, 1), rn.uniform(-.8, .8), rn.uniform(1.0, 2.0), rn.uniform(1.4, 2.6), rn.uniform(.025, .07)) for _ in range(34)]
    def build(p, i):
        w = math.sin(i * .9); dg = math.sin(i * 1.15); Mp = T3(.02, -.42, .04) @ E(0, 0, 128 + 3 * w) @ E(2 * w, 6, 0); q = pig(Mp, head=(34 + 12 * dg, 5 * w, 8 * w), jaw=12 * max(0, -dg), tail=i * .9, ears=8 * dg, legs=.02 * w); g_ = Mp @ V((1.02, 0, .0)); g_.z = .05
        for k, (ph, sd, vx, up, r) in enumerate(DR):
            u = (i / 14 + ph) % 1 * .95; x = g_.x + vx * u * .9; y = g_.y + sd * 1.3 * u; z = .05 + up * u - 3.0 * u * u
            if z > 0: put("pt", T3(x, y, z) @ E(300 * u, 200 * u, 0) @ SC_(1.1 if k % 7 == 0 else 0.001)) if k % 7 == 0 else nets(f"dt{k}", lambda p_, c=A_(x, y, z), r=r: np.linalg.norm(p_ - c, axis=-1) - r * (.7 + .6 * vn(p_ / r)), (x - r * 1.5, y - r * 1.5, z - r * 1.5), (x + r * 1.5, y + r * 1.5, z + r * 1.5), "soil", r / 2.5)
        v = ss(i, 8, 13); hop = .10 * math.sin(math.pi * max(0, min(1, (i - 9) / 5))); M = T3(-1.35, -.55, hop - .10) @ E(0, 0, 8)
        r = man("o", pose(head=(-5 * v + 2 * w, 5 * v * w, -4), hip=(-4 * v, 0, 0), hl=mix((.16, .34, .98), (.10, .36, 1.78 + .02 * w), v), hr=mix((.16, -.34, .98), (.10, -.36, 1.78 - .02 * w), v), el=(0, 1, -.3), er=(0, -1, -.3)), M, "straw", "check" if "check" in S.M else "khaki"); face(r, **({"name": "sleepy"} if i < 9 else {"name": "shock", "look": (.010, -.030)})); return dict(a=dict(o=r["head"], pig=q["head"], dirt=g_), cam=(mix(CC[0], (4.5, .35, 1.62), ss(i, 0, 41)), CC[1], 62))
    return loop(n, build, CC, sun=(.15, 1.0, .42), amb=.20, pow=3.3)

# d) 화면 밖에서 무슨 일이: 숲에서 새가 날고 먹다 만 감자가 굴러온다
CD = ((3.3, .0, .42), (-5, .0, .86), 58)
def s_d(n=32):
    field((-9, 3.2), (-7, 7), lambda x, y: abs(y + .1 * x) < .75 or x > 2.3, cam=2.4); spud_kit(); fence(-4.6, [-5.6, -4.2, -2.8, -1.4, .1, 1.5, 2.9, 4.3, 5.7], (3,)); [LD.pine(-12 - 1.4 * (k % 3), -7.5 + 1.25 * k, -.2, 2.3 + 1.5 * ((k * 7) % 4) / 3, 50 + k, "leaf") for k in range(13)]; fix(); rn = random.Random(4); BD = [(rn.uniform(-3, 3), rn.uniform(1.2, 2.4), rn.uniform(-1.9, 1.9), rn.uniform(.5, 1.7), rn.uniform(0, 6), rn.randint(2, 7)) for _ in range(26)]
    def build(p, i):
        for k, (y, z, vy, vz, ph, t0) in enumerate(BD):
            u = (i - t0) / 12
            if u < 0: continue
            c = V((-10.4 + 2.2 * u, y + vy * u, z + vz * u)); f = math.sin(i * 1.9 + ph); s = .42; d = V((.3, .4 * (1 if vy > 0 else -1), 0)); [mesh(f"bd{k}{q}", [c + d * .5 * s, c - d * .6 * s, c + V((-.1 * s, q * s * 1.25, s * (.15 + .75 * f))), ], [(0, 1, 2)], "eye") for q in (-1, 1)]; mesh(f"bb{k}", [c + d * .9 * s, c - d * .9 * s + V((0, 0, .05)), c + V((0, 0, -.14 * s)), c + V((0, 0, .12 * s))], [(0, 2, 1), (0, 1, 3)], "eye")
        v = 1 - (1 - min(1, i / 24)) ** 2; x, y = -3.2 + 2.3 * v, -.55 + .50 * v; b = .22 * abs(math.sin(v * 9)) * (1 - v); r = -35 + 360 * 3 * (v - 1); put("pc", T3(x, y, .13 + b + float(furr(np.array(x), np.array(y)))) @ E(0, 0, -7) @ E(0, r, 0) @ E(0, 0, 20) @ SC_(1.45)); return dict(a=dict(spud=V((x, y, .2)), wood=V((-9, 0, 3.5))), cam=(mix(CD[0], (3.0, .0, .46), ss(i, 0, 31)), CD[1], 58))
    return loop(n, build, CD, a=dict(hz=HZ(CD)), sun=(.25, 1.0, .55), amb=.27, pow=3.2)

# e) 코앞 말다툼(아래에서 올려다봄)
CE = ((4.15, .0, .72), (.0, .0, 1.19), 62)
def s_e(n=46):
    pig_kit(); spud_kit(); hats(); LD.ground(lambda X, Y: .05 * (LD.fb(X * 2, Y * 2, 5) - .5), (-8, 4), (-6, 6), "soil", 200, 200); fence(-1.6, [-5, -3.6, -2.2, -.8, .6, 2.0, 3.4, 4.8], (3,)); [LD.pine(-8 - k % 2, -6 + 1.9 * k, 0, 4.6 + (k * 3) % 4 * .6, 60 + k, "leaf") for k in range(7)]; fix()
    def build(p, i):
        out = {}; b = i % 23
        for s, hat, top in ((-1, "straw", "khaki"), (1, "top", "denim")):
            on = (i < 23) == (s < 0); tk = (.5 + .5 * math.sin(i * 1.3)) * on; M = T3(.0, s * (.46 - .025 * tk), 0) @ E(0, 0, -s * 50)
            hp = dict(hr=(.46, .02, 1.02 + .08 * tk), hl=(.10, .36, .98)) if s < 0 else dict(hr=(.44, -.12, 1.02 + .10 * tk), hl=(.10, .34, 1.0)); q = man(f"m{s}", pose(head=(-6 + 9 * tk, 4 * tk * s, 5 * math.sin(i * .4) * on), hip=(5 + 6 * tk, 0, 0), **hp), M, hat, top)
            face(q, "glare", nm=f"f{s}", eL=(1.15, .12 * (not on), .10, s * -.014, .002, .024), eR=(1.15, .12 * (not on), .10, s * -.014, .002, .024), brow=((.42, .010), (.42, .010)), mouth=("O" if tk > .45 else "grit") if on else "frown"); out[f"h{s > 0:d}"] = q["head"]
            if s < 0: put("pc", Matrix.Translation(q["hr"] + V((.04, .05, .13))) @ E(0, 0, 30 * tk) @ SC_(1.05)); out["spud"] = q["hr"]
            else: out["palm"] = q["hr"]
        return dict(a=out, cam=(mix(CE[0], (3.75, .0, .70), ss(i, 0, 45)), CE[1], 62))
    return loop(n, build, CE, a=dict(hz=HZ(CE)), sun=(.60, .9, .55), amb=.22, pow=3.2)

# f) 병사 461명과 군함 5척(위에서 비스듬히)
CF = ((17.5, .0, 9.6), (.9, .0, .3), 62)
def s_f(n=58):
    hats(); ship_kit(); shore = lambda Y: 1.9 + .5 * np.sin(Y * .8 + 1) + .3 * np.sin(Y * 2.1); LD.ground(lambda X, Y: .05 * (LD.fb(X * 1.5, Y * 1.5, 5) - .5) - .5 * np.clip((shore(Y) - X) / .8, 0, 1) ** 1.2, (.6, 15), (-9, 9), (lambda X, Y: np.where(X < shore(Y) + .35, 1, 0) + 2 * (LD.fb(X * 1.2, Y * 1.2, 8) > .60) * (X > shore(Y) + .6), ["grass", "bag", "soil"]), 300, 260, cx=6)
    def mini():
        o0 = set(bpy.data.objects); q = man("mn", pose(hl=(.12, .24, .92), hr=(.12, -.24, .92)), I4.copy(), "cap", "denim"); bpy.context.view_layer.update(); ob = [o for o in bpy.data.objects if o not in o0]; vs, fs, mi, ms = [], [], [], []
        for o in ob:
            me = o.data; b = len(vs); vs += [tuple(o.matrix_world @ v.co) for v in me.vertices]; sl = [s.material for s in o.material_slots] or [None]
            for s_ in sl: s_ not in ms and ms.append(s_)
            for pl in me.polygons: fs.append([b + v for v in pl.vertices]); mi.append(ms.index(sl[min(pl.material_index, len(sl) - 1)]))
        me = bpy.data.meshes.new("mini"); me.from_pydata(vs, [], fs); [me.materials.append(m_) for m_ in ms]; me.polygons.foreach_set("material_index", mi); me.polygons.foreach_set("use_smooth", [True] * len(mi)); me.update(); clear(ob); o = bpy.data.objects.new("mini", me); bpy.context.collection.objects.link(o)
    group("mini", mini); rn = random.Random(3); MN = [(k // 23, 3.5 + .40 * (k // 23), -3.52 + .32 * (k % 23)) for k in range(460)] + [(0, 2.75, 0)]; me = KIT["mini"][0][0]; OB = []
    for k, (r, x, y) in enumerate(MN): o = bpy.data.objects.new(f"mi{k:03d}", me); bpy.context.collection.objects.link(o); OB.append((o, r, x + rn.uniform(-.03, .03), y + rn.uniform(-.03, .03), rn.uniform(0, 6)))
    fix(); SH = [((-.9, -1.9), 66, .28), ((-1.5, 1.75), 108, .28), ((-3.6, -.35), 80, .29), ((-5.0, -2.9), 72, .30), ((-5.4, 2.5), 104, .30)]
    def build(p, i):
        out = {}; N_ = 0
        for o, r, x, y, ph in OB: t0 = 1 + 1.15 * r; u = ss(i, t0, t0 + 3); N_ += u > .3; o.matrix_world = T3(x, y, -.9 * (1 - u) + .05 * abs(math.sin(i * .5 + ph)) * (i > 26) * (.5 + .5 * math.sin(ph * 3))) @ E(0, 0, 180 + 14 * math.sin(ph)) @ SC_(.29 * (.2 + .8 * u))
        for k, ((x, y), rz, sc) in enumerate(SH): u = ss(i, 25 + 3.5 * k, 37 + 3.5 * k); sd = 1 if y > 0 else -1; M = T3(x, y + sd * 11 * (1 - u), .03 * math.sin(i * .3 + k)) @ E(2 * math.sin(i * .25 + k), 0, rz) @ SC_(sc); u > 0 and put("ship", M); u > 0 and out.update({f"w{k}{j}": v for j, v in enumerate(waterline(M))}); out[f"s{k}"] = M @ V((0, 0, 5))
        return dict(a=out, cam=(mix(CF[0], (16.3, .0, 8.9), ss(i, 0, 57)), CF[1], 62))
    return loop(n, build, CF, a=dict(hz=HZ(CF)), sun=(.35, .95, .62), amb=.22, pow=3.2)

# g) 저녁 모닥불: 같은 섬에서 지낸 두 나라 병사
CG = ((5.6, .0, 1.55), (.0, .0, .74), 62)
def s_g(n=42):
    hats(); spud_kit(); h = lambda X, Y: .05 * (LD.fb(X * 2, Y * 2, 5) - .5); LD.ground(h, (-7, 3.5), (-6, 6), "soil", 200, 200); rn = random.Random(2); LD.tufts("gr", [(rn.uniform(-6, 3), rn.uniform(-4, 4), 0) for _ in range(260)], .14, "grass", 7, 4); [LD.pine(-8 - k % 2, -6 + 1.9 * k, 0, 4.2 + (k * 3) % 4 * .5, 70 + k, "leaf") for k in range(7)]
    for s in (-1, 1): y = s * 1.9; mesh(f"tn{s}", [(-2.2, y - .95, 0), (-2.2, y + .95, 0), (-2.2, y, 1.75), (-4.2, y - .95, 0), (-4.2, y + .95, 0), (-4.2, y, 1.75)], [(0, 3, 5, 2), (1, 2, 5, 4), (3, 4, 5)], "cream"); mesh(f"td{s}", [(-2.3, y - .8, 0), (-2.3, y + .8, 0), (-2.3, y, 1.5)], [(0, 1, 2)], "plum"); rod(f"tp{s}", (-2.18, y, 0), (-2.18, y, 1.95), .03, "wood"); LD.log((-.15, s * .25, .15), (-.15, s * 1.05, .15), .15, 5 + s)
    for k in range(6): a = TAU * k / 6; rod(f"fw{k}", (.42 + .24 * math.cos(a), .24 * math.sin(a), .03), (.42 - .05 * math.cos(a), -.05 * math.sin(a), .24), .038, "wood", .030, 8)
    [LD.stone(.42 + .34 * math.cos(TAU * k / 9), .34 * math.sin(TAU * k / 9), .03, .075, 20 + k) for k in range(9)]; fix()
    def build(p, i):
        out = dict(fire=V((.42, 0, .18))); w = math.sin(TAU * p)
        for s, top, hat in ((-1, "denim", "cap"), (1, "red", "cap2")):
            M = T3(-.12, s * .56, .0) @ E(0, 0, -s * 34); nod = max(0, math.sin(TAU * p * 2 + (s > 0) * 2)); hp = V((.40, -s * .10, .72 + .02 * w)); q = man(f"m{s}", pose(pel=(0, 0, .46), fl=(.46, .16, .09), fr=(.46, -.16, .09), head=(-7 + (9 * nod if s < 0 else 2 * w), 4 * w * s, 0), hip=(6, 0, 0), hl=(.36, .10, .86), hr=(.36, -.10, .86)), M, hat, top, anchor="pel")
            face(q, nm=f"f{s}", name="sleepy" if s < 0 else "smug"); a = (q["hl"] + q["hr"]) / 2; b = V((.42, s * .07, .66 + .02 * w * s)); rod(f"sk{s}", a + (a - b) * .25, b, .014, "wood", .010, 7); put("pt", Matrix.Translation(b) @ E(i * 360 / 42 * s, 0, 0) @ SC_(.95)); out[f"h{s > 0:d}"] = q["head"]
        return dict(a=out, cam=(mix(CG[0], (5.35, .0, 1.50), .5 - .5 * math.cos(TAU * p)), CG[1], 62))
    return loop(n, build, CG, a=dict(hz=HZ(CG)), sun=(.55, .25, .30), amb=.15, pow=3.0)

# i) 밭 주인: 뿌리째 뽑힌 감자를 들고(위에서)
CI = ((3.35, -1.0, 3.05), (.05, .0, .94), 62)
def s_i(n=32):
    hats(); spud_kit(); field((-7, 3), (-6, 6), lambda x, y: x > -.9 and abs(y) < 1.6); [put("pc" if k % 2 else "pt", T3(x, y, .08) @ E(0, 0, 80 * k)) for k, (x, y) in enumerate(((-.6, -.9), (-.8, .7), (.3, .9), (-1.1, -.2), (.2, -1.0)))]; fence(-4.3, [-5, -3.6, -2.2, -.8, .6, 2.0, 3.4, 4.8], (2, 3)); group("sprig", lambda: (leaves_("sg", [(0, 0, 0, .62)], "leaf", 9), [rod(f"rt{k}", (0, 0, .02), (.07 * math.cos(k * 1.6), .07 * math.sin(k * 1.6), -.15), .008, "crumb", .004, 5) for k in range(4)])); fix()
    def build(p, i):
        w = math.sin(i * .6); sh = math.sin(i * 1.7) * (i > 14); M = T3(0, .02, 0) @ E(0, 0, -10); c = V((.50, -.02, .98 + .02 * sh)); r = man("o", reach(pose(head=(-30 + 2 * w, 5 * sh, 4 * w), hip=(0, 0, 0), el=(-.1, 1, -.6), er=(-.1, -1, -.6)), M, hl=c + V((-.02, .15, 0)), hr=c + V((-.02, -.15, 0))), M, "straw", "khaki")
        face(r, "sad" if i < 14 else "glare", **({"look": (.004, .012)} if i < 14 else {"look": (.0, .004), "mouth": "O" if sh > .2 else "grit"})); put("sprig", Matrix.Translation(c + V((0, 0, .02))) @ E(8 * w, 0, 30)); put("pc", Matrix.Translation(c + V((.05, .07, -.13))) @ E(0, 20, 40) @ SC_(.9)); put("pc", Matrix.Translation(c + V((.04, -.09, -.16))) @ E(0, 0, -50) @ SC_(.8)); return dict(a=dict(h=r["head"]), cam=(mix(CI[0], (3.05, -.65, 2.9), ss(i, 0, 31)), CI[1], 62))
    return loop(n, build, CI, sun=(.35, -1.0, .75), amb=.22, pow=3.2)

# k) 돼지 주인: 빈 목줄을 쥐고
CK = ((3.3, 1.0, .80), (.0, -.05, 1.13), 62)
def s_k(n=32):
    hats(); LD.ground(lambda X, Y: .05 * (LD.fb(X * 2, Y * 2, 5) - .5), (-8, 3), (-6, 6), "soil", 200, 200); WXb = -2.6
    for k in range(18): bx(f"bw{k}", T3(WXb, -4 + .46 * k, 1.5), (.05, .215, 1.5), ("wood", "brickw")[k % 5 == 2], .01)
    bx("bd", T3(WXb + .07, -.9, 1.0), (.03, .62, 1.0), "boot", 0); [bx(f"be{k}", T3(WXb + .11, -.9 + y, 1.0 + z), (.03, a, b), "cream", 0) for k, (y, z, a, b) in enumerate(((.62, 0, .05, 1.0), (-.62, 0, .05, 1.0), (0, 1.0, .67, .05)))]; fence(-1.5, [-4.4, -3.0, -1.6, -.2, 1.2, 2.6, 4.0], (2,)); LD.tufts("gr", [(random.Random(k).uniform(-2.4, 1), random.Random(k + 99).uniform(-4, 4), 0) for k in range(160)], .16, "grass", 7, 4); fix()
    def build(p, i):
        w = math.sin(i * .5); tk = (.5 + .5 * math.sin(i * 1.3)) * (i > 13); M = T3(0, 0, 0) @ E(0, 0, 14); c = V((.46, -.25, 1.02 + .05 * tk)); r = man("g", reach(pose(head=(-9 + 6 * tk + 2 * w, -6 * (i < 14), 5 * w), hip=(4, 0, 0), el=(-.1, 1, -.6), er=(-.1, -1, -.6)), M, hl=c + V((0, .13, 0)), hr=c + V((0, -.13, 0))), M, "top", "denim")
        face(r, "sad", **({} if i < 14 else {"brow": ((.40, .010), (.40, .010)), "mouth": "O" if tk > .5 else "grit", "eL": (1.18, .0, .10, .0, -.004, .024), "eR": (1.18, .0, .10, .0, -.004, .024)})); rg = [c + V((.07 + .02 * math.sin(a), .155 * math.cos(a), -.17 + .13 * math.sin(a))) for a in (TAU * k / 24 for k in range(25))]; tube("cl", rg, [.022] * 25, "brickw", 8); tube("rp", [c + V((.03, .13 + .03 * u, .0 - .55 * u + .03 * math.sin(u * 7 + i * .4))) for u in np.linspace(0, 1, 12)], [.016] * 12, "cream", 7); nets("bl", lambda p_: np.linalg.norm(p_ - A_(c.x + .10, c.y, c.z - .335), axis=-1) - .038, (c.x + .05, c.y - .05, c.z - .39), (c.x + .15, c.y + .05, c.z - .28), "mustard", .008); return dict(a=dict(h=r["head"]), cam=(mix(CK[0], (3.0, .75, .82), ss(i, 0, 31)), CK[1], 62))
    return loop(n, build, CK, sun=(.5, .95, .42), amb=.20, pow=3.3)
def s_z(): k = s_a(); c = k["cam"]; k["cam"] = (c[0], (c[1][0], c[1][1], c[1][2] + .20), c[2]); k["a"] = dict(hz=HZ(k["cam"])); return k      # 표지 전용: 명판 아래로 얼굴이 보이게 내린 첫 장면
def shot(f): KIT.clear(); return f()
SHOTS = {k: (lambda f=f: shot(f)) for k, f in dict(a=s_a, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, i=s_i, k=s_k, z=s_z).items()}
if __name__ == "__main__": main(SHOTS)
