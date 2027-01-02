"""MD167 콜라 회사와 퇴역 군함 20척(1989년) 3D. 콜라병·배·항구는 모두 상표·국기·번호가 없는 개략 그림. 바다는 2D(px_look.ocean)라 여기서는 배·땅만 만든다(물 = z 0). 앞=+X(카메라 쪽), 화면 오른쪽=+Y.
샷: a 콜라병 대장선과 뒤따르는 군함들(첫·끝 장면) / b 못 바꾸는 동전, 콜라와 보드카 맞바꾸기 / c 항구에 떠오르는 잠수함 17척과 군함 3척 / d 낡은 잠수함 점검 / e 압착기: 잠수함 → 쇳덩이 / f 양쪽 근거(잠수함 위 경례 → 쇳덩이 더미)
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_colafleet.py <샷,…> px3/MD167 [장 번호,…]"""
from assets_px_bergship import *
from assets_px_face import face, FACES
import assets_px_face as AF
def gobo(d, c, r=.34):
    """창살 빛 + 큰 가림판(윗벽·바닥으로 빛이 새지 않게). 카메라에 걸리지 않게 14 m 밖에 둔다"""
    AF.gobo(d, c, r, 14); d = V(d).normalized(); M_ = Matrix.Translation(V(c) + d * 14) @ d.to_track_quat("X", "Z").to_matrix().to_4x4()
    for s in (-1, 1): bx(f"gc{s}", M_ @ T3(0, s * (r * 2 + 4.9), 0), (.02, 4, 8), "wood"); bx(f"gd{s}", M_ @ T3(0, 0, s * (r * 2.3 + 4.9)), (.02, 8, 4), "wood")
def mixf(a, b, u):
    """표정 a→b를 u(0~1)만큼 섞는다"""
    A, B = FACES[a], FACES[b]; m = lambda x, y: tuple(p + (q - p) * u for p, q in zip(x, y)); return dict(eL=m(A["eL"], B["eL"]), eR=m(A["eR"], B["eR"]), brow=tuple(m(x, y) for x, y in zip(A["brow"], B["brow"])), mouth=(A if u < .5 else B)["mouth"])
mixc = lambda a, b, u: (tuple(x + (y - x) * u for x, y in zip(a[0], b[0])), tuple(x + (y - x) * u for x, y in zip(a[1], b[1])), a[2] + (b[2] - a[2]) * u)
A_ = lambda *v: np.array(v, float)
def hop(x, a, b, k=1.9): u = max(0, min(1, (x - a) / (b - a))); return 1 + (k + 1) * (u - 1) ** 3 + k * (u - 1) ** 2
def lathe(nm, M, prof, c, n=28, a0=0, a1=360):
    """돌림체: prof=[(반지름, 높이)]"""
    k = n + (a1 - a0 < 360); vs = [M @ V((r * math.cos(a), r * math.sin(a), z)) for r, z in prof for a in (R(a0 + (a1 - a0) * j / n) for j in range(k))]
    return mesh(nm, vs, [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(len(prof) - 1) for j in range(n if k > n or a1 - a0 < 360 else k)], c, True)
# ---------------- 콜라병(상표 없는 일반 유리병) ----------------
def bottle(nm, M, cap="mustard", hat=False, face=False, drink="boot", label="paper", low=False):
    """높이 1, 반지름 .17. 짙은 콜라색 몸 + 빈 목 + 줄무늬만 있는 종이띠"""
    n = 12 if low else 28; lathe(nm + "a", M, [(0, 0), (.13, 0), (.160, .03), (.165, .10), (.150, .20), (.146, .30), (.165, .42), (.168, .50), (.150, .60), (.105, .70), (.070, .77)], drink, n); lathe(nm + "b", M, [(.070, .77), (.055, .84), (.052, .93)], "glass", n); lathe(nm + "c", M, [(.066, .915), (.070, .93), (.070, .975), (.058, .99), (0, .992)], cap, n)
    lathe(nm + "l", M, [(.155, .345), (.168, .35), (.1755, .42), (.1765, .50), (.168, .565), (.150, .57)], label, n)
    if low: return
    for z, rr in ((.372, .1725), (.540, .1735)): lathe(f"{nm}s{z}", M, [(rr, z - .011), (rr + .0015, z), (rr, z + .011)], "teal", n)
    for k in range(14): a = k * TAU / 14; rod(f"{nm}t{k}", M @ V((.068 * math.cos(a), .068 * math.sin(a), .925)), M @ V((.072 * math.cos(a), .072 * math.sin(a), .97)), .008, cap, None, 5)
    for k, (a, z0, z1) in enumerate(((38, .05, .24), (38, .60, .68), (46, .08, .16))): c, s = math.cos(R(a)), math.sin(R(a)); rod(f"{nm}h{k}", M @ V((.168 * c, .168 * s, z0)), M @ V(((.166 if z0 < .3 else .158) * c, (.166 if z0 < .3 else .158) * s, z1)), .010, "screen", None, 6)
    if face:
        for s in (-1, 1): nets(f"{nm}e{s}", lambda p, s=s: ell(p, M @ T3(.170, s * .055, .485), (.016, .021, .031)), M @ V((.165, s * .055, .485)) - V((.06, .06, .06)) * M.to_scale().x, M @ V((.165, s * .055, .485)) + V((.06, .06, .06)) * M.to_scale().x, "eye", .008 * M.to_scale().x)
        tube(nm + "m", [M @ V(((.1775 ** 2 - y * y) ** .5 + .001, y, .418 + 9 * y * y)) for y in (-.045, -.03, -.015, 0, .015, .03, .045)], [.0062 * M.to_scale().x] * 7, "eye", 6)
    if hat: caphat(nm + "k", M @ T3(0, 0, .985) @ E(0, 6, 0))
