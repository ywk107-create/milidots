"""MD162 에뮤 전쟁 3D(1932년 호주 밀밭, 개략): 에뮤 떼·캐릭터형 군인·루이스 기관총·옛 트럭·농부. 맞거나 쓰러진 새는 만들지 않는다.
샷: a 떼가 군인 옆을 쏟아져 지나감 / b 밀밭에서 머리가 쑥쑥 / c 세 사람과 기관총 두 정 / d 1,000마리 앞 고장 / e 트럭 추격 / f 철수 / g 탄피 더미 / h 편지를 낚아채는 에뮤 / i 눈싸움
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_emu.py <샷,…> px3/MD162 [장 번호,…]"""
from assets_px_birds import *
import assets_px_land as LD, assets_px_doll as DL
HZ = lambda cam: (lambda a, b: V((a.x + (b.x - a.x) * 9000, a.y + (b.y - a.y) * 9000, a.z)))(V(cam[0]), V(cam[1]))
AU = dict(top="uni", bot="uni", boot="boot", hat="bucket", hatc="khaki", nape=-.17)
ss = lambda x, a, b: ease((x - a) / (b - a)); TAU = 2 * math.pi

def group_obj(key, fn): group(key, fn)
def lewis_kit():
    """루이스 경기관총(개략): 굵은 냉각통 + 위에 얹은 둥근 탄창. +X=총구, 원점=받침 고리"""
    def g():
        rod("l0", (-.02, 0, 0), (.62, 0, 0), .058, "gun", None, 16); rod("l1", (.60, 0, 0), (.70, 0, 0), .044, "steel", .050, 14); [rod(f"l2{i}", (.04 + i * .09, 0, 0), (.06 + i * .09, 0, 0), .064, "steel", None, 16) for i in range(6)]
        bx("l3", T3(-.17, 0, -.01), (.16, .034, .050), "gun", .008); rod("l4", (-.13, 0, .052), (-.13, 0, .100), .125, "gun", .118, 24); rod("l5", (-.13, 0, .100), (-.13, 0, .112), .050, "steel", None, 14)
        for i in range(12): a = i * TAU / 12; bx(f"l6{i}", T3(-.13 + .088 * math.cos(a), .088 * math.sin(a), .100) @ E(0, 0, math.degrees(a)), (.026, .005, .006), "steel", 0)
        bx("l7", T3(-.43, 0, -.035) @ E(0, 6), (.120, .026, .042), "wood", .012); bx("l8", T3(-.24, 0, -.095) @ E(0, 16), (.022, .020, .052), "wood", .008); bx("l9", T3(.58, 0, .070), (.008, .008, .022), "gun", 0)
    group("lewis", g)
    def t():
        for a in (0, 130, -130): rod(f"t{a}", (0, 0, 0), (.34 * math.cos(R(a)), .34 * math.sin(R(a)), -.62), .020, "steel", .015, 8); bx(f"tf{a}", T3(.34 * math.cos(R(a)), .34 * math.sin(R(a)), -.62), (.035, .035, .010), "gun", .003)
        rod("tc", (0, 0, -.16), (0, 0, -.02), .032, "gun", None, 12)
    group("tripod", t)
def crate_kit():
    def c():
        bx("c0", T3(0, 0, .15), (.19, .27, .14), "wood", .006)
        for z in (.055, .15, .245): bx(f"c1{z}", T3(.192, 0, z), (.006, .268, .036), "khaki", .003)
        for y in (-.22, .22): bx(f"c2{y}", T3(.202, y, .15), (.008, .030, .142), "wood", .003)
        for s in (1, -1): bx(f"c3{s}", T3(0, s * .285, .18), (.07, .014, .016), "gun", .004)
    group("crate", c)
def case_kit(): group("case", lambda: (rod("cs", (0, 0, -.05), (0, 0, .035), .016, "mustard", None, 8), rod("cs2", (0, 0, .035), (0, 0, .055), .011, "mustard", None, 8)))
def gum(x, y, h, seed=1):
    """유칼립투스(개략): 옅은 줄기 + 층층이 벌어진 잎 덩이"""
    rn = random.Random(seed); A_ = lambda *v: np.array(v, float); top = (x, y + .10 * h, h * .62); rod(f"gt{seed}", (x, y, -.1), top, .030 * h, "bone", .018 * h, 9); E_ = []
    for k in range(6): a = k * TAU / 6 + rn.uniform(-.3, .3); q = (x + .20 * h * math.cos(a), y + .10 * h + .26 * h * math.sin(a), h * rn.uniform(.68, .92)); rod(f"gb{seed}{k}", (x, y + .05 * h, h * .42), q, .014 * h, "bone", .006 * h, 7); E_.append(q)
    nets(f"gl{seed}", lambda p: np.minimum.reduce([ell(p, T3(*q), (.17 * h, .19 * h, .085 * h)) for q in E_]) - .05 * h * vn(p / (.05 * h)), (x - .5 * h, y - .45 * h, .5 * h), (x + .5 * h, y + .65 * h, 1.1 * h), "uni2", .022 * h)
