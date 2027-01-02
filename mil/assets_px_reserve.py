"""MD182 예비군복만 입으면 졸리다고? 3D(특정 부대·훈련장이 아닌 개략: 계급·부대 표지·무기·훈련 절차 없음. 옷이 바뀌면 사람이 바뀌는 귀여운 변신극). 앞=+X(카메라 쪽), 화면 오른쪽=+Y.
샷: a 군복 윗옷이 떨어지자 스르르 / b 1 졸음(벤치·참새) / c 2 배고픔(도는 점심) / d 회사에선 척척 → 다시 스르르 / e 같은 흰 가운 두 벌 / f 그림 찾기(집중 얼굴·딴생각) / g 다시 한 실험(아무 일도 없다) / h 가운이 쌓이는 저울 / i 돋보기로 보다가 / j 끝나는 순간 전력 질주 / k 졸린 나와 배고픈 나
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_reserve.py <샷,…> px3/MD182 [장 번호,…]"""
from assets_px_habit import *
from assets_px_ghost import cap_kit, mix
from px_reserve_mat import RM
S.M.update({k: c for k, (c, _) in RM.items()})
WORK = dict(top="suit", bot="suit", boot="wood", sole="gun", hat="hair", nape=-.12, cargo=False, face="none")       # 평소의 나
ARMY = dict(top="uni", bot="uni2", boot="boot", hat="hair", nape=-.12, face="none")                                  # 예비군복의 나
NOON = dict(sun=(.72, .85, .95), amb=.24, pow=3.2); LATE = dict(sun=(.80, 1.0, .36), amb=.20, pow=3.5); LAB = dict(sun=(.75, -.80, .85), amb=.25, pow=3.1)
mf = lambda a, b, u: {**mixf(a, b, u)}
# ---------------- 옷 ----------------
def body_(l, g): return smin(cone(l, A_(0, .045, .01), A_(0, -.045, .01), .150 + g, .150 + g), cone(l, A_(0, .06, .175), A_(0, -.06, .175), .122 + g, .122 + g), .08)
def patch(nm, q, c, f, g, res=.008):
    """몸통 앞면에 붙는 천: f(l) < 0 인 자리만. l=몸통 좌표"""
    B_ = q["Mc"] @ SC_(q["U"]); o = np.array(tuple(B_ @ V((.10, 0, .12)))); nets(nm, lambda p: np.maximum(np.maximum(body_(loc(p, B_), g), f(loc(p, B_))), .01 - loc(p, B_)[..., 0]), o - .30, o + .30, c, res)
def tie(q, nm="t"):
    patch(nm + "s", q, "coat", lambda l: np.abs(l[..., 1]) - .30 * (l[..., 2] - .02), .012); patch(nm + "r", q, "red", lambda l: np.maximum(np.abs(l[..., 1]) - np.where(l[..., 2] > .225, .026, .012 + .10 * (.235 - l[..., 2])), .035 + np.abs(l[..., 1]) * .8 - l[..., 2]), .024, .007)
def tee(q, nm="o"): patch(nm + "w", q, "cream", lambda l: np.abs(l[..., 1] - .010) - .040 - .06 * np.abs(l[..., 2] - .06), .014)   # 단추를 다 채우지 않은 앞섶
def work(nm, k, M, **w): q = person(nm, k, {**WORK, **w}, (), M); tie(q, nm); return q
def army(nm, k, M, tilt=14, cap=True, **w):
    q = person(nm, k, {**ARMY, **w}, (), M); tee(q, nm); cap and put("fcap", q["Mh"] @ SC_(q["U"]) @ T3(-.012, 0, .035) @ E(tilt, -17, 6)); return q
def jacket_kit():
    """떨어지는 군복 윗옷: 소매를 활짝 편 빈 옷(원점 = 옷 가운데)"""
    def g():
        q = person("jk", pose(hl=(.10, .95, 1.50), hr=(.10, -.95, 1.50), el=(0, .3, -1), er=(0, -.3, -1)), {**ARMY}, (), I4 @ T3(0, 0, -.62), cut=("legs", "boot0", "boot1", "hand0", "hand1", "head")); tee(q, "jk")
    group("jk", g)
I4 = Matrix.Identity(4)
def melt(u, i=0):
    """꼿꼿(0) → 흐물(1) 자세"""
    s = math.sin(i * .34) * u; l = lambda a, b: mix(a, b, u)
    return pose(hip=l((0, 0, 0), (-7, 5, -4)), chest=l((-5, 0, 0), (19, -7 + 2 * s, 5)), head=l((-5, 0, 0), (13, 15 + 4 * s, -6)), hl=l((.06, .29, .84), (.20, .24, .70)), hr=l((.06, -.29, .84), (.16, -.34, .70)), el=l((-.2, 1, 0), (-.5, .6, -.4)), er=l((-.2, -1, 0), (-.5, -.6, -.4)), fl=l((0, .10, .09), (.13, .17, .09)), fr=(0, -.11, .09), kl=(1, .2, 0))
# ---------------- 배경 ----------------
def leafy(x, y, h, seed, c=("leaf", "leaf2", "nlf2")):
    """가로수: 줄기·가지·잎 뭉치"""
    rn = random.Random(seed); rod(f"lt{seed}", (x, y, 0), (x, y, h * .55), .055 * h * .6, "wood", .03 * h * .6, 10)
    for k in range(6):
        a = k * 2.4 + rn.random(); r = h * .16 * (k > 0); o = A_(x + r * math.cos(a), y + r * math.sin(a), h * (.66 + .09 * (k % 3))); R_ = h * rn.uniform(.15, .20); nets(f"lv{seed}{k}", lambda p, o=o, R_=R_: np.linalg.norm(p - o, axis=-1) - R_ + .42 * R_ * (vn(p / (.20 * h * .5)) - .5) + .18 * R_ * (vn(p / (.07 * h * .5)) - .5), o - R_ * 1.35, o + R_ * 1.35, c[k % 3], .045)