def caphat(nm, M):
    """선장 모자(표지 없음)"""
    lathe(nm + "a", M, [(.100, -.02), (.108, .03), (.106, .055)], "denim", 26); lathe(nm + "b", M, [(.106, .05), (.165, .085), (.170, .105), (.120, .125), (0, .128)], "snow", 26); mesh(nm + "v", [M @ V((r * math.cos(a), r * math.sin(a), z)) for r, z in ((.10, -.012), (.185, -.040)) for a in (R(-62 + 12.4 * j) for j in range(11))], [(j, j + 1, 12 + j, 11 + j) for j in range(10)], "gun"); tube(nm + "g", [M @ V((.112 * math.cos(a), .112 * math.sin(a), .012)) for a in (R(-80 + 16 * j) for j in range(11))], [.008] * 11, "mustard", 6)
# ---------------- 잠수함(1950년대풍 디젤 잠수함 개략) ----------------
def sub_shape(p, L=4.0): x = p[..., 0]; u = np.clip(np.abs(x) / (L / 2), 0, 1); r = np.where(x > 0, .30 * np.sqrt(np.clip(1 - np.clip((u - .55) / .45, 0, 1) ** 2.2, 0, 1)), .30 * (1 - .82 * np.clip((u - .35) / .65, 0, 1) ** 1.5)); return (np.hypot(p[..., 1], p[..., 2] / 1.08) - r) * .8 + np.maximum(np.abs(x) - L / 2, 0)
def sub_parts(low=False, rust=True, cut=None, nm=""):
    """길이 4, 지름 .6. 물 닿는 선은 원점 z=-.02"""
    q = .07 if low else .030; f = (lambda p: np.maximum(sub_shape(p) - (.0 if low else .006 * vn(p / .10)), p[..., 0] - cut if cut is not None else -9.0)); nets(nm + "hu", lambda p: np.maximum(f(p), .03 - p[..., 2]), (-2.1, -.4, -.02), (2.1, .4, .42), "steel", q); nets(nm + "hl", lambda p: np.maximum(f(p) - .004, p[..., 2] - .03), (-2.1, -.4, -.42), (2.1, .4, .08), "rust", q)
    bx(nm + "dk", T3(-.1, 0, .315), (1.55, .115, .030), "asph", .012); nets(nm + "sa", lambda p: np.maximum(ell(p, T3(.12, 0, .52), (.52, .105, 9.0)), np.abs(p[..., 2] - .52) - .26 + .05 * (p[..., 0] - .1)), (-.5, -.16, .2), (.75, .16, .84), "steel", .05 if low else .022); nets(nm + "sb", lambda p: np.maximum(ell(p, T3(.12, 0, .8), (.50, .09, 9.0)), np.abs(p[..., 2] - .78) - .02), (-.5, -.16, .7), (.75, .16, .86), "asph", .05 if low else .02)
    rod(nm + "p0", (.16, .02, .76), (.16, .02, 1.22), .022, "steel", None, 8); bx(nm + "p1", T3(.18, .02, 1.23), (.05, .03, .03), "gun", .006); rod(nm + "p2", (-.06, -.03, .76), (-.06, -.03, 1.06), .018, "gun", None, 8)
    for s in (1, -1): bx(f"{nm}r{s}", T3(1.45, s * .30, .02), (.13, .14, .016), "steel", .006); bx(f"{nm}a{s}", T3(-1.72, s * .17, -.02), (.15, .17, .016), "steel", .006)
    bx(nm + "ru", T3(-1.80, 0, .10), (.15, .016, .24), "steel", .006)
    if low: return
    for s in (1, -1):
        for k in range(8): bx(f"{nm}w{s}{k}", T3(-1.35 + .36 * k, s * .272, .165) @ E(-28 * s, 0, 0), (.055, .012, .016), "gun", .003)
        for k in range(3): rod(f"{nm}o{s}{k}", (.0 + .16 * k, s * .092, .64), (.0 + .16 * k, s * .118, .64), .032, "glass", None, 10)
        if rust:
            rn = random.Random(3 + s)
            for k in range(9): x, z = rn.uniform(-1.3, 1.5), rn.uniform(.06, .22); nets(f"{nm}u{s}{k}", lambda p, x=x, z=z, k=k: ell(p, T3(x, s * (.29 if z < .15 else .25), z), (.13 + .05 * (k % 3), .022, .050)) - .022 * (vn(p / .06 + k) - .5), (x - .28, s * .28 - .1, z - .14), (x + .28, s * .28 + .1, z + .14), "rust", .025)
    for k in range(9): rod(f"{nm}l{k}", (-1.4 + .36 * k, .10, .34), (-1.4 + .36 * k, .10, .45), .006, "steel", None, 5); rod(f"{nm}m{k}", (-1.4 + .36 * k, .10, .45), (-1.04 + .36 * min(k, 7), .10, .45), .005, "steel", None, 5)