def land(seed=4, wheat=(), h=.62, n=10, posts=None, skip=None):
    """흙땅 + 밀 포기들 + 말뚝 울타리 + 먼 나무"""
    S.terrain(flat=30, seed=seed); rn = random.Random(seed); P = [[], [], []]
    for (x0, x1, y0, y1, k) in wheat:
        for _ in range(k):
            x, y = rn.uniform(x0, x1), rn.uniform(y0, y1)
            if skip and skip(x, y): continue
            P[rn.choice((0, 0, 1, 1, 2))].append((x, y, 0))
    for p, c, s in zip(P, ("mustard", "khaki", "mustard"), (1, 2, 3)):
        if p: LD.tufts(f"wh{s}", p, h, c, n, seed + s, (.30, .10), .013)
    ears = [(x + rn.uniform(-.08, .08), y + rn.uniform(-.08, .08), h * rn.uniform(.75, 1.1)) for q in P for x, y, _ in q for _ in range(2)]; vs, fs = [], []
    for x, y, z in ears:
        i = len(vs); a = rn.uniform(0, 6.3); dx, dy = .022 * math.cos(a), .022 * math.sin(a); vs += [(x, y, z - .05), (x + dx, y + dy, z + .01), (x + .05, y + .02, z + .12), (x - dx, y - dy, z + .01)]; fs.append((0 + i, 1 + i, 2 + i, 3 + i))
    if vs: mesh("ears", vs, fs, "mustard")
    if posts is not None:
        ys = [-9 + 1.5 * i for i in range(13)]; [rod(f"fp{i}", (posts, y, -.1), (posts + rn.uniform(-.04, .04), y, 1.02), .050, "wood", .042, 8) for i, y in enumerate(ys)]; [rod(f"fw{i}{z}", (posts, ys[i], z), (posts, ys[i + 1], z + rn.uniform(-.03, .03)), .010, "steel") for i in range(12) for z in (.42, .70, .94)]
    [gum(x, y, hh, 30 + i) for i, (x, y, hh) in enumerate(((-30, -6.5, 5.0), (-34, 4.6, 6.0), (-27, 8, 4.2)))]
def soldier(nm, k, M, w=None, gear=("belt",)): return person(nm, k, {**AU, **(w or {})}, gear, M)

# a) 떼가 군인 옆을 쏟아져 지나간다
CA = ((8.4, 0, 1.62), (0, 0, 1.10), 62)
def s_a(n=24):
    land(4, ((-16, -1.5, -7, 7, 420),), .5, 9, None, lambda x, y: abs(y) < 3.0 and x > -9); emu_kit(); lewis_kit(); crate_kit(); rn = random.Random(5); D_ = 8.0
    LN = [(-.98, 1.9), (1.02, 5.6), (-1.65, 6.1), (1.72, 2.6), (-2.5, 3.9), (2.55, .4), (-.50, .3, -9), (.55, 4.4, -9)]
    def build(p, i):
        out = {}
        for j, L_ in enumerate(LN):
            y0, ph = L_[:2]
            for q in range(-4, 1):
                x = ph + D_ * (q + p); lim = L_[2] if len(L_) > 2 else None
                if x > 7.3 or x < -24: continue
                yy = y0 if lim is None else math.copysign(1.0, y0) * (1.05 - .55 * (1 - ss(x, -12, -4)))
                y = yy * (1 - .62 * ss(x, 1.0, 5.6)); dx = .25; y2 = yy * (1 - .62 * ss(x + dx, 1.0, 5.6)); yw = math.degrees(math.atan2(y2 - y, dx)); f = p * 4 + j * .37 + .0
                e = emu(T3(x, y, 0) @ E(0, 0, yw), leg=f % 1, neck=(.10, 0, -.05), look=(3, 6 * math.sin(TAU * (p * 2 + j * .3)), -yw * .6 + (10 if y0 < 0 else -10) * ss(x, -2, 1) * (1 - ss(x, 1, 3))), lean=6, nm=f"{j}{q}")
                if j == 1 and q == -1: out["emu"] = e["head"]
        sw = math.sin(TAU * p); G_ = T3(.62, -.34, .66); put("tripod", G_); Mg = G_ @ E(0, -5 + 3 * math.sin(2 * TAU * p), 34 * sw) @ T3(0, 0, .07); put("lewis", Mg); gp = Mg @ V((-.27, 0, -.08))
        M1 = T3(.08, -.34, 0) @ E(0, 0, 20 * sw); a = soldier("s1", DL.reach(pose(head=(-9, 0, -46 * math.sin(TAU * p + .9)), hip=(6, 0, 0)), M1, hl=gp + V((0, .05, .02)), hr=gp + V((0, -.05, 0))), M1)
        M2 = T3(.0, .36, 0) @ E(0, 0, 8); b = soldier("s2", pose(head=(-9, 6 * sw, 42 * math.sin(TAU * p + 2.4)), hl=(.06, .30, 1.72), hr=(.06, -.30, 1.72), el=(0, 1, -.4), er=(0, -1, -.4), hip=(8, 0, 0)), M2); put("crate", T3(.55, .46, 0) @ E(0, 0, 12)); out.update(s1=a["head"], s2=b["head"], gun=Mg @ V((0, 0, 0))); return dict(a=out)
    return loop(n, build, CA, a=dict(hz=HZ(CA)))

