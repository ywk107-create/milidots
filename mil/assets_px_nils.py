"""MD163 장군이 된 펭귄 3D(에든버러 동물원의 임금펭귄, 개략): 펭귄·캐릭터형 근위병·돌담·못·계단·액자·책상.
제복·표지는 실제 부대 것을 따라 그리지 않은 짙은 남색 단색 옷이고, 펭귄 날개의 금색 표도 실제 훈장·휘장이 아니다.
샷: a 줄지어 경례하는 사이로 걸어오는 펭귄 / b 1972년 첫 만남 / c 승진 계단 / d 별 둘 단상 / e 사열 / f 1·2·3대 / g 책상 위 마스코트 / h 올려다본 경례 / i 두 병사의 판정
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_nils.py <샷,…> px3/MD163 [장 번호,…]"""
from assets_px_birds import *
import assets_px_land as LD, assets_px_salute as SA
HZ = lambda cam: (lambda a, b: V((a.x + (b.x - a.x) * 9000, a.y + (b.y - a.y) * 9000, a.z)))(V(cam[0]), V(cam[1]))
GD = dict(top="denim", bot="denim", boot="gun", hat="cap", hatc="denim", hand="cream", nape=-.17, cargo=False)
ss = lambda x, a, b: ease((x - a) / (b - a)); TAU = 2 * math.pi
DN = SA.DOWN; SL = SA.KSAL

def guard(nm, M, u=None, w=None, belt=True, **k):
    """근위병(개략). u=None 차렷, 0~1 거수경례"""
    K_ = SA.stand(**k)
    if u is None: q = person(nm, K_, {**GD, **(w or {})}, (), M)
    else: K_["hr"] = tuple(SA.HID(K_, -1)); K_["er"] = (0, 1, 0); q = person(nm, K_, {**GD, **(w or {})}, (), M, cut=("hand1",)); SA.salute(nm + "a", q, u, "denim", "cream", A0=DN, A1=SL, skin="cream")
    if belt: SA.wear(nm + "wb", q, lambda l: np.maximum(SA.bodyf(l, .015), np.abs(l[..., 2] + .030) - .020), "cream", .010); bx(nm + "bk", q["Mc"] @ T3(.168 * q["U"], 0, -.030 * q["U"]), (.010, .030, .026), "mustard", .003)
    return q
def stones(x=-5.0, y0=-7, y1=7, h=2.2, seed=3, gate=None):
    """돌담 + 담 위 갓돌 + 뒤 나무"""
    SA.blocks("sw", x, y0, y1, 0, h, .62, .34, ("wall", "rock", "wall"), seed, [(-gate, gate, 0, h + 1)] if gate else [], gap=.018); bx("swc", T3(x, (y0 + y1) / 2, h + .07), (.20, (y1 - y0) / 2, .08), "rock", .03)
    for i, (yy, hh) in enumerate(((-6.2, 5.2), (-3.0, 4.2), (3.4, 4.6), (6.6, 5.6))): SA.tree(x - 2.6 - (i % 2), yy, hh, i)
def flag(nm, x, y0, y1, z0, z1, c, n=14):
    """천 줄 깃발은 쓰지 않는다(실제 국기·부대기 금지) — 색 삼각 장식 줄"""
    P = [(x, y0 + (y1 - y0) * k / n, z0 + (z1 - z0) * k / n - .42 * math.sin(math.pi * k / n)) for k in range(n + 1)]; [rod(f"{nm}r{k}", P[k], P[k + 1], .012, "cream") for k in range(n)]; vs, fs = [], []
    for j, cc in enumerate(c):
        vs, fs = [], []
        for k in range(j, n, len(c)): a, b = V(P[k]), V(P[k + 1]); q = a.lerp(b, .15), a.lerp(b, .85); i = len(vs); vs += [q[0], q[1], (q[0] + q[1]) / 2 + V((.03, 0, -.28))]; fs.append((i, i + 1, i + 2))
        mesh(f"{nm}{j}", vs, fs, cc)
def paving(x0=-8, x1=6, y=1.15, seed=2):
    """돌길"""
    rn = random.Random(seed); x = x0
    while x < x1:
        w = rn.uniform(.46, .66); yy = -y
        while yy < y - .05: l = min(rn.uniform(.5, .9), y - yy); bx(f"pv{x:.2f}{yy:.2f}", T3(x + w / 2, yy + l / 2, -.02 + rn.uniform(0, .012)), (w / 2 - .018, l / 2 - .018, .035), rn.choice(("wall", "wall", "rock")), .012); yy += l
        x += w