def warship(k=0):
    """퇴역 수상함(개략). k=0 순양함 1 구축함 2 호위함"""
    L, B = ((5.0, .62), (4.1, .50), (3.3, .44))[k]; w = lambda x: B / 2 * (1 - max(0, (x - L * .12) / (L * .38)) ** 2) ** .6 if x < L / 2 else 0; X_ = [-L / 2 + L * j / 40 for j in range(41)]; sh = lambda x: .34 + .17 * max(0, x / L * 2) ** 2
    for z0, z1, c in ((-.10, .16, "rust"), (.16, 1.0, "steel")):
        for s in (1, -1): mesh(f"h{s}{z0}", [(x + (.14 * z if j > 34 else 0), s * w(x) * (.80 + .20 * z), z * sh(x)) for z in (z0, z1) for j, x in enumerate(X_)], [(j, j + 1, 42 + j, 41 + j) if s < 0 else (41 + j, 42 + j, j + 1, j) for j in range(40)], c)
    mesh("dk", [(x + (.14 if j > 34 else 0), s * w(x), sh(x) - .015) for s in (-1, 1) for j, x in enumerate(X_)], [(j, j + 1, 42 + j, 41 + j) for j in range(40)], "khaki"); mesh("tr", [(-L / 2, s * w(-L / 2) * (.8 + .2 * z), z * sh(-1)) for s, z in ((-1, -.1), (1, -.1), (1, 1), (-1, 1))], [(0, 1, 2, 3)], "steel")
    for j, (x, z, a, b, h) in enumerate(((.18 * L, .50, .11 * L, .36 * B, .17), (.17 * L, .74, .07 * L, .30 * B, .10), (-.14 * L, .44, .16 * L, .30 * B, .11))): bx(f"s{j}", T3(x, 0, z), (a, b, h), "steel", .015); bx(f"t{j}", T3(x, 0, z + h), (a + .02, b + .02, .012), "asph", .004)
    [bx(f"g{j}", T3(.17 * L + .07 * L + .004, -.22 * B + .11 * B * j, .77), (.006, .035 * B + .006, .03), "glass", 0) for j in range(5)]
    for j, x in enumerate((.02 * L, -.16 * L)[:2 if k < 2 else 1]): rod(f"f{j}", (x, 0, .45), (x - .05, 0, 1.0 - .08 * j), .105, "steel", .085, 16); rod(f"e{j}", (x - .047, 0, .94 - .08 * j), (x - .052, 0, 1.02 - .08 * j), .092, "gun", .088, 16)
    rod("ms", (.12 * L, 0, .8), (.11 * L, 0, 1.45), .022, "gun"); rod("my", (.113 * L, -.22, 1.22), (.113 * L, .22, 1.22), .012, "gun"); rod("mz", (.113 * L, -.14, 1.34), (.113 * L, .14, 1.34), .010, "gun")
    for j, x in enumerate(((.33 * L, .27 * L * 1.0, -.36 * L) if k == 0 else (.32 * L, -.36 * L))[:3]): z = sh(x) + .07 + (.14 if k == 0 and j == 1 else 0); s = 1 if x > 0 else -1; bx(f"u{j}", T3(x, 0, z), (.11, .10, .065), "steel", .02); [rod(f"v{j}{q}", (x + s * .09, q * .035, z + .01), (x + s * .34, q * .035, z + .04), .014, "gun", None, 8) for q in (-1, 1)]
    for s in (1, -1): [nets(f"b{s}{j}", lambda p, j=j, s=s: ell(p, T3(-.06 * L - .28 * j, s * .36 * B, .60), (.14, .045, .05)), (-.06 * L - .28 * j - .17, s * .36 * B - .08, .52), (-.06 * L - .28 * j + .17, s * .36 * B + .08, .68), "snow", .022) for j in range(2 if k < 2 else 1)]
    rn = random.Random(k)
    for j in range(8): x = rn.uniform(-.45, .30) * L; s = (1, -1)[j % 2]; nets(f"x{j}", lambda p, x=x, s=s, j=j: ell(p, T3(x, s * w(x) * .95, rn.__class__(j).uniform(.12, .26)), (.15, .022, .06)) - .022 * (vn(p / .06 + j) - .5), (x - .25, s * w(x) * .95 - .08, .0), (x + .25, s * w(x) * .95 + .08, .40), "rust", .028)
def wline(L, B, M, key, n=12):
    """뱃전 거품 점(양옆)"""
    return {f"{key}{s}{j:02d}": M @ V((-L / 2 + L * j / (n - 1), (1 if s else -1) * B / 2 * (1 - max(0, (j / (n - 1) - .62) / .38) ** 2) ** .5, 0)) for s in (0, 1) for j in range(n)}

# a) 콜라병 대장선 + 뒤따르는 군함
CA = ((8.3, -1.0, .95), (-1.0, .30, 1.80), 57)
def raft():
    """통나무 대신 작은 나무배: 병이 서는 자리. 길이 2.0"""
    w = lambda x: .48 * (1 - max(0, (x - .15) / .95) ** 2.2) ** .5 if x < 1.1 else 0; X_ = [-.95 + 2.05 * j / 30 for j in range(31)]; sh = lambda x: .30 + .16 * max(0, x) ** 2
    for z0, z1, c, o in ((-.12, .22, "denim", 0), (.22, .80, "red", 0), (.80, 1.0, "cream", .015)):
        for s in (1, -1): mesh(f"h{s}{z0}", [(x, s * (w(x) * (.78 + .22 * z) + o), z * sh(x)) for z in (z0, z1) for x in X_], [(j, j + 1, 32 + j, 31 + j) if s < 0 else (31 + j, 32 + j, j + 1, j) for j in range(30)], c)
    mesh("dk", [(x, s * w(x) * .97, sh(x) - .07) for s in (-1, 1) for x in X_], [(j, j + 1, 32 + j, 31 + j) for j in range(30)], "wood"); mesh("tr", [(-.95, s * .48 * (.78 + .22 * z), z * .3) for s, z in ((-1, -.1), (1, -.1), (1, 1), (-1, 1))], [(0, 1, 2, 3)], "red")
    lathe("rg", T3(-.05, 0, .25), [(.33, 0), (.36, .05), (.33, .12), (.27, .05), (.33, 0)], "mustard", 24); [rod(f"bl{s}{k}", (-.7 + .5 * k, s * .42, .28), (-.7 + .5 * k, s * .42, .42), .025, "gun", None, 8) for s in (1, -1) for k in range(3)]
    for s in (1, -1): lathe(f"lb{s}", T3(.30, s * .50, .22) @ E(90 * s, 0, 0), [(.10, -.02), (.135, .0), (.10, .035), (.065, .0), (.10, -.02)], "snow", 18)