# b) 밀밭에서 머리가 하나씩 쑥
CB = ((8.0, 0, 2.05), (0, 0, 1.28), 62)
def s_b(n=40):
    land(7, ((-20, 3.3, -6, 6, 1500), (1.5, 4.6, -1.8, 1.8, 170)), .80, 9); emu_kit(); rn = random.Random(3)
    H_ = [(1.9, .36, 20, -6), (.1, -.72, 2, 8), (-.9, .95, 5, -8), (-2.0, -.15, 8, 0), (-3.4, -1.5, 3, 10), (-3.9, 1.35, 11, -10), (-5.2, .35, 6, 0), (-6.3, -1.0, 13, 5), (-7.5, 1.9, 9, -5), (-8.2, -2.4, 15, 8), (-9.5, .9, 12, 0), (-10.5, -.4, 17, 0), (-12, 2.6, 10, 0), (-13, -2.9, 14, 0), (-14.5, .3, 18, 0), (-16, 1.9, 16, 0), (-17, -1.6, 19, 0)]
    def build(p, i):
        out = {}
        for j, (x, y, t0, yw) in enumerate(H_):
            u = (i - t0) / 5; v = 0 if u < 0 else 1 if u > 1.5 else min(1.12, 1.12 * math.sin(min(1, u) * math.pi / 2)) if u < 1 else 1.12 - .12 * (u - 1) / .5; tl = 0 if i < 30 else 20 * ss(i, 30, 35) * (1 if j % 2 else -1)
            e = emu(T3(x, y, -.48) @ E(0, 0, yw + (0 if j else 14)), neck=(.42 * (1 - v), 0, -1.02 * (1 - v)), look=(50 * (1 - v), tl + 2 * math.sin(i * .5 + j), (24 * math.sin(i * .28 + j * 1.7)) * (1 - ss(i, 24, 30))), nm=str(j), lod=0); out[f"h{j}"] = e["head"]
        return dict(a=out)
    return loop(n, build, CB, a=dict(hz=HZ(CB)))

# c) 군인 셋, 기관총 둘, 그리고 뒤에서 기웃거리는 에뮤
CC = ((8.4, 0, 1.45), (0, 0, 1.10), 62)
def s_c(n=40):
    land(9, ((-18, -2.6, -7, 7, 900),), .75, 9, -2.2); emu_kit(); lewis_kit(); crate_kit()
    for s in (-1, 1): G_ = T3(1.15, s * .62, .56); put("tripod", G_ @ T3(0, 0, .0) @ Matrix.Scale(.9, 4)); put("lewis", G_ @ T3(0, 0, .07) @ E(0, -8, s * 24))
    for x, y, zz, r in ((1.0, 0, 0, 4), (.98, .03, .30, -6)): put("crate", T3(x, y, zz) @ E(0, 0, r) @ Matrix.Scale(.9, 4))
    for o in list(bpy.data.objects): o["keep_"] = 1
    def build(p, i):
        out = {}; v = ss(i, 9, 15); w = ss(i, 22, 27)
        for k, (y, hw) in enumerate(((-.80, {}), (.0, dict(hat="cap", size=1.04)), (.80, {}))):
            gl = ss(i, 25, 29) * (1, 0, -1)[k] * -34; q = soldier(f"s{k}", pose(head=(0, 0, gl), chest=(1 + 1.2 * math.sin(i * .5 + k), 0, 0), hl=(.02, .28, .84), hr=(.02, -.28, .84)), T3(0, y, 0), hw); out[f"s{k}"] = q["head"]
        e = emu(T3(-1.05, .42, -.02) @ E(0, 0, -4), neck=(.42 * v, .02, -.75 * (1 - v) + .10 * v), look=(0, 16 * math.sin(i * .25) * v, -30 * w), nm="p"); out["emu"] = e["head"]
        e2 = emu(T3(-1.5, -.46, 0) @ E(0, 0, 6), neck=(.40 * w, 0, -.8 * (1 - w) + .05), look=(0, -14 * w, 26 * w), nm="p2"); return dict(a=out)
    return loop(n, build, CC, a=dict(hz=HZ(CC), g0=V((1.15, -.62, .75)), g1=V((1.15, .62, .75)), box=V((1.2, 0, .45))))