def plaza(bw=True, trees=True, seed=2, front=0):
    """회사 앞 볕 좋은 길: 보도블록·유리 건물·가로수·화단"""
    rn = random.Random(seed)
    for a in range(-front, 18):
        for b in range(15): bx(f"pv{a}_{b}", T3(3.6 - .62 * a, -4.34 + .62 * b + .31 * (a % 2), -.03 + rn.uniform(-.004, .004)), (.302, .302, .03), ("pave", "pave", "wall", "pave", "cream")[rn.randrange(5)], .012)
    bx("gd", T3(-40, 0, -.09), (60, 60, .03), "asph", 0)
    if bw:
        for k, (y, w, h, c) in enumerate(((-3.9, 1.7, 7.5, "wall"), (-.2, 1.75, 9.0, "suit"), (3.6, 1.75, 6.6, "brickw"))):
            bx(f"bb{k}", T3(-8.4, y, h / 2), (1.2, w, h / 2), c, .02)
            for a in range(int(h / .95)):
                for b in range(4): bx(f"bw{k}{a}{b}", T3(-7.18, y - w + w * (b + .5) / 2, .75 + .95 * a), (.03, w * .20, .33), "winl" if (a * 7 + b * 3 + k) % 5 == 0 else "sky_", .01); bx(f"bs{k}{a}{b}", T3(-7.13, y - w + w * (b + .5) / 2, .38 + .95 * a), (.06, w * .22, .025), "cream", 0)
    if trees: [leafy(x, y, h, 30 + k) for k, (x, y, h) in enumerate(((-4.6, -2.5, 3.9), (-5.2, 2.6, 4.3)))]
    for s in (-1, 1): bx(f"pl{s}", T3(-3.1, s * 2.55, .17), (.34, 1.0, .17), "brickw", .02); bx(f"pm{s}", T3(-3.1, s * 2.55, .345), (.38, 1.04, .025), "cream", .01); LD.tufts(f"pt{s}", [(-3.1 + rn.uniform(-.26, .26), s * 2.55 + rn.uniform(-.9, .9), .35) for _ in range(46)], .24, "leaf2", 8, 5 + s); [nets(f"pf{s}{k}", lambda p, o=A_(-3.0 + rn.uniform(-.2, .2), s * 2.55 + rn.uniform(-.85, .85), .58): np.linalg.norm(p - o, axis=-1) - .050, (-3.5, s * 2.55 - 1.1, .4), (-2.6, s * 2.55 + 1.1, .75), ("red", "mustard", "gorp")[k % 3], .016) for k in range(7)]
def bench(y=0.0, w=.80, nm="bn"):
    for k in range(3): bx(f"{nm}s{k}", T3(-.12 + .17 * k, y, .385), (.070, w, .022), "wood", .012)
    for k in range(2): bx(f"{nm}b{k}", T3(-.33, y, .62 + .17 * k) @ E(0, -9, 0), (.022, w, .062), "wood", .012)
    for s in (-1, 1): [rod(f"{nm}l{s}{k}", (x, y + s * (w - .12), 0), (x, y + s * (w - .12), .37), .026, "gun", None, 8) for k, x in enumerate((-.22, .20))]; rod(f"{nm}k{s}", (-.24, y + s * (w - .12), .34), (-.37, y + s * (w - .12), .86), .022, "gun", None, 8); bx(f"{nm}a{s}", T3(.0, y + s * (w - .04), .58), (.26, .030, .018), "gun", .01)
def sparrow_kit():
    """참새: 바닥 z 0, 몸길이 약 .2, 앞=+X"""
    def g():
        nets("sb", lambda p: smin(ell(p, T3(0, 0, .075), (.085, .062, .062)), ell(p, T3(.055, 0, .135), (.050, .050, .046)), .03) - .004 * vn(p / .02), (-.12, -.09, 0), (.13, .09, .21), "sprw", .008); nets("sc", lambda p: np.maximum(ell(p, T3(.022, 0, .062), (.078, .056, .056)), .03 - p[..., 0]), (0, -.08, 0), (.12, .08, .13), "cream", .007); nets("sk", lambda p: np.maximum(ell(p, T3(.055, 0, .139), (.053, .053, .049)), .150 - p[..., 2]), (-.02, -.08, .13), (.13, .08, .21), "gun", .007)
        rod("bk", (.098, 0, .135), (.130, 0, .128), .012, "mustard", .002, 8); bx("tl", T3(-.115, 0, .085) @ E(0, 16, 0), (.050, .024, .007), "gun", .004)
        for s in (-1, 1): nets(f"ey{s}", lambda p, s=s: np.linalg.norm(p - A_(.088, s * .034, .146), axis=-1) - .010, (.06, s * .034 - .03, .12), (.12, s * .034 + .03, .17), "eye", .004); nets(f"wg{s}", lambda p, s=s: ell(p, T3(-.02, s * .056, .080) @ E(0, 10, 0), (.070, .014, .036)), (-.12, s * .056 - .04, .02), (.08, s * .056 + .04, .14), "wood", .006); rod(f"fg{s}", (.01, s * .024, .0), (.0, s * .022, .03), .006, "mustard", None, 5)
    group("sp", g)
# ---------------- 음식 ----------------
def food_kit():
    def tri(): mesh("t", [(x, y, z) for x in (-.055, .055) for y, z in ((-.15, -.11), (.15, -.11), (0, .15))], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], "coat"); bx("n", T3(0, 0, -.065), (.060, .055, .050), "gim", .004); nets("r", lambda p: np.linalg.norm(p - A_(.055, 0, .045), axis=-1) - .022, (.02, -.04, .01), (.09, .04, .08), "slaw2", .007)
    def roll():
        for k in range(3): x = -.12 + .115 * k; rod(f"g{k}", (x, 0, 0), (x + .095, 0, 0), .090, "gim", None, 22); rod(f"r{k}", (x + .004, 0, 0), (x + .101, 0, 0), .080, "coat", None, 22); [rod(f"f{k}{j}", (x + .01, .038 * math.cos(a), .038 * math.sin(a)), (x + .107, .038 * math.cos(a), .038 * math.sin(a)), .024, c, None, 10) for j, (a, c) in enumerate(((.3, "slaw2"), (2.4, "leaf2"), (4.4, "chz")))]
    def bowl():
        rod("b", (0, 0, -.10), (0, 0, .03), .085, "red", .165, 28); rod("b2", (0, 0, .03), (0, 0, .045), .170, "cream", .170, 28); rod("s", (0, 0, .03), (0, 0, .050), .150, "gravy", None, 26); [tube(f"n{k}", [(.11 * math.cos(a) * (1 - .1 * k), .11 * math.sin(a) * (1 - .1 * k), .055 + .012 * math.sin(a * 3 + k)) for a in (TAU * j / 22 for j in range(23))], [.013] * 23, "chz", 6) for k in range(5)]
        nets("e", lambda p: ell(p, T3(.03, .05, .072), (.050, .050, .026)), (-.05, -.03, .03), (.1, .12, .12), "coat", .008); nets("y", lambda p: ell(p, T3(.032, .05, .092), (.026, .026, .016)), (-.02, 0, .06), (.08, .1, .12), "slaw2", .006); bx("gg", T3(-.06, -.07, .11) @ E(12, 0, 30), (.05, .006, .075), "gim", .002); [rod(f"c{s}", (.0, -.12 + .03 * s, .12), (.02, .28, .20 + .02 * s), .008, "wood", .006, 6) for s in (0, 1)]
    def leg(): nets("l", lambda p: smin(ell(p, T3(0, 0, .03), (.088, .100, .115)), cone(p, A_(0, 0, -.05), A_(0, 0, -.13), .05, .030), .05) - .022 * vn(p / .022), (-.13, -.14, -.18), (.13, .14, .19), "gor", .009); rod("b", (0, 0, -.12), (0, 0, -.21), .020, "cream", None, 10); nets("k", lambda p: np.minimum(np.linalg.norm(p - A_(0, .018, -.215), axis=-1), np.linalg.norm(p - A_(0, -.018, -.215), axis=-1)) - .024, (-.04, -.06, -.26), (.04, .06, -.18), "cream", .007)
    for n, f in (("tri", tri), ("roll", roll), ("bowl", bowl), ("leg", leg)): group(n, f)