def s_a(n=90):
    group("raft", raft); group("sub", lambda: sub_parts()); [group(f"w{k}", lambda k=k: warship(k)) for k in (0, 1)]; group("bot", lambda: bottle("b", T3(-.05, 0, .25) @ SC_(1.72), hat=True, face=True)); fix()
    SB = [(-1.5, -1.0, 2, 9), (-1.9, 1.95, 7, 14), (-5.4, -2.9, 0, 1)]
    def build(p, i):
        out = {}; R1 = T3(1.9, 0, .05 * math.sin(TAU * p * 5)) @ E(4.0 * math.sin(TAU * p * 4), 3.0 * math.sin(TAU * p * 5), 0) @ SC_(1.06); put("raft", R1); put("bot", R1 @ E(2.0 * math.sin(TAU * p * 4 + 1), 1.5 * math.sin(TAU * p * 5 + 1), 0)); out.update(wline(2.05, .94, R1, "r")); out["hat"] = R1 @ V((0, 0, 2.05))
        for k, (x, y, a, b) in enumerate(SB):
            u = hop(i, a, b, 1.3) if k < 2 else 1; M = T3(x, y, -1.35 + 1.38 * u + .03 * math.sin(TAU * p * 4 + k)) @ E(1.5 * math.sin(TAU * p * 3 + k), -1.2 * math.sin(TAU * p * 4 + k) - 9 * (1 - u) * (i < b + 3), 0) @ SC_(1.12); put("sub", M)
            if u > .45: out.update(wline(3.7, .60, Matrix.Translation((x, y, 0)) @ SC_(1.12), f"s{k}"))
        for k, (x, y) in enumerate(((-9.5, .6), (-10.2, 3.9))): M = T3(x, y, .03 * math.sin(TAU * p * 3 + k)) @ E(.8 * math.sin(TAU * p * 3 + k), .6 * math.sin(TAU * p * 4 + k), 0) @ SC_(1.35); put(f"w{k}", M); out.update(wline((5.0, 4.1)[k], (.62, .50)[k], M, f"w{k}"))
        return dict(a=out)
    return loop(n, build, CA, a=dict(hz=HZ(CA)))

# b) 밖에서는 못 바꾸는 동전 → 콜라와 보드카를 맞바꾼다
CB, CB2 = ((7.3, -.25, 1.75), (0, 0, 1.25), 68), ((7.5, 1.7, 3.35), (.15, .06, 1.36), 62)                    # 동전은 정면, 맞바꾸기는 오른쪽 위에서
def crate(nm, c="wood"):
    """병 여섯 개 나무 상자. 가로(y) .78"""
    for s in (1, -1): [bx(f"{nm}a{s}{k}", T3(s * .24, 0, .07 + .13 * k), (.016, .39, .050), c, .005) for k in range(2)]; bx(f"{nm}b{s}", T3(0, s * .39, .13), (.24, .016, .13), c, .005); [bx(f"{nm}c{s}{q}", T3(s * .24, q * .36, .13), (.026, .028, .15), "khaki", .005) for q in (1, -1)]
    bx(nm + "d", T3(0, 0, .015), (.24, .39, .015), c)
def vodka(nm, M):
    """상표 없는 투명한 병"""
    lathe(nm + "a", M, [(0, 0), (.115, 0), (.125, .03), (.125, .50), (.10, .60), (.046, .68), (.042, .88)], "glass", 20); lathe(nm + "b", M, [(.052, .86), (.055, .96), (0, .965)], "steel", 16); lathe(nm + "l", M, [(.126, .18), (.1285, .20), (.1285, .38), (.126, .40)], "paper", 20); lathe(nm + "s", M, [(.1295, .27), (.131, .29), (.1295, .31)], "blue", 20); rod(nm + "h", M @ V((.098, .078, .06)), M @ V((.098, .078, .15)), .010, "screen", None, 6)