def yard(seed=21, pv=1.15, tuft=70): S.terrain(flat=26, seed=seed); SA.tufts(tuft, (-4.6, 2.0), (-5.0, 5.0), 7); paving(y=pv)
def fix():
    for o in list(bpy.data.objects): o["keep_"] = 1

# a) 줄지어 경례하는 사이로 걸어온다
CA = ((6.3, 0, .98), (0, 0, .98), 50)
def s_a(n=42):
    yard(4, 1.0); stones(-9.5, -9, 9, 2.6); flag("fa", -6.5, -3.4, 3.4, 4.2, 4.2, ("red", "cream", "mustard")); penguin_kit(); fix()
    def build(p, i):
        out = {}; x = .9 + .050 * i
        for k in range(4):
            for s in (1, -1):
                X = 1.35 - 1.25 * k; t0 = 1 + 3 * k + (0 if s > 0 else 1.5); u = .75 + .25 * ss(i, 0, 3) if k == 0 else ss(i, t0 - 2, t0 + 3); q = guard(f"g{k}{s}", T3(X, s * 1.02, 0) @ E(0, 0, -s * 62), u, head=(5, 0, s * 4)); out[f"g{k}{'l' if s > 0 else 'r'}"] = q["head"]
        e = penguin(T3(x, 0, .02) @ Matrix.Scale(1.28, 4), walk=(i / 12 * 1.25) % 1, head=(-9 + 3 * math.sin(i * .5), 0, 24 * math.sin(TAU * i / 42)), flap=(16 + 8 * math.sin(i * .65), 16 - 8 * math.sin(i * .65)), lean=-4); out.update(p=e["head"], med=e["medal"], top=e["top"])
        return dict(cam=((6.3 + .034 * i, 0, .98), (0 + .034 * i, 0, .98), 50), a=out)
    return loop(n, build, CA, a=dict(hz=HZ(CA)))

# b) 1972년: 동물원 못가에서 첫 만남
CB = ((7.6, .0, 1.72), (0, .0, 1.06), 62)
def pool():
    S.terrain(flat=26, seed=8); rn = random.Random(5); bx("po", T3(-2.9, .3, .05), (1.5, 2.4, .045), "water", .02)
    for k in range(26): a = k * TAU / 26; LD.stone(-2.9 + 1.62 * math.cos(a), .3 + 2.5 * math.sin(a), .06, rn.uniform(.18, .32), 40 + k, "rock")
    for k, (x, y, r) in enumerate(((-4.6, 1.8, .9), (-4.9, -.2, .8), (-4.4, -2.2, 1.0), (-5.2, 3.2, 1.0))): LD.stone(x, y, .1, r, 70 + k, "rock", (1.2, 1, .8))
def s_b(n=40):
    pool(); stones(-7.0, -8, 8, 2.4, 5); penguin_kit(); fix(); PG = [(-1.0, .95, -18, .0), (-2.0, -.95, 24, .3), (-4.35, 1.75, 0, .6), (-4.2, -.5, 10, .2), (-1.25, 1.55, -40, .8)]
    def build(p, i):
        b = ss(i, 4, 14); nod = ss(i, 22, 26) - ss(i, 28, 32); M1 = T3(0, -.62, 0) @ E(0, 0, 58); q = guard("o", M1, None, hip=(20 * b, 0, 0), chest=(3 + 12 * b, 0, 0), head=(4 + 10 * b + 8 * nod, 0, -6), hr=(.02 + .36 * ss(i, 12, 18), -.24, .86 + .06 * b), hl=(-.12 * b + .02, .26, .86))
        e = penguin(T3(.25, .52, 0) @ E(0, 0, -50) @ Matrix.Scale(1.12, 4), walk=(i / 12) % 1 if i < 8 else None, head=(-20 * b + 12 * (ss(i, 30, 33) - ss(i, 35, 38)), 9 * math.sin(i * .3), 14 * (1 - b)), flap=(12 + 26 * (ss(i, 16, 19) - ss(i, 24, 28)), 12 + 50 * (ss(i, 16, 20) - ss(i, 26, 30))), medal=False)
        for k, (x, y, yw, f) in enumerate(PG): penguin(T3(x, y, .30 if x < -4 else 0) @ E(0, 0, yw), head=(-6, 8 * math.sin(i * .2 + k), 26 * math.sin(i * .16 + k * 2)), flap=(10 + 8 * math.sin(i * .35 + k), 10), medal=False)
        return dict(a=dict(o=q["head"], p=e["head"]))
    return loop(n, build, CB, a=dict(hz=HZ(CB)))