# d) 1,000마리 앞에서 고장
CD = ((-6.3, .22, 2.45), (3.0, .22, 1.10), 56)
def s_d(n=60):
    land(12, ((12, 30, -14, 14, 500),), .6, 8); emu_kit(); lewis_kit(); crate_kit(); rn = random.Random(11); P = []
    while len(P) < 84:
        x = 4.2 + 21 * rn.random() ** 1.15; y = rn.uniform(-1, 1) * (1.5 + .33 * (x - 2))
        if all((x - a) ** 2 + ((y - b) * 1.5) ** 2 > .95 for a, b, *_ in P): P.append((x, y, rn.random(), rn.uniform(-1, 1)))
    def build(p, i):
        wk = min(i, 20) / 12; sc = max(0, i - 41) / 12; out = {}
        for j, (x, y, f, s) in enumerate(P):
            a0 = 180 + 12 * s; go = ss(sc, .0, .25) * (1 if sc > 0 else 0); aw = (62 + 50 * f) * (1 if y > .3 * s else -1); yw = a0 + aw * -go; d = 5.2 * max(0, sc - .08 - .12 * f); px_ = x + 1.5 - 1.05 * wk + d * math.cos(R(yw)); py = y + d * math.sin(R(yw)); mv = i < 20 or sc > .05
            tl = (20 if j % 3 else -18) * ss(i, 29 + 2 * f, 33 + 2 * f) * (1 - go); emu(T3(px_, py, 0) @ E(0, 0, yw), leg=((i / 12 * (1.5 if i < 20 else 2.6) + f) % 1) if mv else None, neck=(.05 + .1 * go, 0, .05 * math.sin(i * .4 + j)), look=(4 * (1 - go), tl, 0), lean=6 * go, lod=0, nm=str(j))
        rc = .035 * (i % 2) if 14 <= i < 23 else 0; jm = ss(i, 23, 25); G_ = T3(.95, .24, .92); put("tripod", G_ @ Matrix.Scale(1.45, 4)) if 0 else put("tripod", G_ @ Matrix.Diagonal((1.2, 1.2, 1.45, 1))); Mg = G_ @ E(0, -2 - 7 * jm, 5 * math.sin(i * .22) * (1 - jm)) @ T3(-rc, 0, .09) @ Matrix.Scale(1.25, 4); put("lewis", Mg); gp = Mg @ V((-.27, 0, -.08)); hit = abs(math.sin((i - 28) * .9)) if 28 <= i < 41 else 0
        M1 = T3(.42, -.42, 0) @ E(0, 0, 24); q = soldier("g", DL.reach(pose(head=(6 + 8 * jm, 10 * jm * math.sin(i * .3), 0), hip=(7, 0, 0)), M1, hl=Mg @ V((-.13, .05, .14 + .26 * hit)) if i >= 27 else gp + V((0, .06, .02)), hr=gp + V((0, -.05, 0))), M1); sh = ss(i, 30, 35)
        b = soldier("m", pose(head=(2, 0, -28 * sh * (1 if i < 44 else -1)), hl=(.04, .28 + .12 * sh, .86 + .34 * sh), hr=(.04, -.28 - .12 * sh, .86 + .34 * sh), el=(-.2, 1, -.8), er=(-.2, -1, -.8)), T3(.25, .96, 0), dict(hat="cap")); put("crate", T3(1.3, -1.15, 0) @ E(0, 0, 80)); out.update(gun=Mg @ V((-.13, 0, .12)), muz=Mg @ V((.72, 0, 0)), g=q["head"], m=b["head"], mid=V((6, 0, 1.7))); return dict(a=out)
    return loop(n, build, CD, a=dict(hz=HZ(CD)))