def coin(): rod("c0", (-.035, 0, 0), (.035, 0, 0), .24, "copper", None, 32); rod("c1", (-.045, 0, 0), (.045, 0, 0), .19, "mustard", None, 32); rod("c2", (-.040, 0, 0), (.040, 0, 0), .165, "copper", None, 32); [bx(f"c3{k}", T3(.046, 0, 0) @ E(a, 0, 0), (.004, .10, .016), "mustard", 0) for k, a in enumerate((0, 60, 120))]
def s_b(n=56):
    dock(6); group("cola", lambda: (crate("k"), [bottle(f"b{a}{b}", T3(-.11 + .22 * a, -.25 + .25 * b, .03) @ SC_(.66), cap=("mustard", "red")[(a + b) % 2]) for a in (0, 1) for b in range(3)])); group("vod", lambda: (crate("k"), [vodka(f"v{a}{b}", T3(-.11 + .22 * a, -.25 + .25 * b, .03) @ SC_(.68)) for a in (0, 1) for b in range(3)])); group("coin", coin)
    bx("tb", T3(.6, 0, .60), (.36, 1.52, .045), "wood", .012); [rod(f"tl{x}{y}", (.6 + x * .28, y * 1.38, 0), (.6 + x * .28, y * 1.38, .58), .045, "wood", None, 10) for x in (1, -1) for y in (1, -1)]; bx("tc", T3(.965, 0, .60), (.012, 1.52, .055), "khaki", .004); [rod(f"rl{k}", (.30, -1.35 + .27 * k, .655), (.90, -1.35 + .27 * k, .655), .018, "steel", None, 8) for k in range(11)]
    for s in (1, -1): bx(f"gt{s}", T3(-.05, s * .17, 1.02), (.05, .03, .36), "red", .008)                  # 가운데 차단기 기둥
    bx("gb", T3(-.05, 0, 1.40), (.06, .24, .05), "red", .01); [bx(f"sp{s}", T3(-.35, s * .88, .16), (.30, .50, .16), "khaki", .02) for s in (1, -1)]; fix(); gobo((.80, -.62, .62), (.2, 0, 1.35), .62); SW = 27
    def build(p, i):
        out = {}; g = ss(i, 1, 9); bk = ss(i, 12, 19); y = -.66 + .64 * g - .62 * bk; z = .92 + (.22 * math.sin(math.pi * bk)); fade = ss(i, 20, 26); gate = 1 - ss(i, SW - 2, SW + 3)            # 동전: 굴러갔다가 차단기에 부딪혀 튕겨 나온다
        shk = .02 * math.sin(i * 2.6) * max(0, 1 - abs(i - 12) / 5)
        if fade < .98: put("coin", T3(.62, y - .9 * fade, z - .25 * fade * fade) @ E(-(y + .66) * 190 + 220 * fade, 0, 0) @ SC_(1 - .3 * fade)); out["coin"] = V((.66, y, z + .1))
        if gate > .02: bx("bar", T3(.40, shk, .88 + .9 * (1 - gate)), (.022, .48, .060), "red", .01); [bx(f"bw{k}", T3(.424, shk - .32 + .32 * k, .88 + .9 * (1 - gate)) @ E(25, 0, 0), (.004, .06, .058), "snow", 0) for k in range(3)]
        u = ss(i, SW + 2, SW + 20); push = ss(i, SW - 1, SW + 4)
        cy = -.64 + 1.28 * u; vy = .64 - 1.28 * u; arc = math.sin(math.pi * u); M1 = T3(.60 + .30 * arc, cy, .675 + .03 * arc); M2 = T3(.60 - .28 * arc, vy, .675 + .42 * arc)
        if i >= SW - 6: a = hop(i, SW - 6, SW + 1, 1.8); put("cola", M1 @ T3(0, -.9 * (1 - a), 0)); put("vod", M2 @ T3(0, .9 * (1 - a), 0)); out["cola"] = M1 @ V((.2, 0, .5)); out["vod"] = M2 @ V((.2, 0, .5))
        nod = math.sin(i * .35); hp = ss(i, SW + 18, SW + 23); K1 = T3(-.35, -.80, .32) @ E(0, 0, 14); K2 = T3(-.35, .80, .32) @ E(0, 0, -14); hL, hR = V((.28, -1.22, .95)), V((.28, -.84, .95)); hU = .10 * hp
        q = coat("m1", reach(pose(head=(4 - 10 * hp + 3 * nod, 0, 16 - 10 * hp), el=(-.2, 1, -.4), er=(-.2, -1, -.4)), K1, hl=hR + V((-.18 * hp, .0, hU)), hr=hL + V((-.18 * hp, 0, hU))), K1, top="red", hat="cap", hatc="red", face="none"); face(q, nm="f1", **(mixf("smug", "sad", ss(i, 12, 16)) if i < SW - 4 else mixf("sad", "smug", ss(i, SW + 4, SW + 12)))); out["p1"] = q["head"]
        q = coat("m2", reach(pose(head=(4 - 10 * hp - 3 * nod, 0, -16 + 10 * hp), el=(-.2, 1, -.4), er=(-.2, -1, -.4)), K2, hl=hL * 1 + V((-.18 * hp, 2.44 - .04, hU)), hr=hR + V((-.18 * hp, 1.68, hU))), K2, top="teal", hat="beanie", hatc="denim", face="none"); face(q, nm="f2", **(mixf("smug", "shock", ss(i, 12, 14)) if i < SW - 4 else mixf("shock", "smug", ss(i, SW + 8, SW + 16)))); out["p2"] = q["head"]; return dict(cam=CB if i < 28 else CB2, a=out)
    return loop(n, build, CB, sun=(.80, -.62, .62), amb=.16, pow=3.5)