# c) 승진 계단 다섯 칸
ST = [(-.9 * k, (-.52, .50)[k % 2], .62 * k) for k in range(5)]                                          # 칸마다 (x, y, 윗면 z)
def steps3():
    for k, (x, y, z) in enumerate(ST):
        bx(f"st{k}", T3(x, y, z - 1.5), (.50, .56, 1.5), ("wall", "rock")[k % 2], .03); bx(f"sc{k}", T3(x, y, z - .035), (.54, .60, .045), "cream", .015); [bx(f"sb{k}{j}{r_}", T3(x + .505, y - .37 + .37 * j + (.18 if r_ % 2 else 0) * (j < 2), z - .20 - .19 * r_), (.010, .165, .080), ("rock", "wall")[(k + j + r_) % 2], .008) for j in range(3) for r_ in range(9) if z - .2 - .19 * r_ > -.3]
CC = lambda u: ((7.2 - .9 * u, 0, 1.75 + .62 * u), (-.9 * u, 0, .58 + .62 * u), 60)
def s_c(n=72):
    S.terrain(flat=26, seed=8); steps3(); stones(-9.0, -9, 9, 2.6, 7); penguin_kit(); SA.tufts(50, (-3, 3), (-3, 3), 9); fix()
    def build(p, i):
        t = max(0, i - 4) / 13.5; k = min(4, int(t)); f = t - k if k < 4 else 0; h = ss(f, .48, .92) if k < 4 else 0; a, b = V(ST[k]), V(ST[min(4, k + 1)]); q = a.lerp(b, h); hp = .42 * math.sin(math.pi * h); cr = max(0, math.sin(math.pi * ss(f, .28, .50))) * .16 + (.14 * (1 - ss(f, .0, .14)) if t > 0 and k > 0 else 0); yw = (40 if b.y > a.y else -40) * (ss(f, .2, .4) if k < 4 else 0) * (1 - ss(f, .9, 1) * .5); sm = t - .25
        e = penguin(Matrix.Translation(q + V((.10, 0, 0))) @ E(0, 0, yw) @ Matrix.Scale(1.10, 4), head=(-12 * (1 - h) if k < 4 else -8, 0, 10 * math.sin(i * .35) if k == 4 else 0), flap=(12 + 62 * math.sin(math.pi * h), 12 + 62 * math.sin(math.pi * h)) if k < 4 else (14 + 30 * abs(math.sin(i * .55)),) * 2, hop=hp, squash=1 - cr, medal=True)
        u = max(0, min(4, sm)); u = int(u) + ease(min(1, max(0, (u - int(u) - .15) / .7))); u = min(4, u); return dict(cam=CC(u), a={**{f"s{j}": V((x + .5, y, z - .24)) for j, (x, y, z) in enumerate(ST)}, "p": e["head"], "foot": q})
    return loop(n, build, CC(0), a=dict(hz=HZ(CC(0))))

# d) 별 둘 단상
CD = ((6.2, 0, .82), (0, 0, 1.22), 62)
def star(nm, M, r=.20):
    vs = [V((.05, 0, 0)), V((-.05, 0, 0))] + [V((0, (r if k % 2 == 0 else r * .44) * math.sin(k * TAU / 10), (r if k % 2 == 0 else r * .44) * math.cos(k * TAU / 10))) for k in range(10)]; mesh(nm, [M @ v for v in vs], [(0, 2 + k, 2 + (k + 1) % 10) for k in range(10)] + [(1, 2 + (k + 1) % 10, 2 + k) for k in range(10)], "mustard")