# e) 트럭 추격
def truck_kit():
    def t():                                                                                           # 1930년대 짐차(개략): 앞=+X, 길이 3.7
        bx("b0", T3(0, 0, .62), (1.75, .34, .07), "gun", .01); bx("b1", T3(1.28, 0, .98), (.46, .36, .27), "teal", .05); bx("b2", T3(1.76, 0, .96), (.035, .33, .29), "steel", .03)
        for i in range(7): bx(f"b3{i}", T3(1.80, -.25 + i * .083, .96), (.012, .012, .24), "gun", 0)
        bx("b4", T3(.44, 0, 1.12), (.42, .64, .42), "teal", .05); bx("b5", T3(.44, 0, 1.86), (.50, .70, .045), "teal", .03); [rod(f"b6{a}{s}", (a, s * .60, 1.5), (a - .03, s * .62, 1.84), .030, "teal") for a in (.84, .05) for s in (1, -1)]; bx("b7", T3(.83, 0, 1.67), (.012, .58, .14), "glass", 0)
        bx("b8", T3(-.95, 0, .86), (.95, .74, .05), "wood", .01)
        for s in (1, -1):
            for z in (1.00, 1.16): bx(f"b9{s}{z}", T3(-.95, s * .74, z), (.95, .020, .060), "wood", .005)
            [bx(f"ba{s}{k}", T3(-1.75 + k * .8, s * .765, 1.05), (.030, .016, .20), "gun", .003) for k in range(3)]; nets(f"bf{s}", lambda p, s=s: np.maximum(np.abs(np.hypot(p[..., 0] - 1.18, p[..., 2] - .42) - .50) - .022, np.maximum(np.abs(p[..., 1] - s * .62) - .15, .36 - p[..., 2])), (.6, s * .62 - .2, .3), (1.8, s * .62 + .2, 1.0), "teal", .016); rod(f"bl{s}", (1.70, s * .46, 1.10), (1.86, s * .46, 1.10), .085, "steel", .100, 16); rod(f"bm{s}", (1.855, s * .46, 1.10), (1.87, s * .46, 1.10), .085, "cream", None, 16)
        bx("bb", T3(1.95, 0, .60), (.03, .72, .05), "steel", .01)
    group("truck", t)
    def w():
        nets("wt", lambda p: np.hypot(np.hypot(p[..., 0], p[..., 2]) - .33, p[..., 1]) - .085, (-.45, -.12, -.45), (.45, .12, .45), "gun", .018); rod("wh", (0, -.05, 0), (0, .05, 0), .085, "steel", None, 14); [rod(f"ws{k}", (0, 0, 0), (.31 * math.cos(k * TAU / 8), 0, .31 * math.sin(k * TAU / 8)), .022, "khaki") for k in range(8)]; rod("wr", (0, -.045, 0), (0, .045, 0), .0, "khaki")
    group("wheel", w)