FOOD = ("tri", "bowl", "roll", "leg")
def kit(): cap_kit(); jacket_kit()

# a) 옷만 갈아입었는데
CA, CA1 = ((5.7, -.80, 1.16), (0, .02, 1.32), 62), ((4.5, .35, 1.0), (.05, .02, 1.22), 62)
def drop_(i, h0=.66, n=3, base=.72, sway=1):
    """윗옷이 머리 위에서 내려온다. i<n 동안만 보인다"""
    u = max(0, i / n); return T3(.02, .0, base + h0 * (1 - u * u)) @ E(5 * math.sin(i * 1.7) * sway, 0, 0)
def s_a(n=40):
    plaza(); kit(); fix(); HIT = 3
    def build(p, i):
        out = {}
        if i < HIT:
            M = T3(0, 0, 0); q = work("m", pose(chest=(-7, 0, 0), head=(-6, 0, 0), hl=(.16, .30, .98), hr=(.02, -.29, .84), el=(-.2, 1, .1), er=(-.3, -1, 0)), M); face(q, "smug", nm="f", look=(0, .004)); put("jk", drop_(i, .30, 3.4, 1.28) @ SC_(1.06)); g = q["hl"]; bx("bag", Matrix.Translation(g + V((.02, .04, -.24))), (.055, .20, .145), "wood", .02); tube("bh", [g + V((.02, -.05, -.09)), g + V((.02, -.03, -.02)), g + V((.02, .10, -.02)), g + V((.02, .13, -.09))], [.014] * 4, "gun", 6)
        else:
            t = i - HIT; sq = math.exp(-t / 2.2) * math.cos(t * 1.15); u = ss(t, 2, 13); ya = math.sin(math.pi * max(0, min(1, (t - 19) / 11)))
            M = T3(0, 0, 0) @ Matrix.Diagonal((1 + .07 * sq, 1 + .07 * sq, 1 - .12 * sq, 1)); k = melt(u, i); k["head"] = mix(k["head"], (-12, 6, 0), ya); k["chest"] = mix(k["chest"], (4, -4, 0), ya)
            q = army("m", k, M, tilt=14 * u + 3); f = mf("smug", "sleepy", ss(t, 1, 10)) if t < 24 else mf("sleepy", "sleepy", 0); nod = .5 + .5 * math.sin(i * .5)
            if ya > .35: f.update(mouth="O")
            if t > 30 or 13 < t < 17: lid = .78 + .18 * nod; f["eL"] = (1.0, min(.93, lid), 0, 0, -.014, .020); f["eR"] = (1.0, min(.93, lid - .05), 0, 0, -.014, .020)
            face(q, nm="f", **f)
        out["head"] = q["head"]; out["sh"] = q["chest"]; return dict(a=out, cam=mixc(CA, CA1, ss(i, 3, 34)))
    return loop(n, build, CA, a=dict(hz=HZ(CA)), **NOON)