def s_d(n=32):
    yard(4, 2.2, 40); stones(-6.0, -8, 8, 3.0, 3); flag("fd", -4.2, -2.6, 2.6, 3.5, 3.5, ("mustard", "cream", "denim")); bx("pd", T3(0, 0, .26), (.55, .72, .26), "wall", .03); bx("pd2", T3(0, 0, .55), (.48, .62, .05), "cream", .02); bx("pd3", T3(.02, 0, .02), (.62, .80, .06), "rock", .02); [bx(f"pdv{j}", T3(.555, -.48 + .48 * j, .27), (.008, .17, .15), "denim", .006) for j in range(3)]; penguin_kit(); fix()
    for s in (1, -1): pass
    def build(p, i):
        w = TAU * p; e = penguin(T3(0, 0, .60) @ E(0, 0, 9 * math.sin(w)) @ Matrix.Scale(1.06, 4), head=(-13 + 4 * math.sin(w * 2), 0, 20 * math.sin(w)), flap=(26 + 16 * math.sin(w * 2), 26 + 16 * math.sin(w * 2)), lean=-6); out = dict(p=e["head"], med=e["medal"])
        for s in (1, -1): M_ = T3(.1, s * .78, 1.42 + .05 * math.sin(w * 2 + s)) @ E(0, 0, 38 * math.sin(w + s * .6)); star(f"sr{s}", M_, .25); out[f"s{'l' if s > 0 else 'r'}"] = M_.translation
        for s in (1, -1): guard(f"g{s}", T3(-1.7, s * 1.25, 0) @ E(0, 0, -s * 12), 1.0, head=(0, 0, -s * 10))
        return dict(a=out)
    return loop(n, build, CD, a=dict(hz=HZ(CD)))

# e) 사열: 줄 앞을 지나다 한 명 앞에 멈춰 빤히 본다
CE = ((6.9, -2.6, 1.42), (-.1, -.05, .98), 62)
def s_e(n=48):
    yard(4, 2.4, 40); stones(-6.5, -9, 9, 2.6, 3); penguin_kit(); fix(); Y_ = [-2.1, -1.28, -.46, .36, 1.18, 2.0, 2.82, 3.64]
    def build(p, i):
        y = .95 - 1.00 * min(1, i / 22) if i < 22 else -.05; y += -1.1 * max(0, (i - 40)) / 12; stop = ss(i, 20, 25) * (1 - ss(i, 37, 41)); mv = i < 22 or i >= 40; out = {}
        for k, yy in enumerate(Y_):
            me = k == 2; gulp = .5 * math.sin(i * 1.3) * (me and 26 < i < 39); q = guard(f"g{k}", T3(-.45, yy, 0) @ E(0, 0, gulp), None, head=(-7 - (4 * ss(i, 26, 30) if me else 0), 0, 0), hl=(.0, .245, .84), hr=(.0, -.245, .84)); out[f"g{k}"] = q["head"]
        e = penguin(T3(.52, y - .40 * stop * 0, .02) @ E(0, 0, -90 - 78 * stop) @ Matrix.Scale(1.10, 4), walk=(i / 12 * 1.3) % 1 if mv else None, head=(-24 * stop + (10 * (ss(i, 29, 31) - ss(i, 33, 35))), 12 * stop * math.sin(i * .35), 0), flap=(34 * stop + 12, 34 * stop + 12), lean=-5); out["p"] = e["head"]; return dict(a=out)
    return loop(n, build, CE, a=dict(hz=HZ(CE)))

# f) 1대·2대는 액자, 3대가 걸어 나온다
CF = ((7.6, 0, 1.52), (0, 0, 1.10), 62)
def frame3(nm, M, c="mustard"):
    bx(nm + "bk", M @ T3(-.10, 0, 0), (.02, .40, .50), "teal", .004)
    for s in (1, -1): bx(f"{nm}v{s}", M @ T3(0, s * .42, 0), (.07, .055, .565), c, .018); bx(f"{nm}h{s}", M @ T3(0, 0, s * .52), (.07, .42, .055), c, .018); bx(f"{nm}w{s}", M @ T3(.01, s * .355, 0), (.05, .014, .46), "cream", .004)
    [nets(f"{nm}c{a}{b}", lambda p, a=a, b=b: ell(p, M @ T3(.02, a * .42, b * .52), (.085, .085, .085)), M @ V((-.08, a * .42 - .1, b * .52 - .1)), M @ V((.12, a * .42 + .1, b * .52 + .1)), c, .014) for a in (1, -1) for b in (1, -1)]