CE = ((9.4, -4.9, 2.1), (.1, .22, 1.48), 60)
def s_e(n=16):
    S.terrain(flat=34, seed=15); emu_kit(); truck_kit(); lewis_kit(); rn = random.Random(6); PER = 6.0; [gum(x, y, hh, 30 + i) for i, (x, y, hh) in enumerate(((-30, 6, 5), (-34, 14, 6), (-24, 17, 4.6)))]
    Q_ = [(rn.uniform(0, PER), rn.choice((rn.uniform(1.3, 12), rn.uniform(-5.5, -1.5)))) for _ in range(90)]
    with_ = []
    def mv():
        for c, s, k in (("mustard", 1, 0), ("khaki", 2, 1)): LD.tufts(f"mt{s}", [(x + PER * q, y, 0) for m_, (x, y) in enumerate(Q_) if m_ % 2 == k for q in range(-5, 3)], .5, c, 9, 3 + s, (.3, 0), .013)
        for q in range(-5, 4):
            for z in (0, 3): rod(f"mp{q}{z}", (q * PER + z, 2.6, -.1), (q * PER + z, 2.6, 1.0), .05, "wood")
    group("strip", mv)
    def build(p, i):
        put("strip", T3(-PER * p, 0, 0)); ju = lambda k, a: a * abs(math.sin(TAU * (p * k))); z = .02 + ju(2, .12); pit = 3.2 * math.sin(TAU * p * 2 + .6); rol = 3.0 * math.sin(TAU * p + 1); Mt = T3(-2.6, .35, z) @ E(rol, -pit, 0); put("truck", Mt)
        for x in (1.18, -1.15):
            for s in (1, -1): put("wheel", T3(-2.6 + x, .35 + s * .62, .41 + (ju(2, .05) if x > 0 else .05 * abs(math.cos(TAU * p * 2)))) @ E(0, math.degrees(PER * p / .41) % 360, 0))
        b = .20 * abs(math.sin(TAU * p * 2 + .9)); Mp = Mt @ T3(-.62, 0, .91 + b); Mg = Mt @ T3(-.10, 0, 2.05 + .5 * b) @ E(0, -14 - 60 * b, 22 * math.sin(TAU * p)); put("lewis", Mg); gp = Mg @ V((-.30, 0, -.06)); g = soldier("g", DL.reach(pose(head=(0, 12 * math.sin(TAU * p), 0), fl=(.10, .22, .09), fr=(-.10, -.22, .09)), Mp, hl=gp + V((0, .05, 0)), hr=gp + V((0, -.05, 0))), Mp)
        d = soldier("d", DL.reach(pose(head=(4, 0, 0)), Mt @ T3(.30, .30, .62), hl=Mt @ V((.66, .42, 1.50)), hr=Mt @ V((.66, .18, 1.50))), Mt @ T3(.30, .30, .62), dict(hat="cap", size=.82)); out = dict(g=g["head"], truck=Mt @ V((1.2, 0, 1.3)), muz=Mg @ V((.72, 0, 0)))
        for j, (x, y, f, lk) in enumerate(((2.55, -.42, 0, 150), (1.0, -1.35, .45, 0), (3.5, .80, .7, 0), (1.3, 1.55, .2, 0), (-4.5, 3.9, .1, 0), (-7.5, 5.0, .6, 0), (-1.8, 4.6, .35, 0))):
            e = emu(T3(x + .10 * math.sin(TAU * p + j * 2), y, 0) @ E(0, 0, -4), leg=(p * 3 + f) % 1, neck=(.16 if not lk else .04, 0, -.10 if not lk else .03), look=(2, 0, lk * (.5 - .5 * math.cos(TAU * p)) * .8), lean=8, nm=str(j)); out[f"e{j}"] = e["head"]
        return dict(a=out)
    return loop(n, build, CE, a=dict(hz=HZ(CE)))

# f) 철수: 등을 보이며 떠나는 군인들, 모자를 주워 쓴 에뮤
CF = ((8.6, .0, 2.15), (0, .0, 1.18), 60)
def hat_kit():
    def h(): nets("hk", lambda p: np.minimum(np.maximum(ell(p, T3(0, 0, .03), (.165, .165, .16)), -p[..., 2]), np.maximum(np.abs(np.hypot(p[..., 0], p[..., 1]) - .20) - .075, np.abs(p[..., 2] - .01 + .25 * np.abs(p[..., 1])) - .012)), (-.32, -.32, -.1), (.32, .32, .24), "khaki", .010); nets("hb", lambda p: np.maximum(ell(p, T3(0, 0, .03), (.174, .174, .17)), np.abs(p[..., 2] - .035) - .018), (-.2, -.2, 0), (.2, .2, .1), "uni", .009)
    group("hat", h)
def s_f(n=40):
    land(21, ((-20, 1.2, -8, -1.9, 560), (-20, 1.2, 1.9, 8, 560)), .68, 9); emu_kit(); lewis_kit(); crate_kit(); hat_kit(); rn = random.Random(2)
    SD = [(1.9, 1.22, 0), (.8, -1.42, 1), (-1.4, 1.45, 2), (-2.2, -1.55, 3), (-4.3, 1.60, 4), (-5.2, -1.6, 5), (-7.4, 1.7, 6), (-8.3, -1.75, 7), (-10.5, 1.9, 8), (-11.5, -1.9, 9)]
    def build(p, i):
        out = {}; d = i / 12 * .95
        for k, (x, y, ph) in enumerate(((.5, -.48, 0), (-.1, .50, .5), (-1.9, .0, .3))):
            x_ = x - d; w = walk((i / 12 * 1.0 + ph) % 1, .30, .10, 9, arm=.16); w["head"] = (16, 4 * math.sin(i * .5 + k), 0); M_ = T3(x_, y, 0) @ E(0, 0, 180)
            if k == 0: w["hr"] = (.10, -.24, 1.42)
            if k == 1: w["hl"], w["hr"] = (.30, .22, 1.02), (.30, -.22, 1.02)
            q = soldier(f"w{k}", w, M_, dict(hat="hair") if k == 0 else dict(hat="cap") if k == 2 else {}); out[f"s{k}"] = q["head"]
            if k == 0: put("lewis", q["Mc"] @ T3(.02, -.30, .36) @ E(0, 172, 0) @ T3(-.1, 0, 0))
            if k == 1: put("crate", T3(q["hl"].x * .5 + q["hr"].x * .5 - .12, y, q["hl"].z - .22))
        for j, (x, y, c) in enumerate(SD):
            a = math.degrees(math.atan2((0 - y), (-.6 - d - x))); nod = 5 * math.sin(i * .45 + c * 1.3); face = ss(i, 24, 30) if j == 0 else 0; base = -math.copysign(70, y) if j > 1 else (-62 if y > 0 else 62); rel = (a - base + 180) % 360 - 180; rel = max(-110, min(110, rel)); tocam = max(-110, min(110, -base + 0)) ; e = emu(T3(x, y, 0) @ E(0, 0, base), neck=(.02, 0, .04 * math.sin(i * .3 + c)), look=(nod, 12 * face, rel * (1 - face) + tocam * face), nm=str(j), lod=0); out[f"e{j}"] = e["head"]
            if j == 0: put("hat", e["H"] @ T3(.03, 0, .150) @ E(6, -6, 0))
        return dict(a=out)
    return loop(n, build, CF, a=dict(hz=HZ(CF)))