# b) 1 졸음: 볕 드는 벤치. 머리가 떨어질 때마다 참새가 는다
CB, CB1 = ((4.0, 1.65, 1.16), (.05, .02, 1.30), 60), ((3.5, .95, .98), (.05, .03, 1.45), 60)
SIT = dict(pel=(-.02, 0, .50), fl=(.44, .13, .09), fr=(.46, -.15, .09), kl=(1, .2, .6), kr=(1, -.2, .6))
def s_b(n=35):
    plaza(seed=5); bench(w=.95); kit(); sparrow_kit(); fix()
    def build(p, i):
        c = (i % 12) / 12; dn = ss(c, .0, .62) * (1 - ss(c, .72, .86)); dp = .55 + .22 * (i // 12); hd = (26 * dn * dp + 2, 13 * dn * dp, 0); M = T3(0, 0, 0)
        q = army("m", pose(**SIT, hip=(-6, 0, 0), chest=(8 + 6 * dn, 3 * dn, 0), head=hd, hl=(.34, .10, .70), hr=(.34, -.12, .70), el=(0, 1, -.3), er=(0, -1, -.3)), M, tilt=10, anchor="pel"); up = (i % 12) in (9, 10) and i < 30
        if up: face(q, "sleepy", nm="f", look=(0, .004))
        else: face(q, "sleep", nm="f", mouth="o" if dn > .4 else "wob")
        H_ = q["Mh"] @ SC_(q["U"]); pts = [(-.02, .0, .285, 0, 2), (-.03, .145, .245, 24, 12), (-.03, -.145, .245, -24, 22)]
        for j, (x, y, z, r, t0) in enumerate(pts):
            if i < t0 - 5: continue
            u = min(1, max(0, (i - t0 + 5) / 5)); P_ = H_ @ V((x, y, z)); hp = .05 * abs(math.sin(i * .9 + j)) * (u >= 1) * ((i + 4 * j) % 9 < 3); put("sp", Matrix.Translation(P_ + V((.0, (1 - u) * (.9 if j != 2 else -.9), (1 - u) * .55 + hp))) @ E(0, 0, 25 * math.sin(i * .35 + j * 2) + (-90 if u < 1 and j != 2 else 90 if u < 1 else 0)) @ SC_(1.15))
        for j, (x, y) in enumerate(((.30, .70), (-.33, -.62))): put("sp", T3(x if j else .05, y, .405 if not j else .90) @ E(0, 0, 30 * math.sin(i * .3 + j) - 50 * j) @ SC_(1.1))
        return dict(a=dict(head=q["head"], top=H_ @ V((0, 0, .5))), cam=mixc(CB, CB1, ss(i, 0, 32)))
    return loop(n, build, CB, a=dict(hz=HZ(CB)), **{**NOON, "sun": (.62, .95, .70)})

# c) 2 배고픔: 아침 9시, 머리 둘레를 도는 점심
CC, CC1 = ((4.0, -.35, 1.75), (0, .0, 1.36), 60), ((3.35, .25, 1.45), (0, .0, 1.36), 60)
def clock_(x, y, z, r=.34, hm=(9, 0)):
    rod("ck", (x, y, z), (x + .06, y, z), r, "wood", None, 30); rod("cf", (x + .055, y, z), (x + .075, y, z), r * .87, "coat", None, 30)
    for k in range(12): a = TAU * k / 12; bx(f"cm{k}", T3(x + .080, y + r * .72 * math.sin(a), z + r * .72 * math.cos(a)) @ E(-math.degrees(a), 0, 0), (.005, .010, .035 if k % 3 == 0 else .018), "gun", 0)
    for a, l, w in (((hm[0] + hm[1] / 60) * 30, .46, .020), (hm[1] * 6, .66, .013)): M = T3(x + .088, y, z) @ E(-a, 0, 0); bx(f"ch{l}", M @ T3(0, 0, r * l / 2), (.006, w, r * l / 2), "red" if l > .5 else "gun", .002)
def s_c(n=36):
    SA.blocks("wl", -1.75, -3.2, 3.2, 1.0, 4.4, .44, .22, ("brickw", "brickw", "rust"), 6, [], gap=.010, back="wall"); bx("wd", T3(-1.68, 0, .5), (.06, 3.3, .5), "teal", .01); bx("we", T3(-1.62, 0, 1.0), (.07, 3.3, .035), "cream", .01); [bx(f"wf{k}", T3(-1.6, -3 + .42 * k, .5), (.012, .015, .46), "cream", 0) for k in range(15)]; clock_(-1.68, .92, 2.12, .40); bx("fl", T3(0, 0, -.03), (4, 4, .03), "wood", 0)
    kit(); food_kit(); gobo((.72, .85, .62), (-.3, .1, 1.35), .85); fix()
    def build(p, i):
        g = max(0, 1 - (i % 9) / 4); M = T3(0, .0, 0); ang = lambda j: TAU * (i / 30 + j / 4); near = max(range(4), key=lambda j: math.cos(ang(j))); nj = ang(near); sd = math.sin(nj)
        q = army("m", pose(chest=(6 - 8 * g, 0, 0), head=(-7 - 3 * g, 5 * math.sin(i * .42), 16 * sd), hl=(.24, .12, .86 + .03 * g), hr=(.24, -.12, .86 + .03 * g), el=(0, 1, -.3), er=(0, -1, -.3)), M, tilt=6); w = 1.16 + .10 * g; face(q, nm="f", eL=(w, 0, .06, .026 * sd, .004, .030), eR=(w, 0, .06, .026 * sd, .004, .030), brow=((-.42, .034), (-.42, .034)), mouth="O" if math.cos(nj) > .86 else "smile")
        h = q["head"]; H_ = q["Mh"] @ SC_(q["U"]); nets("dr", lambda p_: smin(np.linalg.norm(p_ - dd, axis=-1) - .016, cone(p_, dd, dd + A_(-.006, 0, .05), .012, .004), .01), dd - .05, dd + .08, "sky_", .006) if (dd := np.array(tuple(H_ @ V((.222, .060, -.165 - .05 * ((i % 9) / 9)))))) is not None else None
        for j in range(4): a = ang(j); put(FOOD[j], Matrix.Translation(h + V((.66 * math.cos(a) + .02, .70 * math.sin(a), -.02 + .17 * math.sin(a * 2 + i * .1) + (.42 if math.cos(a) > .2 else .24)))) @ E(7 * math.sin(i * .5 + j), 10, 28 * math.sin(a)) @ SC_(1.02 if j != 1 else 1.0))
        return dict(a=dict(head=h, bel=q["pel"] + V((.2, 0, .08)), clk=V((-1.6, .92, 2.12))), cam=mixc(CC, CC1, ss(i, 0, 33)))
    return loop(n, build, CC, sun=(.72, .85, .62), amb=.20, pow=3.3)

# d) 회사에선 척척 → 윗옷이 또 내려앉는다(아래에서 올려다본다)
CD, CD1 = ((4.9, -1.15, .48), (-.05, .10, 1.22), 60), ((4.3, .30, .62), (.0, .02, 1.20), 60)
def office():
    bx("fl", T3(0, 0, -.03), (5, 5, .03), "blanket", 0); [bx(f"fq{a}{b}", T3(-2 + .9 * a, -3.6 + .9 * b, .002), (.44, .44, .004), ("teal", "blanket")[(a + b) % 2], 0) for a in range(6) for b in range(9)]
    for k in range(6): y = -3.0 + 1.2 * k; bx(f"wv{k}", T3(-2.3, y, 1.9), (.07, .05, 1.9), "coat", .01)
    bx("wl", T3(-2.34, 0, .35), (.06, 3.2, .35), "coat", .01); bx("wt", T3(-2.34, 0, 3.7), (.10, 3.2, .16), "coat", .01); bx("wm", T3(-2.30, 0, 2.1), (.05, 3.2, .030), "coat", .005)
    for k in range(9): y = -3.4 + .85 * k; h = 1.0 + (k * 37 % 11) * .17; bx(f"ct{k}", T3(-5.4 - .5 * (k % 2), y * 1.4, h / 2 + .2), (.5, .52, h / 2), ("sky_", "wall", "suit")[k % 3], .01); [bx(f"cw{k}{a}{b}", T3(-4.88 - .5 * (k % 2), y * 1.4 - .3 + .3 * b, .5 + .30 * a), (.02, .08, .07), "winl", 0) for a in range(int(h / .32)) for b in range(3)]
    bx("bd", T3(-1.25, .78, 1.55), (.030, .66, .50), "coat", .01); [bx(f"be{z}", T3(-1.22, .78, 1.55 + z * .50), (.04, .70, .03), "gun", .008) for z in (-1, 1)]; [bx(f"bf{s}", T3(-1.22, .78 + s * .68, 1.55), (.04, .03, .52), "gun", .008) for s in (-1, 1)]; [rod(f"bl{s}", (-1.25, .78 + s * .5, 0), (-1.25, .78 + s * .5, 1.05), .026, "steel", None, 8) for s in (-1, 1)]
    for k, h in enumerate((.14, .24, .36, .52, .70)): bx(f"br{k}", T3(-1.20, .30 + .235 * k, 1.12 + h / 2), (.016, .075, h / 2), ("sky_", "teal", "leaf2", "mustard", "red")[k], .006)
    tube("ar", [(-1.17, .26, 1.34), (-1.17, .62, 1.50), (-1.17, .88, 1.62), (-1.17, 1.20, 1.96)], [.014] * 4, "red", 8); plant(-1.5, -1.45, 1.5)
def s_d(n=43):
    office(); kit(); gobo((.75, .80, .55), (-.3, .2, 1.3), 1.1); fix(); DR, HIT = 22, 26
    def build(p, i):
        M = T3(.0, -.16, 0) @ E(0, 0, 10)
        if i < HIT:
            w = math.sin(i * .75); q = work("m", pose(chest=(-7, 0, 8), head=(-7, 3 * w, 3), hl=(.10, .62, 1.30 + .09 * w), el=(0, .6, -1), gl=(0, .8, .6), hr=(.34, -.26, 1.08 + .06 * math.cos(i * .75)), er=(0, -1, -.3), gr=(1, 0, .4), fl=(.06, .16, .09), fr=(-.02, -.16, .09)), M); face(q, nm="f", **LK({**FACES["smug"], "mouth": "smile"} if i < DR else {**FACES["shock"], "mouth": "o"}, .014 if i < DR else 0, .0 if i < DR else .030)); d = (V((-1.1, 1.05 + .08 * w, 1.70 + .1 * w)) - q["hl"]).normalized(); rod("pt", q["hl"] - d * .06, q["hl"] + d * .52, .013, "gun", .008, 8)
            if i >= DR - 2: put("jk", M @ drop_(i - DR + 2, 1.5, HIT - DR + 2.4, 1.28) @ SC_(1.06))
        else:
            t = i - HIT; sq = math.exp(-t / 2.2) * math.cos(t * 1.15); u = ss(t, 1, 9); k = melt(u, i); k["hl"] = mix((.20, .40, 1.1), (.18, .30, .70), u); q = army("m", k, M @ Matrix.Diagonal((1 + .07 * sq, 1 + .07 * sq, 1 - .12 * sq, 1)), tilt=15 * u + 3); face(q, nm="f", **(mf("shock", "sleepy", ss(t, 1, 7)) if t < 12 else mf("sleepy", "sleepy", 0)))
            v = min(1, t / 7); z = max(.03, 1.25 - 2.2 * (t / 12) ** 2); rod("pt", V((.55 + .1 * v, .60, z)) + (E(160 * v, 0, 40) @ V((0, 0, .28))) * (1 if z > .05 else 1) * 1.0, V((.55 + .1 * v, .60, z)) - (E(160 * v, 0, 40) @ V((0, 0, .28))), .013, "gun", .008, 8) if t < 6 else rod("pt", (.66, .36, .03), (.60, .88, .03), .013, "gun", .008, 8)
        return dict(a=dict(head=q["head"], sh=q["chest"], bar=V((-1.1, 1.24, 1.8))), cam=mixc(CD, CD1, ss(i, 8, 38)))
    return loop(n, build, CD, a=dict(hz=HZ(CD)), sun=(.75, .80, .55), amb=.22, pow=3.3)

# e) 같은 흰 가운 두 벌(2012)
def gown(q, nm="g"):
    """무릎까지 오는 흰 가운: 몸통은 top 색, 여기서는 자락·깃·주머니"""
    B_ = q["Mc"] @ SC_(q["U"]); z0 = .20 * q["U"]; c = np.array(tuple(B_ @ V((0, 0, -.16))))
    nets(nm + "k", lambda p: (lambda l: np.maximum(np.maximum(np.hypot(l[..., 0] * 1.05, l[..., 1]) - .170 - .10 * np.clip(-l[..., 2], 0, .5) - .010 * np.sin(np.arctan2(l[..., 1], l[..., 0]) * 9), np.abs(l[..., 2] + .155) - .135), -np.maximum(.06 - l[..., 0], np.abs(l[..., 1]) - .02 - .18 * np.clip(-.05 - l[..., 2], 0, 1))))(loc(p, B_)), c - .36, c + .36, "coat", .011)
    for s in (1, -1): patch(f"{nm}l{s}", q, "coat", lambda l, s=s: np.maximum(np.abs(s * l[..., 1] - .030 - .22 * (l[..., 2] - .12)) - .020, .11 - l[..., 2]), .026); patch(f"{nm}p{s}", q, "coat", lambda l, s=s: np.maximum(np.abs(l[..., 1] - s * .080) - .034, np.abs(l[..., 2] - .005) - .034), .024)
    patch(nm + "i", q, "sky_", lambda l: np.abs(l[..., 1]) - .30 * (l[..., 2] - .08), .014)
LA = dict(top="coat", bot="denim", boot="boot", hat="hair", nape=-.12, cargo=False, face="none"); LB = {**LA, "bot": "khaki", "boot": "wood", "hair": "gor"}
CE_, CE1 = ((6.9, .55, 2.20), (0, .0, 1.16), 62), ((5.6, -.10, 1.65), (0, .0, 1.19), 62)
def lab(seed=3, shelf=True):
    SA.blocks("lw", -1.55, -3.4, 3.4, .0, 4.2, .46, .46, ("tile",), 6, [], gap=.012, back="wall"); [bx(f"fl{a}{b}", T3(-1.2 + .8 * a, -3.6 + .8 * b, -.03), (.39, .39, .03), ("tile", "sky_")[(a + b) % 2], .004) for a in range(8) for b in range(10)]
    if shelf:
        for z in (2.02, 2.62): bx(f"sh{z}", T3(-1.30, 0, z), (.22, 2.2, .030), "wood", .01)
        rn = random.Random(seed); y = -2.0
        while y < 2.0:
            c = rn.choice(("sky_", "leaf2", "mustard", "red", "teal")); h = rn.uniform(.16, .30)
            for z in (2.05, 2.65): hh = h if z < 2.3 else .40 - h * .6; rod(f"bt{y:.2f}{z}", (-1.26, y, z), (-1.26, y, z + hh), .075, c if z < 2.3 else "glass", .060, 14); rod(f"bn{y:.2f}{z}", (-1.26, y, z + hh), (-1.26, y, z + hh + .08), .030, "cream", None, 10)
            y += rn.uniform(.24, .40)
def coat_kit():
    def g(): q = person("ck", pose(hl=(.10, .95, 1.50), hr=(.10, -.95, 1.50), el=(0, .3, -1), er=(0, -.3, -1)), {**LA}, (), T3(0, 0, -.62), cut=("legs", "boot0", "boot1", "hand0", "hand1", "head")); gown(q, "ck")
    group("wc", g)
def s_e(n=36):
    lab(); coat_kit(); gobo((.75, -.80, .85), (0, 0, 1.3), 1.25); fix(); HIT = 5
    def brush(h): d = V((.15, .1, 1)).normalized(); rod("b0", h - d * .12, h + d * .22, .016, "wood", None, 8); rod("b1", h + d * .22, h + d * .27, .022, "steel", None, 10); nets("b2", lambda p: smin(ell(p, Matrix.Translation(h + d * .32), (.028, .028, .07)), np.linalg.norm(p - np.array(tuple(h + d * .30)), axis=-1) - .026, .02), np.array(tuple(h + d * .32)) - .1, np.array(tuple(h + d * .32)) + .1, "red", .008)
    def build(p, i):
        out = {}
        for j, (y, w, r) in enumerate(((-.60, LA, 5), (.60, LB, -5))):
            t = i - HIT - 2 * j; M = T3(0, y, 0) @ E(0, 0, r); sq = math.exp(-t / 2.2) * math.cos(t * 1.15) if t >= 0 else 0; v = ss(t, 8, 14); sw = math.sin(i * .5 + j)
            k = pose(chest=(-3, 0, 0), head=(-4 + 8 * ss(t, 3, 6) * (1 - v), 5 * sw * v, 0), hr=mix((.05, -.28, .84), (.34, -.20, 1.14 + .03 * sw), v) if not j else (.05, -.28, .84), hl=mix((.05, .28, .84), (.34, .22, 1.14 + .03 * sw), v) if j else (.05, .28, .84), er=(0, -1, -.3), el=(0, 1, -.3)); q = person(f"p{j}", k, {**w, "top": "coat" if t >= 0 else ("teal", "mustard")[j]}, (), M @ Matrix.Diagonal((1 + .06 * sq, 1 + .06 * sq, 1 - .10 * sq, 1)))
            if t >= 0: gown(q, f"g{j}")
            else: put("wc", M @ drop_(i, 1.0, HIT + 2 * j + .4, 1.28) @ SC_(1.06))
            face(q, nm=f"f{j}", **(LK({**FACES["shock"], "mouth": "o"}, 0, .030) if t < 2 else LK({**FACES["shock"], "mouth": "o"}, 0, -.030) if t < 8 else LK({**FACES["smug"], "mouth": "smile"}, 0, 0) if not j else LK(JOY, 0, 0))); out[f"h{j}"] = q["head"]; out[f"c{j}"] = q["chest"] + V((.1, 0, -.05))
            if v > .3 and not j:
                tube("st", [q["Mh"] @ V((.10, s * .19, -.20)) for s in (-1,)] + [q["Mc"] @ V((.19, -.10, .12)), q["Mc"] @ V((.20, 0, .03)), q["Mc"] @ V((.19, .10, .12))] + [q["Mh"] @ V((.10, .19, -.20))], [.016] * 5, "suit", 8); rod("sd", q["Mc"] @ V((.19, 0, .01)), q["Mc"] @ V((.22, 0, .0)), .040, "steel", None, 16)
            if v > .3 and j: brush(q["hl"])
        return dict(a=out, cam=mixc(CE_, CE1, ss(i, 3, 34)))
    return loop(n, build, CE_, **LAB)

# f) 두 그림에서 다른 곳 찾기: 앞은 집중 얼굴, 뒤는 딴생각
CF, CF1 = ((4.7, -.95, 1.35), (.0, .03, 1.16), 60), ((3.9, -.35, 1.25), (.0, -.06, 1.20), 60)
def card_(M, k):
    """같은 듯 다른 그림 카드: 집·나무·해(특정 시험지 아님)"""
    bx(f"kc{k}", M, (.010, .23, .17), "coat", .008); bx(f"ks{k}", M @ T3(.011, 0, .045), (.003, .205, .10), "sky_", 0); bx(f"kg{k}", M @ T3(.011, 0, -.105), (.003, .205, .045), "leaf2", 0); bx(f"kh{k}", M @ T3(.015, -.05, -.035), (.005, .062, .050), "cream", 0); mesh(f"kr{k}", [M @ V(v) for v in ((.022, -.13, .014), (.022, .03, .014), (.022, -.05, .078))], [(0, 1, 2), (2, 1, 0)], "red"); bx(f"kd{k}", M @ T3(.021, -.05, -.058), (.004, .016, .026), "wood", 0); rod(f"kt{k}", M @ V((.018, .12, -.09)), M @ V((.018, .12, -.02)), .010, "wood", None, 6); nets(f"kl{k}", lambda p: ell(p, M @ T3(.018, .12, .010), (.012, .045, .045)), np.array(tuple(M @ V((.018, .12, .01)))) - .08, np.array(tuple(M @ V((.018, .12, .01)))) + .08, "leaf" if not k else "gor", .008)
    if k != 1: nets(f"ku{k}", lambda p: ell(p, M @ T3(.016, -.15, .105), (.010, .026, .026)), np.array(tuple(M @ V((.016, -.15, .105)))) - .05, np.array(tuple(M @ V((.016, -.15, .105)))) + .05, "chz", .006)
def s_f(n=43):
    lab(5); bx("tb", T3(.62, 0, .50), (.46, 1.9, .035), "wood", .012); bx("tf", T3(1.02, 0, .25), (.03, 1.9, .24), "teal", .01); gobo((.75, -.80, .85), (.1, 0, 1.2), 1.15); fix()
    for s, y in enumerate((-.33, .52)): [card_(T3(.82, y + d, .68) @ E(0, 20, 0) @ SC_(.82), 2 * s + (d > 0)) for d in (-.20, .20)]
    for o in list(bpy.data.objects): o["keep_"] = 1
    def build(p, i):
        out = {}; lk = (-1, 1, -1, 1, 1, 1)[min(5, i // 7)]; got = ss(i, 30, 32)
        M = T3(.10, -.33, .04); k = pose(chest=(15 - 10 * got, 0, 0), head=(-3 - 6 * got, 0, 9 * lk * (1 - got)), hl=(.50, .24, .66), hr=(.46, -.20, .66), el=(0, 1, -.2), er=(0, -1, -.2)); k = reach(k, M, hr=M @ (V((.42, -.26, 1.50)) if got > .5 else V((.60, .17 * lk - .06, .84)))); q = person("a", k, LA, (), M, cut=("legs", "boot0", "boot1")); gown(q, "ga"); face(q, nm="fa", **(LK(FACES["glare"], .026 * lk, -.030) if i < 30 else LK({**JOY, "mouth": "O"}, 0, 0))); out["ha"] = q["head"]; out["hr"] = q["hr"]
        if got <= .5: h = q["hr"]; rod("mg", h, h + V((.06, .02, .13)), .014, "wood", None, 8); c = h + V((.09, .03, .21)); tube("mr", [c + V((0, .085 * math.cos(a), .085 * math.sin(a))) for a in (TAU * j / 24 for j in range(25))], [.013] * 25, "steel", 6)
        M = T3(-.45, .55, .04); w = math.sin(i * .30); q = person("b", reach(pose(chest=(4, 6, 0), head=(-15, 14 + 3 * w, -10), el=(0, 1, -.3), er=(0, -1, -.5)), M, hl=M @ V((.24, .24, 1.06)), hr=M @ V((.42, -.16, .58))), LB, (), M, cut=("legs", "boot0", "boot1")); gown(q, "gb"); face(q, "sleepy", nm="fb", look=(.014 * w, .030), mouth="o"); out["hb"] = q["head"]
        return dict(a=out, cam=mixc(CF, CF1, ss(i, 2, 28)))
    return loop(n, build, CF, **LAB)

# g) 2019: 첫 실험을 다시. 가운이 내려앉았는데 아무 일도 없다
CG, CG1 = ((5.6, .75, 1.70), (-.05, .02, 1.27), 62), ((4.7, .15, 1.28), (-.05, .0, 1.24), 62)
def s_g(n=43):
    lab(8, False); bx("bb", T3(-1.28, 0, 1.62), (.05, 1.25, .74), "gun", .02); bx("bc", T3(-1.24, 0, 1.62), (.03, 1.17, .66), "coat", .01)
    for k, (s, y, z, c) in enumerate((("RED", -.70, 1.70, "blue"), ("BLUE", .68, 1.70, "red"), ("GREEN", -.72, 1.30, "mustard"), ("PINK", .68, 1.30, "leaf2"))): txt(s, T3(-1.19, y, z) @ E(0, 0, 90), .20, c, .012, f"w{k}")
    coat_kit(); gobo((.75, -.80, .85), (-.3, 0, 1.4), 1.3); fix(); HIT = 6
    def build(p, i):
        t = i - HIT; M = I4; sq = math.exp(-t / 2.2) * math.cos(t * 1.15) if t >= 0 else 0; ld, rs = ss(t, 5, 8) * (1 - ss(t, 19, 22)), ss(t, 24, 28); sh = .06 * rs * (1 if (i // 1) % 2 or t > 30 else .7)
        k = pose(chest=(-2, 0, 0), head=(-2 + 12 * ld, 8 * rs, 16 * ld * math.sin(t * .45)), hl=mix((.05, .28, .84), (.26, .62, 1.10), rs), hr=mix((.05, -.28, .84), (.26, -.62, 1.10), rs), el=(-.2, 1, -.6), er=(-.2, -1, -.6), gl=(.2, .6, .7), gr=(.2, -.6, .7)); q = person("m", k, {**LA, "top": "coat" if t >= 0 else "leaf"}, (), M @ T3(0, 0, sh * .3) @ Matrix.Diagonal((1 + .06 * sq, 1 + .06 * sq, 1 - .10 * sq, 1)))
        if t >= 0: gown(q)
        else: put("wc", drop_(i, 1.0, HIT + .4, 1.28) @ SC_(1.06))
        bl = t in (13, 17); f = LK({**FACES["shock"], "mouth": "o"}, 0, .028) if t < 4 else LK({**FACES["tired"], "mouth": "wob"}, .026 * math.sin(t * .45) * ld, -.026 * ld); rs > .5 and f.update(brow=((-.35, .035), (.10, .010)), mouth="wob")
        if bl: face(q, "sleep", nm="f", mouth="wob")
        else: face(q, nm="f", **f)
        return dict(a=dict(head=q["head"], ch=q["chest"] + V((.1, 0, -.1))), cam=mixc(CG, CG1, ss(i, 5, 34)))
    return loop(n, build, CG, **LAB)

# h) 저울: 가운이 쌓일수록 오른쪽이 내려간다
CH_, CH1_ = ((8.6, .9, 2.0), (0, .0, 1.36), 60), ((7.9, -.45, 1.35), (0, .0, 1.34), 60)
def s_h(n=40):
    lab(12); rod("s0", (0, 0, 0), (0, 0, .10), .42, "wood", .36, 30); rod("s1", (0, 0, .10), (0, 0, 2.08), .050, "mustard", .035, 14); nets("s2", lambda p: np.linalg.norm(p - A_(0, 0, 2.12), axis=-1) - .075, (-.1, -.1, 2.0), (.1, .1, 2.22), "mustard", .012); bx("sc", T3(0, 0, .9), (.06, .11, .035), "mustard", .01)
    def beam(): tube("bm", [(0, -1.00, -.02), (0, -.5, .05), (0, 0, .03), (0, .5, .05), (0, 1.00, -.02)], [.026, .034, .045, .034, .026], "mustard", 10); [rod(f"bk{s}", (0, s * 1.00, -.06), (0, s * 1.00, .03), .03, "steel", None, 10) for s in (-1, 1)]
    def pan(): rod("pn", (0, 0, -.80), (0, 0, -.72), .30, "mustard", .46, 32); rod("pr", (0, 0, -.72), (0, 0, -.70), .475, "steel", None, 32); [rod(f"pc{k}", (.44 * math.cos(a), .44 * math.sin(a), -.71), (0, 0, 0), .009, "steel", None, 5) for k, a in enumerate((.5, 2.6, 4.7))]
    def folded(c, nm):
        nets("f", lambda p: rbox(p, T3(0, 0, .035), (.24, .30, .035), .03) - .012 * vn(p / .06) - .006 * (np.abs(p[..., 2] - .035) < .006), (-.3, -.36, -.04), (.3, .36, .11), c, .016); bx("a", T3(.245, 0, .035), (.008, .05, .022), "sky_" if c == "coat" else "red", .003)
    group("beam", beam); group("pan", pan); group("fw", lambda: folded("coat", "w")); group("fo", lambda: folded("chz", "o")); gobo((.75, -.80, .85), (0, 0, 1.3), 1.35); fix(); N0 = 11; T0 = [3 + 2.3 * k for k in range(N0)]; rn = random.Random(4); JT = [(rn.uniform(-.04, .04), rn.uniform(-9, 9)) for _ in range(N0)]
    def build(p, i):
        ld = sum(1 for a in T0 if i >= a + 3); a_ = 15 - 30 * ss(ld, 1, 8) + 2.2 * math.sin(i * .7) * math.exp(-max(0, i - 28) / 10) - sum(1.5 * max(0, 1 - (i - a - 3) / 2) for a in T0 if 0 <= i - a - 3 < 2); R_ = T3(0, 0, 2.12) @ E(a_, 0, 0); put("beam", R_); P = [R_ @ V((0, s * 1.00, -.06)) for s in (-1, 1)]; [put("pan", Matrix.Translation(q) @ E(2 * math.sin(i * .4 + j), 0, 0)) for j, q in enumerate(P)]
        fl = ss(i, 20, 22); u = max(0, i - 20) / 12
        for j in range(2): put("fw", Matrix.Translation(P[0] + V((0, .03 * j, -.69 + .085 * j + (0 if i < 20 else max(0, (2.0 + .5 * j) * u - 2.9 * u * u))))) @ E(0, 0, 8 - 14 * j))
        for k, a in enumerate(T0):
            if i < a: break
            v = min(1, (i - a) / 3); put("fo", Matrix.Translation(P[1] + V((JT[k][0], JT[k][0] * .6, -.69 + .078 * k + 1.9 * (1 - v * v)))) @ E(0, 0, JT[k][1]))
        M = T3(.85, -.02, 0); up = ss(i, 24, 28); q = person("m", pose(chest=(-4, 0, 0), head=(-4, -a_ * .5, 10 * (1 if i > 10 else -1)), hl=mix((.05, .28, .84), (.10, .46, 1.60), up), hr=mix((.05, -.28, .84), (.10, -.46, 1.60), up), el=(0, 1, -.1), er=(0, -1, -.1), gl=(0, 0, 1), gr=(0, 0, 1)), LA, (), M @ T3(0, 0, .07 * abs(math.sin(i * .7)) * up)); gown(q); face(q, nm="f", **(LK({**FACES["shock"], "mouth": "o"}, .030, .010) if i < 24 else LK({**JOY, "mouth": "O"}, 0, 0)))
        return dict(a=dict(head=q["head"], pl=P[0] + V((0, 0, -.6)), pr=P[1] + V((0, 0, -.5))), cam=mixc(CH_, CH1_, ss(i, 2, 38)))
    return loop(n, build, CH_, **LAB)

# i) 돋보기로 예비군복을 살피다가… 스르르(얼굴 확대)
CI_, CI1_ = ((3.7, -.70, 1.34), (.0, .14, 1.24), 60), ((3.1, -.20, 1.15), (.0, .10, 1.22), 60)
def s_i(n=40):
    lab(21); kit(); rod("hr", (-.17, .20, 1.96), (-.17, 1.6, 1.96), .022, "steel", None, 10); gobo((.75, -.80, .85), (.1, 0, 1.25), 1.0); fix()
    def build(p, i):
        out = {}; z = ss(i, 20, 30); wb = math.sin(i * .6); put("jk", T3(-.20, .74 - .03 * z, 1.16) @ E(2 * wb * (1 - z), 0, -28) @ SC_(1.02)); tube("hk", [(-.20, .72, 1.58), (-.20, .72, 1.80), (-.18, .71, 1.98), (-.14, .68, 1.95)], [.012] * 4, "steel", 6); bx("hb", T3(-.20, .72, 1.58) @ E(0, 0, -28), (.016, .17, .016), "wood", .008)
        M = T3(.0, -.20 + .10 * z, 0); k = pose(chest=(6 + 4 * z, -5 - 11 * z, 0), head=(1 + 8 * z, -4 - 20 * z, 18 * (1 - z)), hl=(.22, .28, .80), el=(0, 1, -.3), er=(0, -1, -.4)); ey = V((.44, -.005, 1.145)); k = reach(k, M, hr=M @ (ey + V((.02, -.13, -.20))).lerp(V((.26, -.34, .74)), ss(i, 24, 31))); q = person("m", k, LA, (), M, cut=("legs", "boot0", "boot1")); gown(q)
        bl = ss(i, 12, 24) + .12 * math.sin(i * 1.1) * (12 < i < 24)
        if i < 27: f = mf("glare", "sleepy", max(0, min(1, bl))); f["eR"] = (1.62 - .5 * ss(i, 20, 26), *f["eR"][1:3], .020 * (1 - z), 0, .034); f["eL"] = (.86, *f["eL"][1:3], .022, 0, .020); f["mouth"] = "o" if i < 14 else "wob"; face(q, nm="f", **f)
        else: face(q, "sleep", nm="f", mouth="smile" if i < 33 else "o")
        h = q["hr"]; H_ = q["Mh"] @ SC_(q["U"]); rod("mg", h - V((0, 0, .05)), h + V((.01, .02, .12)), .018, "wood", None, 8); c = (H_ @ V((.30, -.088, -.035))) if i < 24 else h + V((.02, .04, .24)); tube("mr", [c + V((0, .135 * math.cos(a), .135 * math.sin(a))) for a in (TAU * j / 28 for j in range(29))], [.017] * 29, "steel", 8); out.update(head=q["head"], gl=c, top=H_ @ V((0, 0, .34)), jk=V((.2, .78, 1.3)))
        return dict(a=out, cam=mixc(CI_, CI1_, ss(i, 0, 32)))
    return loop(n, build, CI_, **LAB)

# j) 끝나는 순간: 노을 길을 전력 질주(낮은 카메라)
CJ_, CJ1_ = ((6.6, .75, .40), (0, .0, 1.04), 58), ((5.0, -.30, .34), (0, .0, 1.10), 58)
def s_j(n=35):
    plaza(seed=9, front=7); kit(); LF = group("lf", lambda: mesh("l", [(-.05, 0, 0), (0, .03, .01), (.06, 0, 0), (0, -.03, .01)], [(0, 1, 2, 3), (3, 2, 1, 0)], "leaf2")); fix(); MV = [o for o in bpy.data.objects if o.type == "MESH" and not o.hide_render and o.name.startswith(("lt", "lv", "pl", "pm", "pt", "pf"))]; B0 = {o.name: o.matrix_world.copy() for o in MV}; rn = random.Random(4); LV = [(rn.uniform(-3, 3), rn.uniform(-1.5, 1.5), rn.uniform(.1, 1.6), rn.uniform(0, 6)) for _ in range(16)]
    def build(p, i):
        for o in MV: o.matrix_world = T3(1.2 - .085 * i, 0, 0) @ B0[o.name]
        w = i / 8; k = walk(w, .50, .34, 14, arm=.52); k["head"] = (-13, 5 * math.sin(TAU * w), 0); k["pel"] = (k["pel"][0], k["pel"][1], k["pel"][2]); hp = .13 * abs(math.sin(TAU * w)); M = T3(-1.3 + 1.5 * ss(i, 0, 30), .04 * math.sin(i * .4), hp); q = army("m", k, M, cap=False); u = min(1, i / 14)
        put("fcap", q["Mh"] @ SC_(q["U"]) @ T3(-.012 - .25 * ss(i, 8, 20), .1 * ss(i, 8, 20), .035 + .24 * ss(i, 6, 20) + .03 * math.sin(i)) @ E(20 * ss(i, 8, 20), -17 - 30 * ss(i, 6, 20), 6)); face(q, nm="f", **{**JOY, "mouth": "O" if i % 16 < 11 else "smile"})
        for a, b, c, ph in LV: put("lf", T3((a - .16 * i + 3) % 6 - 3, b + .1 * math.sin(i * .3 + ph), c + .08 * math.sin(i * .4 + ph)) @ E(60 * math.sin(i * .5 + ph), 70 * math.cos(i * .4 + ph), i * 20))
        return dict(a=dict(head=q["head"], ft=V((M.translation.x, 0, .03))), cam=mixc(CJ_, CJ1_, ss(i, 0, 32)))
    return loop(n, build, CJ_, a=dict(hz=HZ(CJ_)), **LATE)

# k) 벤치의 나 둘: 1 졸음 2 배고픔
CK_, CK1_ = ((7.3, -.60, 1.72), (0, .0, 1.02), 62), ((6.3, .25, 1.34), (0, .0, 1.04), 62)
def s_k(n=58):
    plaza(seed=12); bench(w=1.35); kit(); sparrow_kit(); food_kit(); fix(); Z = .92
    def build(p, i):
        c = (i % 14) / 14; dn = ss(c, .0, .6) * (1 - ss(c, .76, .92)); M = T3(0, -.62, 0); q = army("a", pose(**SIT, hip=(-6, 0, 0), chest=(7 + 6 * dn, 4 * dn, 0), head=(20 * dn + 2, 14 * dn, 0), hl=(.34, .10, .70), hr=(.34, -.12, .70), el=(0, 1, -.3), er=(0, -1, -.3)), M, tilt=10, anchor="pel", size=Z); face(q, "sleep", nm="fa", mouth="o" if dn > .4 else "wob"); H_ = q["Mh"] @ SC_(q["U"]); out = dict(ha=q["head"])
        for j, (y, r) in enumerate(((.02, 0), (.16, 20))): put("sp", Matrix.Translation(H_ @ V((-.02, y, .285 - .04 * j))) @ E(0, 0, r + 24 * math.sin(i * .3 + j * 2)) @ SC_(1.05))
        M = T3(0, .62, 0); g = max(0, 1 - (i % 10) / 4); ang = lambda j: TAU * (i / 29 + j / 3); near = max(range(3), key=lambda j: math.cos(ang(j))); sd = math.sin(ang(near)); q = army("b", pose(**SIT, hip=(-4, 0, 0), chest=(4 - 5 * g, 0, 0), head=(-7, 5 * math.sin(i * .4), 15 * sd), hl=(.26, .12, .80), hr=(.26, -.12, .80), el=(0, 1, -.3), er=(0, -1, -.3)), M, tilt=5, anchor="pel", size=Z); w = 1.16 + .1 * g; face(q, nm="fb", eL=(w, 0, .06, .026 * sd, .006, .030), eR=(w, 0, .06, .026 * sd, .006, .030), brow=((-.42, .034), (-.42, .034)), mouth="O" if math.cos(ang(near)) > .85 else "smile"); out["hb"] = q["head"]
        for j in range(3): a = ang(j); put(FOOD[j], Matrix.Translation(q["head"] + V((.50 * math.cos(a), .46 * math.sin(a), .36 + .05 * math.sin(a * 2)))) @ E(7 * math.sin(i * .5 + j), 10, 25 * math.sin(a)) @ SC_(.78))
        return dict(a=out, cam=mixc(CK_, CK1_, ss(i, 0, 54)))
    return loop(n, build, CK_, a=dict(hz=HZ(CK_)), **NOON)

def shot(f):
    KIT.clear(); RD.KIT.clear(); return f()
SHOTS = {k: (lambda f=f: shot(f)) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i, j=s_j, k=s_k).items()}
if __name__ == "__main__": main(SHOTS)