def s_f(n=52):
    S.terrain(flat=26, seed=4); paving(-1.5, 6, 2.2); SA.blocks("rw", -1.3, -4, 4, 0, 4.6, .70, .36, ("brickw",), 6, [], gap=.014); bx("rb", T3(-1.05, 0, .30), (.06, 4, .30), "cream", .02); bx("rc", T3(-1.02, 0, .63), (.09, 4, .04), "wood", .02); penguin_kit()
    FR = [T3(-.95, -.62, 1.22), T3(-.95, .62, 1.22)]; [frame3(f"f{k}", M) for k, M in enumerate(FR)]; fix()
    def build(p, i):
        out = {}; hp = [ss(i, 12, 18), ss(i, 24, 31)]
        for k, M in enumerate(FR): w = math.sin(i * .25 + k * 2); e = penguin(M @ T3(-.06, 0, -.46) @ E(0, 0, (16, -16)[k]) @ Matrix.Diagonal((.34, .92, .92, 1)), head=(-4, 5 * w, 20 * w), flap=(8, 8), medal=(k == 0 and i < 12) or (k == 1 and 18 <= i < 24)); out[f"f{k}"] = M @ V((.1, 0, -.60)); out[f"m{k}"] = e["medal"]
        x = -.15 + 1.05 * ss(i, 20, 34); e = penguin(T3(x, .0 + 1.45 * (1 - ss(i, 14, 32)), .02) @ E(0, 0, -62 * (1 - ss(i, 27, 34))) @ Matrix.Scale(1.06, 4), walk=(i / 12 * 1.3) % 1 if 12 < i < 34 else None, head=(-10 * ss(i, 34, 38), 0, 14 * math.sin(i * .3) * ss(i, 36, 40)), flap=(12 + 30 * abs(math.sin(i * .5)) * ss(i, 36, 39),) * 2, medal=i >= 31); out.update(p=e["head"], m2=e["medal"])
        pts = [out["m0"], out["m1"], out["m2"]]
        for k in (0, 1):
            if 0 < hp[k] < 1: q = V(pts[k]).lerp(V(pts[k + 1]), hp[k]) + V((.45 * math.sin(math.pi * hp[k]), 0, .42 * math.sin(math.pi * hp[k]))); put("pg_medal", Matrix.Translation(q) @ E(0, 0, 90 + 720 * hp[k]) @ Matrix.Scale(1.7, 4)); out["fly"] = q
        return dict(a=out)
    return loop(n, build, CF, a=dict(hz=HZ(CF)))

# g) 책상: 지휘 대신 생선
CG = ((6.6, .0, 1.72), (0, .0, 1.06), 62)
def fish3(nm, M): nets(nm, lambda p: smin(ell(p, M, (.15, .030, .050)), ell(p, M @ T3(-.17, 0, 0), (.045, .010, .060)), .02), *(lambda c: (c - .24, c + .24))(np.array(tuple(M.translation))), "ice", .009); bx(nm + "e", M @ T3(.10, -.028, .012), (.008, .004, .008), "gun", 0)
def s_g(n=40):
    S.terrain(flat=26, seed=4); paving(-2, 6, 2.6); SA.blocks("rw", -1.9, -4, 4, 0, 4.6, .70, .36, ("wall",), 6, [(-1.1, 1.1, 1.3, 3.1)], gap=.014); bx("wg", T3(-2.0, 0, 2.2), (.02, 1.1, .9), "glass", 0); [bx(f"wb{k}", T3(-1.92, y, 2.2), (.05, .05, .92), "wood", .01) for k, y in enumerate((-1.08, 0, 1.08))]; bx("wb9", T3(-1.92, 0, 2.3), (.04, 1.1, .04), "wood", .01); bx("wb8", T3(-1.80, 0, 1.27), (.16, 1.2, .05), "cream", .01)
    bx("dk", T3(.15, 0, .70), (.42, 1.06, .045), "wood", .015); bx("df", T3(.50, 0, .36), (.035, .98, .32), "wood", .012); [bx(f"dp{j}", T3(.54, -.62 + .62 * j, .37), (.012, .25, .23), "rust", .01) for j in range(3)]; [bx(f"ds{s}", T3(.12, s * .98, .35), (.36, .04, .34), "wood", .01) for s in (1, -1)]
    bx("np", T3(.42, -.52, .785) @ E(0, -18), (.02, .27, .055), "mustard", .008); rod("ph0", (.28, .70, .745), (.28, .70, .80), .12, "gun", .09, 16); rod("ph1", (.28, .58, .87), (.28, .82, .87), .030, "gun", None, 10); [nets(f"ph{s}2", lambda p, s=s: ell(p, T3(.28, .70 + s * .125, .855), (.045, .045, .040)), (.2, .5, .78), (.36, .9, .93), "gun", .010) for s in (1, -1)]
    [bx(f"pp{k}", T3(.18 + .01 * k, -.62 + .02 * k, .755 + .010 * k) @ E(0, 0, 8 * k - 12), (.13, .17, .004), ("paper", "cream")[k % 2], 0) for k in range(4)]; rod("pl", (.30, .12, .745), (.30, .12, .765), .22, "cream", .25, 24); penguin_kit(); fix(); FM = T3(.30, .12, .80) @ E(0, 0, 90); fish3("fs", FM); fo = [o for o in bpy.data.objects if not o.get("keep_")]; bpy.context.view_layer.update(); W_ = [(o, o.matrix_world.copy()) for o in fo]
    for o in fo: o["keep_"] = 1
    def build(p, i):
        g = ss(i, 6, 10); up = ss(i, 13, 18); sw = ss(i, 24, 30); e = penguin(T3(-.32, .10, .28) @ Matrix.Scale(1.16, 4), head=(52 * g * (1 - up) - 34 * up * (1 - sw) - 4 * sw + 6 * math.sin(i * .5) * (i > 30), 0, 18 * math.sin(i * .25) * (1 - g) + 12 * math.sin(i * .3) * sw), lean=14 * g * (1 - up), flap=(16 + 50 * up * abs(math.sin(i * .8)) * (i < 36),) * 2, medal=True)
        for o, B in W_:
            if i < 10: o.matrix_world = B; o.hide_render = False
            else: o.matrix_world = Matrix.Translation(e["bill"] + V((-.02, 0, -.02))) @ E(0, 70 * up, 0) @ E(0, 0, 90 * (1 - up) + 0) @ FM.inverted() @ T3(0, 0, 0) @ B if i < 13 else Matrix.Translation(e["bill"] + V((-.06 * sw, 0, -.10 + .05 * up - .22 * sw))) @ E(0, 84, 90) @ FM.inverted() @ B; o.hide_render = i >= 27
        return dict(a=dict(p=e["head"], plate=V((.5, .12, .78)), name=V((.45, -.52, .80)), top=e["top"]))
    return loop(n, build, CG, a=dict(hz=HZ(CG)))