# g) 탄피가 쌓인다
CG = ((5.9, -4.6, 1.85), (.28, 0, 1.12), 55)
def s_g(n=36):
    land(25, ((-20, -3, -14, 14, 700),), .68, 9, -3.4); lewis_kit(); crate_kit(); case_kit(); rn = random.Random(9); N_ = 560; C_ = []
    for k in range(N_): a, r = rn.uniform(0, TAU), rn.random() ** .6; t = k / N_; rr = .18 + .62 * t; C_.append((.66 + rr * r * math.cos(a) * .9, -.58 + rr * r * math.sin(a) * .75, max(.014, .40 * t * (1 - r) ** .9 + .014), rn.uniform(0, 360), rn.uniform(70, 110)))
    put("crate", T3(-.35, -.95, 0) @ E(0, 0, 30)); put("crate", T3(-.30, -.92, .30) @ E(0, 0, 18)); put("crate", T3(-1.1, .95, 0) @ E(0, 0, -20))
    for o in list(bpy.data.objects): o["keep_"] = 1
    def build(p, i):
        rc = .045 if i % 2 else 0; G_ = T3(.62, 0, .74); put("tripod", G_); Mg = G_ @ E(0, -7 + 1.2 * (i % 2), 8 * math.sin(i * .35)) @ T3(-rc, 0, .07); put("lewis", Mg); gp = Mg @ V((-.27, 0, -.08)); M1 = T3(.02 - rc * .5, .02, 0) @ E(0, 0, 4)
        q = soldier("g", DL.reach(pose(head=(6 + 2 * (i % 2), 0, 0), hip=(8, 0, 0), fl=(.16, .18, .09), fr=(-.20, -.16, .09)), M1, hl=Mg @ V((-.36, .04, .0)), hr=gp), M1); b = soldier("m", pose(head=(2 + 7 * math.sin(i * .5), 0, -24), hl=(.16, .16, 1.10), hr=(.18, -.14, 1.06)), T3(-1.05, .55, 0) @ E(0, 0, -22), dict(hat="cap")); k = int(40 + (N_ - 40) * min(1, i / 30))
        for x, y, z, a, b_ in C_[:k]: put("case", T3(x, y, z) @ E(0, 0, a) @ E(0, b_, 0) @ Matrix.Scale(1.35, 4))
        return dict(a=dict(muz=Mg @ V((.74, 0, 0)), ej=Mg @ V((-.10, -.05, .0)), pile=V((.66, -.58, .30)), g=q["head"], m=b["head"]))
    return loop(n, build, CG, a=dict(hz=HZ(CG)))