# c) 항구에 떠오르는 잠수함 17척 + 군함 3척
CC0, CC1 = ((8.5, -.2, 3.9), (-2.2, -.2, 1.5), 50), ((10.8, .2, 7.2), (-3.9, .2, -.35), 46)
SPOT = [(1.2 - 1.55 * (k // 3) * 1.0, (-1.55, 0, 1.55)[k % 3] + .0) for k in range(17)]
SPOT = [(.7 - 2.0 * (k // 4), -2.1 + 1.28 * (k % 4) + (.18 if (k // 4) % 2 else 0)) for k in range(16)] + [(.7 - 2.0 * 4, -2.1)]
def s_c(n=58):
    group("subl", lambda: sub_parts(True)); group("sub", lambda: sub_parts()); [group(f"w{k}", lambda k=k: warship(k)) for k in range(3)]; fix()
    def build(p, i):
        out = {}; u = ss(i, 2, 34); mix = lambda a, b: tuple(x + (y - x) * u for x, y in zip(a, b)); c = (mix(CC0[0], CC1[0]), mix(CC0[1], CC1[1]), CC0[2] + (CC1[2] - CC0[2]) * u); cnt = 0
        for k, (x, y) in enumerate(SPOT):
            t0 = -6 + 1.9 * k; v = hop(i, t0, t0 + 6, 1.5) if i > t0 else 0
            if v <= .02: continue
            cnt += i >= t0 + 2; M = T3(x, y, -.95 + .97 * v + .02 * math.sin(i * .3 + k)) @ E(1.5 * math.sin(i * .25 + k), -6 * (1 - min(1, v)), 0) @ SC_(.56); put("sub" if k < 8 else "subl", M)
            if v > .5: out.update(wline(3.7, .60, Matrix.Translation((x, y, 0)) @ SC_(.56), f"s{k:02d}", 7))
        for k, (y, t0) in enumerate(((-.55, 33), (.95, 37), (2.35, 41))): v = ss(i, t0 - 6, t0 + 6); x = -18 + 8.0 * v; M = T3(x, y * 1.15, .02 * math.sin(i * .3 + k)) @ SC_((.98, .98, 1.0)[k]); v > 0 and (put(f"w{k}", M), out.update(wline((5.0, 4.1, 3.3)[k], (.62, .50, .44)[k], M, f"w{k}", 9))); out[f"ship{k}"] = M @ V((.8, 0, .8))
        out["cnt"] = V((cnt, 0, 0)); out["hz"] = HZ(c); out["sb"] = V((1.9, -.8, .3)); return dict(cam=c, a=out)
    return loop(n, build, CC0, a=dict(hz=HZ(CC0)))

# d) 낡은 잠수함 점검: 망치로 톡 → 잠망경이 꺾이고 철판이 떨어지고 물이 샌다
CD, CD1 = ((8.4, -.1, 1.15), (0, 0, 1.40), 62), ((6.2, 1.10, 1.50), (.1, -.30, 1.28), 62)
def s_d(n=60):
    dock(7); SM = T3(-.75, .30, .96) @ E(0, 0, 90) @ SC_(1.22)
    def body(): sub_parts(nm="q"); [bpy.data.objects.remove(o, do_unlink=True) for o in list(bpy.data.objects) if o.name.startswith(("qp0", "qp1"))]
    group("bd", body); group("per", lambda: (rod("a", (0, 0, 0), (0, 0, .48), .026, "steel", None, 10), bx("b", T3(0, -.03, .49), (.035, .06, .035), "gun", .008), rod("c", (0, -.09, .49), (0, -.10, .49), .022, "screen", None, 10)))
    group("pl", lambda: (bx("a", T3(0, 0, 0), (.022, .24, .17), "rust", .02), [rod(f"r{y}{z}", (.02, y * .20, z * .13), (.035, y * .20, z * .13), .018, "steel", None, 7) for y in (-1, 0, 1) for z in (-1, 1)]))
    for y in (-1.15, 0, 1.25): bx(f"ck{y}", T3(-.75, .25 + y, .24), (.46, .15, .24), "wood", .02); bx(f"cl{y}", T3(-.75, .25 + y, .52), (.38, .13, .06), "khaki", .02)
    bx("st", T3(.42, -1.02, .05), (.24, .34, .05), "wood", .02)
    for k in range(3): LD.stone(.9 - .2 * k, 1.9 - .1 * k, .03, .10, 40 + k, "rust")
    mallet_kit(); nets("bu", lambda p: np.maximum(np.maximum(np.hypot(p[..., 0] - .35, p[..., 1] - .62) - .22 - .10 * p[..., 2], .195 + .10 * p[..., 2] - np.hypot(p[..., 0] - .35, p[..., 1] - .62)) if False else np.hypot(p[..., 0] - .35, p[..., 1] - .62) - .20 - .12 * p[..., 2], np.abs(p[..., 2] - .17) - .17), (.0, .25, -.02), (.7, 1.0, .38), "teal", .016); gobo((.75, .80, .55), (.0, -.20, 1.15), .58); fix(); H1, H2 = 14, 30
    def build(p, i):
        out = {}; j = .012 * math.sin(i * 3) * max(0, 1 - min(abs(i - H1 - 1), abs(i - H2 - 1)) / 6); put("bd", T3(0, j, abs(j) * .5) @ SM)
        fl = hop(i, H1 + 1, H1 + 9, 2.2) if i > H1 + 1 else 0; PB = SM @ V((.16, .02, .76)); put("per", T3(0, j, 0) @ Matrix.Translation(PB) @ E(-104 * fl + 4 * math.sin(i * .5) * (fl > .5), 0, 0) @ SC_(1.22)); out["per"] = PB + V((0, .25, .1))
        d = max(0, (i - H2 - 1) / 12); HP = V((-.34, .62, 1.04)); z = max(.05, HP.z - 4.5 * d * d); dn = z <= .051; put("pl", Matrix.Translation(V((HP.x + .55 * min(d, .5), HP.y + .25 * min(d, .5), z))) @ E(160 * min(d, .52), 86 if dn else 120 * min(d, .5), 0)); out["pl"] = V((.0, .78, .3 if dn else z))
        if i > H2 + 1:                                                                                  # 판 떨어진 자리의 구멍과 새는 물
            bx("ho", T3(-.365, .62, 1.04), (.02, .20, .13), "gun", .03); [rod(f"wt{k}", (-.34 + .12 * k, .62 + .008 * math.sin(i * 1.3 + k), .98 - .70 * (k / 6) ** 1.9), (-.22 + .12 * k, .62 + .008 * math.sin(i * 1.3 + k + 1), .98 - .70 * ((k + 1) / 6) ** 1.9), .036, "water", .040, 8) for k in range(6) if k < (i - H2) * 1.1]
        def sw(H): return ss(i, H - 9, H - 4) - 1.55 * ease(max(0, min(1, (i - H + 4) / 4)) ** 1.5) + .55 * ss(i, H + 1, H + 7)
        a = sw(H1) if i < 21 else sw(H2); tgt = V((-.28, -.22, 1.12)); M = T3(.42, -1.02, .10) @ E(0, 0, 108); ang = 24 - 62 * a if False else 62 - 52 * (a + .55); hd = tgt + V((.12, -.42, -.08)) + V((.0, -.20 * max(0, a), .26 * max(0, a))); dr = V((-.12, .44 - .30 * max(0, a), .12 + .55 * max(0, a))).normalized()
        sh = ss(i, H2 + 7, H2 + 12); hl = M @ V((.20, .36 + .15 * sh, .82 + .36 * sh)); k = reach(pose(head=(2 - 6 * sh, 8 * sh, (-62 if i > H2 + 7 else -6) * (1 if i < 99 else 1) + 4 * math.sin(i * .6) * sh), chest=(3, 0, 0), el=(-.2, 1, -.4), er=(-.3, -1, -.3)), M, hr=hd, hl=hl); q = coat("s", k, M, top="mustard", bot="denim", hat="helm", hatc="mustard", face="none"); face(q, **(mixf("sleepy", "shock", ss(i, H2, H2 + 3)) if i < H2 + 16 else mixf("shock", "tired", ss(i, H2 + 16, H2 + 22)))); out["man"] = q["head"]
        g0 = q["hr"]; put("mal", along(g0 - dr * .22, g0 + dr) @ SC_(.62)); return dict(cam=mixc(CD, CD1, ss(i, H2 + 5, H2 + 15)), a=out)
    return loop(n, build, CD, sun=(.75, .80, .55), amb=.14, pow=3.5)

# e) 압착기: 잠수함이 들어가면 쇳덩이가 나온다
CE = ((9.4, 0, 2.5), (0, 0, 1.42), 62)
def cube(seed=1):
    nets("a", lambda p: rbox(p, I4, (.24, .24, .24), .02) - .035 * np.abs(vn(p / A_(.07, .11, .05) + seed) - .5), (-.3,) * 3, (.3,) * 3, "steel", .018); rn = random.Random(seed)
    for k in range(5): a, b = rn.uniform(-.16, .16), rn.uniform(-.16, .16); nets(f"b{k}", lambda p, a=a, b=b, k=k: ell(p, T3(.24 if k % 2 else a, a if k % 2 else .1, b if k % 2 else .24), (.022 if k % 2 else .10, .11, .09 if k % 2 else .022)) - .02 * (vn(p / .05 + k) - .5), (-.34,) * 3, (.38,) * 3, "rust", .022)
    for k in range(2): rod(f"c{k}", (.245, -.2, -.1 + .2 * k), (.245, .2, -.06 + .15 * k), .016, "gun", None, 6)
def press():
    for s in (1, -1): bx(f"f{s}", T3(0, s * .92, 1.18), (.58, .13, 1.18), "mustard", .03); bx(f"g{s}", T3(.59, s * .92, 1.18), (.02, .075, 1.05), "khaki", .01); [rod(f"h{s}{k}", (.60, s * .92, .28 + .36 * k), (.63, s * .92, .28 + .36 * k), .035, "steel", None, 8) for k in range(6)]
    bx("t", T3(0, 0, 2.42), (.62, 1.10, .17), "mustard", .03); [bx(f"z{k}", T3(.625, -.84 + .24 * k, 2.42) @ E(28, 0, 0), (.006, .055, .15), "gun", 0) for k in range(8)]; bx("b", T3(0, 0, .28), (.60, .80, .28), "gun", .02); bx("lm", T3(.2, -.75, 2.66), (.07, .07, .07), "red", .02); bx("bk", T3(-.50, 0, 1.25), (.05, .80, .95), "asph", .01)
def yard():
    """노을 진 고철 마당: 부두 마루 + 먼 땅 + 기중기와 뱃머리 그림자(벽 없음)"""
    dock(8); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith(("bw", "sk", "rf", "gl", "gv", "gh", "br", "bh"))]; bx("gd", T3(-46, 0, -.10), (41, 60, .03), "khaki", 0)
    for k, (x, y, h, s) in enumerate(((-13, -3.6, 5.2, 1), (-19, 5.6, 7.4, -1))):
        for a in (-.45, .45): rod(f"ya{k}{a}", (x, y + a, 0), (x, y + a * .5, h), .09, "gun", None, 8)
        [rod(f"yb{k}{q}", (x, y - .42 + .03 * q, h * q / 7), (x, y + .42 - .03 * q, h * (q + 1) / 7), .05, "gun", None, 6) for q in range(7)]; rod(f"yc{k}", (x, y - 1.3 * s, h - .2), (x, y + 3.6 * s, h + 1.1), .10, "gun", None, 8); rod(f"yd{k}", (x, y + 3.5 * s, h + 1.05), (x, y + 3.5 * s, h - 1.6), .03, "gun", None, 6); bx(f"ye{k}", T3(x, y + 3.5 * s, h - 1.8), (.3, .36, .22), "rust", .03); bx(f"yf{k}", T3(x, y - 1.2 * s, h - .2), (.3, .4, .3), "rust", .03)
def s_e(n=50):
    yard(); press(); bpy.data.objects.remove(bpy.data.objects["bk"]); group("half", lambda: sub_parts()); group("cb", lambda: cube(1)); group("cc", lambda: cube(5)); bx("cv", T3(1.35, 0, .16), (.80, .34, .05), "asph", .02); [rod(f"cr{k}", (.68 + .22 * k, -.36, .16), (.68 + .22 * k, .36, .16), .05, "steel", None, 10) for k in range(7)]; fix(); HIT = 15
    PILE = [(.35, 1.36, .24), (.35, 1.90, .24), (.35, 1.62, .72), (.35, 2.44, .24), (.35, 2.16, .72), (.35, 1.90, 1.20)]
    def build(p, i):
        out = {}; u = ease(max(0, min(1, i / 9))); h = ss(i, 10, HIT) if i < HIT else 1 - ss(i, HIT + 4, HIT + 11); h2 = ss(i, 30, 34) * (1 - ss(i, 37, 43)); dn = max(h ** 1.6, h2); sq = ss(i, 11.5, HIT)                                       # 잠수함이 왼쪽에서 미끄러져 들어온다(옆모습)
        top = 2.10 - 1.02 * dn; bx("ram", T3(0, 0, top), (.50, .74, .13), "steel", .02); bx("ra2", T3(.505, 0, top), (.008, .70, .045), "red", 0); [rod(f"rp{s}", (0, s * .40, top), (0, s * .40, 2.45), .085, "steel", None, 14) for s in (1, -1)]
        if i < HIT + 1:
            y = -3.0 + 3.0 * u; w = 1 - .62 * sq; M = T3(.02, y, .88 - .12 * sq) @ E(0, 0, 90) @ Matrix.Diagonal((w * .98, 1.12 + .2 * sq, 1.10 * (1 - .55 * sq), 1)); put("half", M); out["sub"] = V((.3, y, 1.1))
        if HIT <= i: f = ss(i, HIT + 5, HIT + 10); put("cb", T3(.05 + 1.35 * f, 0, .80 - .36 * f + .10 * math.sin(math.pi * f)) @ E(0, 90 * f, 0) @ SC_(1 + .18 * max(0, 1 - abs(i - HIT - 6) / 4))); out["cube"] = V((1.4, 0, .5))
        for k, (x, y, z) in enumerate(PILE):                                                            # 옆에 쌓이는 쇳덩이
            t0 = 17 + 4.2 * k; v = (i - t0) / 6
            if v < 0: continue
            v = min(1, v); b = .10 * math.sin(math.pi * min(1, max(0, (i - t0 - 6) / 4))) * (i < t0 + 10); put(("cb", "cc")[k % 2], T3(x, y, z + 2.4 * (1 - v * v) + b) @ E(0, 0, 20 * k + 60 * (1 - v)))
        M = T3(-.1 + .9, -1.62 + .0, 0) if False else None; rn = random.Random(i)
        if HIT - 1 <= i < HIT + 5: [rod(f"sk{k}", (.5 + .2 * r_, .8 * c_, .9 + .1 * k % .4), (.6 + .35 * r_, 1.15 * c_, .95 + rn.uniform(-.2, .5)), .014, "lens", .003, 5) for k, (r_, c_) in enumerate((rn.uniform(.2, 1), rn.uniform(-1, 1)) for _ in range(12))]
        out["ram"] = V((.5, 0, top)); cy = .98 * ss(i, 21, 31); out["pile"] = V((.6, 1.9, .9)); c = ((8.9, cy, .95), (0, cy, 1.50), 62); out["hz"] = HZ(c); return dict(cam=c, a=out)
    return loop(n, build, CE, sun=(-.30, .95, .36), amb=.28, pow=3.8)

# f) 양쪽 근거: 왼쪽 잠수함 위에서 경례하는 병 선장, 오른쪽 쇳덩이 더미와 어깨를 으쓱하는 작업자
CF = ((8.6, 0, 2.3), (0, 0, 1.40), 62)
def s_f(n=76):
    dock(9); group("sub", lambda: sub_parts()); group("cb", lambda: cube(1)); group("cc", lambda: cube(5)); group("bot", lambda: bottle("b", SC_(1.55), hat=True, face=True))
    for y in (-3.3, -2.2, -1.1): bx(f"ck{y}", T3(-.4, y, .22), (.44, .14, .22), "wood", .02)
    for k, (y, z) in enumerate(((1.25, .25), (1.80, .25), (2.35, .25), (2.90, .25), (1.52, .74), (2.08, .74), (2.62, .74), (1.80, 1.23), (2.35, 1.23))): o0 = set(bpy.data.objects); put(("cb", "cc")[k % 2], T3(-.45, y, z) @ E(0, 0, 7 * ((k * 3) % 5 - 2)) @ SC_(1.05))
    fix()
    def build(p, i):
        out = {}; u = ss(i, 32, 40); cy = -1.45 + 3.15 * u; c = mixc(((7.6, -1.95, 1.0), (0, -1.45, 1.20), 62), ((6.9, 1.35, 2.25), (0, 1.66, 1.36), 62), u)
        put("sub", T3(-.4, -1.75, .76 + .01 * math.sin(i * .4)) @ E(0, 0, 90) @ SC_(1.10)); j = abs(math.sin(i * .32)); B = T3(.10, -1.42, .0 + .10 * j) @ E(5 * math.sin(i * .32), 0, 0); put("bot", B); out["bot"] = B @ V((.2, 0, .9)); rn = random.Random(2)
        for s in (1, -1):                                                                                # 병 선장의 장갑손: 한 손은 경례
            a = B @ V((.05, s * .26, .92)); b = B @ V((.20, .26, 1.47)) if s > 0 else B @ V((.10, -.50, .62 + .05 * math.sin(i * .6))); m_ = B @ V((.10, s * .56, 1.10 if s > 0 else .80)); tube(f"am{s}", [a, a.lerp(m_, .5), m_, m_.lerp(b, .5), b], [.062, .060, .058, .054, .050], "denim", 10); lathe(f"cf{s}", Matrix.Translation(b.lerp(m_, .16)) @ (b - m_).to_track_quat("Z", "Y").to_matrix().to_4x4(), [(.050, -.05), (.066, -.045), (.066, .02), (.050, .025)], "mustard", 14); nets(f"gl{s}", lambda p, b=b: np.linalg.norm(p - A_(*b), axis=-1) - .075, b - V((.1, .1, .1)), b + V((.1, .1, .1)), "snow", .012)
        M = T3(.45, 1.12, 0); g = .5 + .5 * math.sin(i * .28); k = pose(head=(-2, 9 * math.sin(i * .28), -6), hl=(.22, .48, 1.02 + .10 * g), hr=(.22, -.48, 1.02 + .10 * g), el=(-.1, 1, -.5), er=(-.1, -1, -.5), gl=(.3, .6, .6), gr=(.3, -.6, .6), grip=.1); q = coat("s", k, M, top="mustard", bot="denim", hat="helm", hatc="mustard", face="none"); face(q, nm="ff", **mixf("smug", "tired", .5 + .5 * math.sin(i * .14))); out["man"] = q["head"]; out["pile"] = V((-.1, 2.08, .9)); out["sb"] = V((-.1, -2.3, .9)); return dict(cam=c, a=out)
    return loop(n, build, CF, sun=(.55, -1.0, .45), amb=.17, pow=3.4)
SHOTS = {k: (lambda f=f: (KIT.clear(), f())[1]) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f).items()}
if __name__ == "__main__": main(SHOTS)