# h) 펭귄 뒤에서 올려다본 경례
CH = ((4.9, .30, .62), (0, -.06, 1.06), 52)
def s_h(n=40):
    yard(4, 2.4, 40); stones(-7.5, -9, 9, 2.6, 3); penguin_kit(); fix()
    def build(p, i):
        u = ss(i, 4, 11) * (1 - .0); wk = ss(i, 24, 28); q = guard("s", T3(0, -.34, 0) @ E(0, 0, 10), u, head=(12 * ss(i, 0, 5) + 2, 7 * wk, 0), chest=(3, 0, 0))
        b = guard("t", T3(-1.1, .82, 0) @ E(0, 0, -8), ss(i, 12, 19), head=(8, 0, -6)); fl = ss(i, 16, 21); e = penguin(T3(1.55, .30, 0) @ E(0, 0, 196) @ Matrix.Scale(1.0, 4), head=(-22, 6 * math.sin(i * .4), 30 * (ss(i, 22, 26) - ss(i, 34, 38))), flap=(14, 14 + 108 * fl + 8 * math.sin(i * .9) * fl), medal=True); return dict(a=dict(s=q["head"], t=b["head"], p=e["head"]))
    return loop(n, build, CH, a=dict(hz=HZ(CH)))

# i) 두 병사의 판정
CI = ((7.4, 0, 1.45), (0, 0, 1.06), 62)
def s_i(n=36):
    yard(4, 1.7, 50); stones(-6.5, -9, 9, 2.6, 3); flag("fi", -4.6, -3.2, 3.2, 3.7, 3.7, ("red", "cream", "mustard")); penguin_kit(); fix()
    def build(p, i):
        w = TAU * p; a = guard("a", T3(-.25, -.78, 0) @ E(0, 0, 20), 1.0, head=(7, 2 * math.sin(w), 14)); sh = .5 + .5 * math.sin(w * 2); b = guard("b", T3(-.25, .78, 0) @ E(0, 0, -20), None, head=(3, 9 * math.sin(w), -16 + 10 * math.sin(w)), hl=(.20, .36, 1.00 + .09 * sh), hr=(.20, -.36, 1.00 + .09 * sh), el=(-.2, 1, -.8), er=(-.2, -1, -.8), gl=(.3, 1, .4), gr=(.3, -1, .4))
        e = penguin(T3(.55, 0, .02) @ E(0, 0, 10 * math.sin(w)) @ Matrix.Scale(1.15, 4), head=(-12, 6 * math.sin(w * 2), 46 * math.sin(w)), flap=(14 + 8 * sh, 14 + 8 * sh), medal=True); return dict(a=dict(a=a["head"], b=b["head"], p=e["head"]))
    return loop(n, build, CI, a=dict(hz=HZ(CI)))
SHOTS = dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i)
if __name__ == "__main__": main(SHOTS)