# h) 또 군대를 불러 달라는 편지, 낚아채는 에뮤
CH = ((8.0, 0, 1.60), (0, -.02, 1.12), 62)
def s_h(n=44):
    land(31, ((-20, -1.0, -7, 7, 1100),), .74, 9, -.75); emu_kit(); FM = dict(top="red", bot="denim", boot="boot", hat="bucket", hatc="cream", cargo=False)
    def paper(M):
        bx("pp", M, (.006, .165, .215), "paper", 0); [bx(f"pl{k}", M @ T3(.009, -.02 * (k % 2), .13 - k * .055), (.003, .11 - .02 * (k % 2), .010), "gun", 0) for k in range(5)]; bx("pr", M @ T3(.009, .08, -.14), (.003, .035, .030), "red", 0)
    def build(p, i):
        gr = ss(i, 10, 15); pl = ss(i, 18, 24); sh = math.sin(i * 1.6) * .03 * (i > 24) * (i < 36); up = ss(i, 33, 38); M1 = T3(0, -.62, 0) @ E(0, 0, 34 + 14 * pl)
        hp = V((.34, -.30 + .16 * gr, 1.06)).lerp(V((.30, -.16, 1.12)), pl); let = hp + V((.03, .10, .10)); own = i < 18
        H_ = V((.30, .30, 1.62)); tgt = V((.02 + .30 * gr, 0, -.22 * gr)) if i < 18 else V((.32 - .22 * pl, 0, -.22 + .04 * pl))
        e = emu(T3(.02, 1.42, 0) @ E(0, 0, -78), neck=(tgt.x + sh, 0, tgt.z), look=(16 * gr * (1 - pl), -14 * up, 24 * (1 - gr) + 48 * up), nm="e"); bl = e["bill"]
        if own: M_l = Matrix.Translation(let) @ E(0, -6, 8); hr = hp
        else: M_l = Matrix.Translation(bl + V((.02, -.02, -.19))) @ E(6 * math.sin(i * .6), 0, 4)
        hold = not own and i < 27; hr = bl + V((0, -.17, -.22)) if hold else hp if own else V((.34, -.20, 1.34 + .05 * math.sin(i * .9))); paper(M_l); w = DL.reach(pose(head=(-2, 0, 6 * gr), hip=(-6 * pl * (1 - up) + 5 * up, 0, 0), hl=(.10, .30, .95)), M1, hr=V(hr) if (V(hr) - V((0, -.5, 1.1))).length < 1.0 else V((.3, -.1, 1.2)))
        q = person("f", w, FM, (), M1); out = dict(f=q["head"], e=e["head"], paper=M_l.translation)
        for j, (x, y, t0) in enumerate(((-2.2, -1.0, 4), (-3.0, .1, 9), (-4.4, 1.1, 14), (-5.5, -.5, 20))): v = ss(i, t0, t0 + 5); emu(T3(x, y, -.3) @ E(0, 0, 5), neck=(.3 * (1 - v), 0, -.8 * (1 - v)), look=(0, 10 * math.sin(i * .2 + j), 0), nm=f"k{j}")
        return dict(a=out)
    return loop(n, build, CH, a=dict(hz=HZ(CH)))

# i) 눈싸움
CI = ((7.5, .10, 1.55), (0, .10, 1.06), 62)
def s_i(n=24):
    land(37, ((-20, -3.0, -8, 8, 900),), .72, 9); emu_kit(); lewis_kit()
    def build(p, i):
        a = math.sin(TAU * p); b = math.sin(TAU * p + 2.2); M1 = T3(0, -.50, 0) @ E(0, 0, 64); q = soldier("s", pose(hip=(5 + 3 * a, 0, 0), head=(-4, 3 * b, -14), hl=(.02, .36, 1.00), hr=(.02, -.36, 1.00), el=(-.3, 1, .1), er=(-.3, -1, .1), fl=(.05, .17, .09), fr=(-.05, -.17, .09)), M1)
        e = emu(T3(-.05, 1.10, 0) @ E(0, 0, -64), neck=(.08 - .05 * a, 0, -.16 + .02 * b), look=(6 + 3 * b, 4 * a, -4), nm="e"); out = dict(s=q["head"], e=e["head"], bill=e["bill"])
        for k, (x, y) in enumerate(((-2.6, -1.42), (-3.2, -.80))): soldier(f"b{k}", pose(head=(0, 5 * math.sin(TAU * p + k), 24), hl=(.1, .2, 1.1), hr=(.1, -.2, 1.1)), T3(x, y, 0) @ E(0, 0, 10), dict(hat="cap") if k else {})
        for k, (x, y) in enumerate(((-2.4, 1.5), (-3.3, .85), (-4.6, 1.95), (-5.4, .55))): emu(T3(x, y, 0) @ E(0, 0, -14), neck=(0, 0, .05 * math.sin(TAU * p + k)), look=(0, 10 * math.sin(TAU * p + k * 1.4), -12), nm=f"k{k}")
        return dict(a=out)
    return loop(n, build, CI, a=dict(hz=HZ(CI)))
def s_z(): k = s_a(); k["cam"] = ((8.4, 0, 1.95), (0, 0, 1.95), 60); k["a"] = dict(hz=HZ(k["cam"])); return k      # 표지 전용: 명판 아래로 얼굴이 보이게 내린 첫 장면
SHOTS = dict(z=s_z, a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i)
if __name__ == "__main__": main(SHOTS)
