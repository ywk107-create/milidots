"""MD165 얼음 항공모함(1942~44년 영국 하버쿡 계획) 3D. 모두 원리 설명용 개략: 배 번호·국기·실제 휘장 없음. 바다는 2D(px_look.ocean)라 여기서는 배·땅만 만든다(물 = z 0).
샷: a 바다를 가는 얼음 항공모함과 이륙기 / b 돌아가는 비행기와 남은 화물선 / j 끝까지 날아가는 비행기 / c 에너지 상자 100대 1 / d 얼음 망치질 / e 나무 펄프 섞기 / f 파이크리트 망치질 / g 겨울 호수 모형 / h 여름 호수 모형 / i 벽 속 배관과 철 더미 / k 양팔저울
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_bergship.py <샷,…> px3/MD165 [장 번호,…]"""
from assets_px_birds import *
import assets_px_land as LD, assets_px_salute as SA
from assets_px_doll import reach
HZ = lambda cam: (lambda a, b: V((a.x + (b.x - a.x) * 9000, a.y + (b.y - a.y) * 9000, a.z)))(V(cam[0]), V(cam[1]))
ss = lambda x, a, b: ease((x - a) / (b - a)); TAU = 2 * math.pi; SC_ = lambda k: Matrix.Scale(k, 4)
def fix():
    for o in list(bpy.data.objects): o["keep_"] = 1
def boxes(nm, B, c): SA.merged(nm, B, c)                                                                # [(x,y,z,반x,반y,반z)]을 한 물체로

# ---------------- 비행기(쌍발·4발, 1940년대풍 개략) ----------------
def plane_kit(eng=2):
    """길이 약 1.5, 날개폭 약 2. 앞=+X"""
    def body():
        nets("fu", lambda p: smin(ell(p, T3(.15, 0, 0), (.62, .105, .115)), cone(p, np.array((0, 0, .01)), np.array((-.80, 0, .06)), .095, .035), .05), (-.9, -.16, -.16), (.82, .16, .18), "khaki", .018)
        for s in (1, -1):
            mesh(f"wg{s}", [(.28, 0, .02), (-.14, 0, .02), (-.02, s * 1.05, .07), (.16, s * 1.05, .07), (.26, 0, -.03), (-.12, 0, -.02), (-.02, s * 1.05, .055), (.15, s * 1.05, .055)], [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0), (4, 7, 6, 5) if s < 0 else (5, 6, 7, 4), (0, 3, 7, 4), (1, 5, 6, 2), (3, 2, 6, 7)], "uni2")
            mesh(f"tp{s}", [(-.62, 0, .07), (-.84, 0, .07), (-.80, s * .36, .08), (-.68, s * .36, .08), (-.62, 0, .05), (-.84, 0, .05), (-.80, s * .36, .065), (-.68, s * .36, .065)], [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0), (4, 7, 6, 5) if s < 0 else (5, 6, 7, 4), (0, 3, 7, 4), (1, 5, 6, 2)], "uni2")
            for k, y in enumerate((.34, .66)[:eng // 2]): nets(f"en{s}{k}", lambda p, s=s, y=y: cone(p, np.array((.34, s * y, .02)), np.array((-.06, s * y, .03)), .066, .030), (-.15, s * y - .1, -.1), (.45, s * y + .1, .12), "khaki", .014); rod(f"sp{s}{k}", (.38, s * y, .02), (.46, s * y, .02), .030, "red", .008, 10)
        mesh("fn", [(-.60, .012, .08), (-.84, .012, .08), (-.86, .010, .34), (-.74, .010, .34), (-.60, -.012, .08), (-.84, -.012, .08), (-.86, -.010, .34), (-.74, -.010, .34)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 4, 7, 3), (1, 2, 6, 5), (3, 7, 6, 2)], "khaki")
        nets("gl", lambda p: ell(p, T3(.42, 0, .075), (.15, .060, .070)), (.24, -.08, 0), (.6, .08, .17), "glass", .012); nets("ns", lambda p: np.maximum(ell(p, T3(.15, 0, 0), (.625, .108, .118)), .66 - p[..., 0]), (.6, -.1, -.1), (.8, .1, .1), "glass", .010)
    key = f"pl{eng}"; group(key, body)
    if "prp" not in KIT: group("prp", lambda: (mesh("pa", [(0, .012, .0), (0, .020, .11), (0, .002, .15), (0, -.012, 0)], [(0, 1, 2, 3)], "gun"), mesh("pb", [(0, -.012, .0), (0, -.020, -.11), (0, -.002, -.15), (0, .012, 0)], [(0, 1, 2, 3)], "gun")))
    return key
def plane(M, i, eng=2):
    put(f"pl{eng}", M)
    for s in (1, -1):
        for k, y in enumerate((.34, .66)[:eng // 2]): [put("prp", M @ T3(.435, s * y, .02) @ E(i * 77 + 90 * q, 0, 0)) for q in (0, 1)]

# ---------------- 얼음 항공모함 ----------------
def berg(L=15.0, B=3.0, H=1.25, seed=3, top=True, planes=True):
    """속이 빈 네모 기둥꼴 배(모서리를 깎음): 얼음 벽돌 줄눈·고드름·눈 덮인 갑판. 앞=+X(뱃머리 0), 물 z=0"""
    rn = random.Random(seed); bow = lambda x: 1 - .62 * max(0, (x + 2.0) / 2.0) ** 1.8; W_ = lambda x: B / 2 * bow(x)
    X_ = [-L + (L - 2) * k / 14 for k in range(15)] + [-2 + 2 * k / 8 for k in range(1, 9)]; vs, fs = [], []
    P = lambda x: [(x, -W_(x) * .95, -.02), (x, -W_(x) * .96, .0), (x, -W_(x), .22), (x, -W_(x), H - .12), (x, -W_(x) * .96, H), (x, W_(x) * .96, H), (x, W_(x), H - .12), (x, W_(x), .22), (x, W_(x) * .96, 0), (x, W_(x) * .95, -.02)]
    for x in X_: vs += P(x)
    n = 10
    for a in range(len(X_) - 1): fs += [(a * n + k, (a + 1) * n + k, (a + 1) * n + k + 1, a * n + k + 1) for k in range(n - 1)]
    fs += [tuple(range((len(X_) - 1) * n, len(X_) * n)), tuple(range(n))[::-1]]; mesh("hull", vs, fs, "ice")
    G_ = {"ice": [], "snow": [], "screen": []}; r = 0; z = .03
    while z < H - .16:                                                                                  # 옆벽 얼음 벽돌(살짝 튀어나온 판)
        h = .27; x = -L + (.35 if r % 2 else 0)
        while x < -2.05:
            w = min(rn.uniform(.62, .80), -2.0 - x)
            for s in (1, -1): G_[rn.choice(("ice", "ice", "ice", "screen", "snow"))].append((x + w / 2, s * (B / 2 + .012), z + h / 2, w / 2 - .022, .030 + rn.uniform(0, .014), h / 2 - .020))
            x += w
        for s in (1, -1):
            x = -2.0
            while x < -.02: w = .33; a = math.atan2(W_(x + w) - W_(x), w) * s; q = T3(x + w / 2, s * (W_(x + w / 2) + .012), z + h / 2) @ E(0, 0, math.degrees(a)); bx(f"bw{s}{r}{x:.2f}", q, (w / 2 - .012, .030, h / 2 - .020), rn.choice(("ice", "ice", "screen")), .008); x += w
        k = int(2 * W_(0) / .30)
        for j in range(k): y = -W_(0) + (j + .5) * 2 * W_(0) / k; bx(f"bf{r}{j}", T3(.012, y, z + h / 2), (.030, W_(0) / k - .012, h / 2 - .020), rn.choice(("ice", "screen", "ice")), .008)
        z += h; r += 1
    for c, B_ in G_.items(): B_ and boxes("bk" + c, B_, c)
    e = lambda s, x: V((x, s * (W_(x) + .03), H - .05)); E_ = [e(1, x) for x in X_[1:]] + [e(-1, x) for x in X_[1:][::-1]]
    nets("lip", lambda p: np.maximum(np.minimum.reduce([cone(p, np.array(tuple(a)), np.array(tuple(b)), .085, .085) for a, b in zip([V((-L * .62, B / 2 + .03, H - .05))] + [q for q in E_ if q.x > -L * .62] + [], [q for q in E_ if q.x > -L * .62] + [V((-L * .62, -B / 2 - .03, H - .05))])]) - .05 * (vn(p / .11) - .4), p[..., 2] - H - .03), (-L * .63, -B / 2 - .2, H - .25), (.2, B / 2 + .2, H + .1), "snow", .040)
    for s in (1, -1):
        for k in range(58):
            x = -rn.uniform(.02, L * .7); q = e(s, x); rod(f"ic{s}{k}", q + V((0, 0, -.04)), q + V((0, 0, -rn.uniform(.10, .36))), rn.uniform(.018, .034), "screen" if k % 3 else "ice", .003, 6)
    for k in range(11): y = -W_(0) + (k + .5) * 2 * W_(0) / 11; rod(f"if{k}", (.05, y, H - .09), (.05, y, H - .09 - rn.uniform(.10, .30)), .026, "screen", .003, 6)
    mesh("dk", [(x, s * W_(x) * .95, H + .035) for s in (-1, 1) for x in X_], [(k, k + 1, len(X_) + k + 1, len(X_) + k) for k in range(len(X_) - 1)], "snow")
    mesh("rw", [(x, y, H + .045) for x, y in ((-L, -.62), (-.5, -.62), (-.5, .62), (-L, .62))], [(0, 1, 2, 3)], "asph"); [bx(f"rl{k}", T3(-1.0 - 1.25 * k, 0, H + .052), (.34, .035, .004), "cream", 0) for k in range(12)]; [bx(f"rs{s}", T3(-L / 2 - .25, s * .56, H + .052), (L / 2 - .3, .018, .004), "cream", 0) for s in (1, -1)]
    if top:                                                                                             # 지휘탑·굴뚝·대공포 자리
        M = T3(-.42 * L, -1.06, H); bx("tw", M @ T3(0, 0, .26), (.62, .24, .26), "steel", .03); bx("tx", M @ T3(.18, 0, .64), (.34, .20, .14), "steel", .03); bx("tg", M @ T3(.53, 0, .66), (.012, .17, .05), "glass", 0); rod("tm", M @ V((0, 0, .7)), M @ V((0, 0, 1.5)), .020, "gun"); [rod(f"ty{k}", M @ V((0, -.24 + .05 * k, 1.05 + .2 * k)), M @ V((0, .24 - .05 * k, 1.05 + .2 * k)), .012, "gun") for k in (0, 1)]; rod("tf", M @ V((-.42, 0, .5)), M @ V((-.46, 0, .92)), .13, "steel", .11, 16); rod("tk", M @ V((-.455, 0, .88)), M @ V((-.463, 0, .95)), .135, "red", .12, 16); bx("ts", M @ T3(.1, 0, .79), (.45, .25, .03), "snow", .02)
    if planes:
        for k, (x, y, a) in enumerate(((-3.0, -1.03, 50), (-4.3, -1.03, 50), (-3.4, 1.03, -50), (-4.7, 1.03, -50), (-6.0, 1.03, -50), (-7.3, 1.03, -50))):
            if x < -L + 1: continue
            plane(T3(x, y, H + .17) @ E(0, 0, a) @ SC_(.50), 2 * k)
def wl(a=None, L=15.0, B=3.0, M=None):
    """물 닿는 선 점들(거품 자리)"""
    M = M or Matrix.Identity(4); W_ = lambda x: B / 2 * (1 - .62 * max(0, (x + 2.0) / 2.0) ** 1.8) * .98; d = {}
    for k in range(7): d[f"f{k}"] = M @ V((.03, -W_(0) + 2 * W_(0) * k / 6, 0))
    for s, n in ((1, "r"), (-1, "l")):
        for k in range(14): x = -.02 - (.25 * k if k < 9 else 2.0 + 1.1 * (k - 8)); d[f"{n}{k:02d}"] = M @ V((x, s * W_(x), 0))
    return d
def cargo(nm, M, c="red", c2="wood"):
    """화물선(개략). 길이 약 4, 앞=+X"""
    w = lambda x: .42 * (1 - max(0, (x - .9) / 1.15) ** 2) ** .5 if x > .9 else .42 * (1 - .25 * max(0, (-x - 1.5) / .5) ** 2); X_ = [-2 + .1 * k * 4.05 / 4 for k in range(41)]; sh = lambda x: .42 + .16 * max(0, x / 2) ** 2 + .07 * max(0, -x / 2) ** 2
    for z0, z1, cc, o in ((-.03, .12, "rust", 0), (.12, .99, c, .004), (.90, 1.0, "cream", .012)):
        for s in (1, -1): vs = [M @ V((x, s * (w(x) * (.86 + .14 * z) + o), z * sh(x))) for z in (z0, z1) for x in X_]; n = len(X_); mesh(f"{nm}h{s}{z0}", vs, [(k, k + 1, n + k + 1, n + k) if s < 0 else (n + k, n + k + 1, k + 1, k) for k in range(n - 1)], cc)
    mesh(nm + "d", [M @ V((x, s * w(x), sh(x) - .02)) for s in (-1, 1) for x in X_], [(k, k + 1, 41 + k + 1, 41 + k) for k in range(40)], c2); mesh(nm + "t", [M @ V((-2, s * w(-2) * (.86 + .14 * z), z * sh(-2))) for s, z in ((-1, -.03), (1, -.03), (1, 1), (-1, 1))], [(0, 1, 2, 3)], c)
    for k, (x, q) in enumerate(((1.1, "mustard"), (.62, "teal"), (-.85, "mustard"), (-1.35, "blue"))): bx(f"{nm}c{k}", M @ T3(x, 0, .52), (.20, .26, .12), q, .02); bx(f"{nm}l{k}", M @ T3(x, 0, .645), (.22, .28, .015), "khaki", .01)
    bx(nm + "b", M @ T3(-.10, 0, .66), (.34, .30, .26), "cream", .02); bx(nm + "b2", M @ T3(-.02, 0, 1.0), (.24, .32, .10), "cream", .02); [bx(f"{nm}w{k}{s}", M @ T3(.245, -.2 + .1 * k, 1.01), (.006, .034, .038), "glass", 0) for k in range(5) for s in (0,)]; [bx(f"{nm}v{k}{s}", M @ T3(-.34 + .16 * k, s * .302, .70), (.035, .006, .035), "glass", 0) for k in range(4) for s in (1, -1)]
    rod(nm + "f", M @ V((-.24, 0, .9)), M @ V((-.27, 0, 1.42)), .12, "red", .11, 16); rod(nm + "g", M @ V((-.262, 0, 1.30)), M @ V((-.272, 0, 1.45)), .125, "gun", .115, 16)
    for x in (.86, -1.1): rod(f"{nm}m{x}", M @ V((x, 0, .4)), M @ V((x, 0, 1.55)), .026, "mustard"); [rod(f"{nm}q{x}{s}", M @ V((x, 0, .65)), M @ V((x + s * .42, .0, 1.28)), .016, "mustard", .010, 6) for s in (1, -1)]
def cargo_wl(k, M): return {f"c{k}{j:02d}": M @ V((-1.95 + .165 * j * 1.45 if j < 17 else 2, (.42 * (1 - max(0, ((-1.95 + .239 * j) - .9) / 1.15) ** 2) ** .5 if -1.95 + .239 * j > .9 else .40), 0)) for j in range(17)}

# a) 첫 장면: 비스듬히 다가오는 얼음 항공모함, 머리 위로 이륙
CA = ((7.4, 4.3, 2.55), (-2.6, -.12, 1.18), 50)
def s_a(n=42):
    plane_kit(2); M0 = T3(0, .1, 0); berg(); fix()
    def build(p, i):
        i0, i = i, (i + 13) % 42; x = -8.5 + 9.5 * min(1, i / 21) ** 1.7 if i < 21 else 1.0 + .62 * (i - 21); z = 1.25 + .19 + (.035 * max(0, i - 15) ** 1.35 if i > 15 else 0); pt = -9 * ss(i, 14, 22); rl = 7 * math.sin(i * .5) * ss(i, 20, 26)
        plane(T3(x, .05 * max(0, i - 21), z) @ E(0, pt, 0) @ E(rl, 0, 0) @ SC_(.82), i)
        u = i0 / n; c = ((7.4 - .9 * u, 4.3 - .5 * u, 2.55 + .1 * u), (-2.6 + .2 * u, -.12, 1.18), 50); return dict(cam=c, a=dict(pl=V((x, 0, z)), hz=HZ(c)))
    return loop(n, build, CA, a=dict(wl(), hz=HZ(CA), deck=V((-1.5, 0, 1.3)), side=V((-2.6, 1.5, .7)), tow=V((-6.2, -1.06, 2.3))))

# b·j) 비행기가 못 닿던 바다 / 이제 닿는다
CB = ((9.2, 0, 2.5), (0, 0, 1.62), 62)
CM = [T3(-1.6, -.75, 0) @ E(0, 0, -62), T3(-5.4, 1.35, 0) @ E(0, 0, -62), T3(-8.5, -2.6, 0) @ E(0, 0, -62)]
def peri(M, up):
    rod("pr", M @ V((0, 0, 0)), M @ V((0, 0, .62 * up)), .050, "steel", None, 12); bx("ph", M @ T3(.02, 0, .62 * up + .05), (.085, .070, .070), "steel", .02); rod("pl", M @ V((.095, 0, .62 * up + .055)), M @ V((.118, 0, .62 * up + .055)), .045, "red", None, 12); bx("pc", M @ T3(.0, 0, .62 * up + .13), (.10, .08, .014), "gun", .004)
def flight(n, ok):
    plane_kit(4); fix()
    def build(p, i):
        out = {}
        for k, M in enumerate(CM): B = M @ T3(.018 * i, 0, .03 * math.sin(i * .35 + k * 2)) @ E(1.6 * math.sin(i * .3 + k), 1.1 * math.sin(i * .25 + k), 0); cargo(f"g{k}", B, ("red", "teal", "denim")[k]); out.update(cargo_wl(k, B))
        if not ok:                                                                                      # 오른쪽에서 왔다가 크게 돌아 되돌아간다
            u = ss(i, 2, 30); a = math.pi * u; y = 1.55 - 1.95 * math.sin(a) + 3.4 * max(0, u - .5); x = .6 - 2.6 * u; yaw = -90 - 180 * u; M = T3(x, y, 2.18 + .12 * math.sin(a)) @ E(0, 0, yaw) @ E(38 * math.sin(a), -3, 0) @ SC_(.86)
        else: u = i / (n - 1); M = T3(-.1, 2.6 - 5.2 * u, 2.16 + .06 * math.sin(i * .3)) @ E(0, 0, -96) @ E(13 + 4 * math.sin(i * .25), -2, 0) @ SC_(1.0)
        plane(M, i, 4); out["pl"] = M.translation; up = (.35 + .65 * ss(i, 8, 16) if not ok else 1 - 1.25 * ss(i, 12, 22)); PM = T3(-.6, .84 - .006 * i, 0) @ E(0, 0, (30 + 25 * math.sin(i * .22)) if not ok else -20 - 40 * ss(i, 4, 10)); up > .05 and peri(PM, up); out["pr"] = PM @ V((0, 0, .0)); out["prt"] = PM @ V((0, 0, .62 * max(up, 0))); return dict(a=out)
    return loop(n, build, CB, a=dict(hz=HZ(CB)))
def s_b(n=40): return flight(n, False)
def s_j(n=38): return flight(n, True)

# ---------------- 부두(실험장) 배경 ----------------
def dock(seed=2):
    rn = random.Random(seed); [bx(f"pk{k}", T3(-6.0 + .46 * k, 0, -.04 + rn.uniform(-.006, .006)), (.215, 7, .04), ("wood", "khaki")[k % 3 == 1], .012) for k in range(28)]
    SA.blocks("bw", -6.2, -7, 7, 0, 4.0, .62, .32, ("brickw",), 3, [(-3.6, -1.7, 1.3, 2.9), (1.7, 3.6, 1.3, 2.9)], gap=.012); bx("sk", T3(-6.0, 0, .22), (.10, 7, .22), "wall", .02); bx("rf", T3(-6.1, 0, 4.08), (.45, 7.2, .12), "teal", .03)
    for y in (-2.65, 2.65):
        bx(f"gl{y}", T3(-6.3, y, 2.1), (.03, .95, .8), "glass", 0); [bx(f"gv{y}{k}", T3(-6.14, y - .95 + .475 * k, 2.1), (.05, .035, .8), "cream", .005) for k in range(5)]; [bx(f"gh{y}{k}", T3(-6.14, y, 1.3 + .8 * k), (.05, .98, .035), "cream", .005) for k in range(3)]
    for k, (x, y) in enumerate(((-5.0, -3.9), (-5.2, 4.0))): nets(f"br{k}", lambda p, x=x, y=y: np.maximum(np.hypot(p[..., 0] - x, p[..., 1] - y) - .40 - .07 * np.cos((p[..., 2] - .55) * 2.2), np.abs(p[..., 2] - .55) - .55), (x - .6, y - .6, 0), (x + .6, y + .6, 1.15), "wood", .035); [rod(f"bh{k}{q}", (x, y, q), (x, y, q + .06), .475, "steel", None, 24) for q in (.22, .80)]
def coat(nm, k, M, belt=(), **w): return person(nm, k, {**dict(top="paper", bot="denim", boot="boot", hat="hair", hatc="hair", hair="wood", hand="skin", cargo=False, nape=-.15), **w}, belt, M)
# c) 에너지 상자 100대 1
CC = ((9.4, -.1, 2.0), (0, 0, 1.16), 60)
def girder(nm, M, L=.52, c="steel"): bx(nm + "a", M @ T3(0, 0, .11), (.10, L, .020), c, .006); bx(nm + "b", M @ T3(0, 0, -.11), (.10, L, .020), c, .006); bx(nm + "c", M, (.020, L, .10), c, .004)
def s_c(n=34):
    dock(); group("cb", lambda: (bx("q", I4, (.088, .088, .088), "mustard", .016), bx("r", T3(.090, 0, 0), (.004, .050, .050), "cream", 0))); fix()
    G_ = [(a, b, c) for c in range(10) for a in range(2) for b in range(5)]
    def build(p, i):
        for k in range(3): girder(f"gd{k}", T3(.95, -.78, .12 + .245 * k if k < 2 else .605) @ E(0, 0, 4 * k - 3))
        bx("ib", T3(.95, .86, .32), (.30, .46, .31), "ice", .05); bx("ib2", T3(1.255, .80, .36), (.006, .30, .17), "screen", .0); bx("is", T3(.95, .86, .635), (.27, .42, .02), "snow", .012); [rod(f"wd{k}", (1.27, .55 + .17 * k, .13 + .10 * (k % 3)), (1.27, .66 + .17 * k, .22 + .10 * (k % 3)), .008, "snow", None, 5) for k in range(4)]
        m_ = 0
        for k, (a, b, c) in enumerate(G_):
            t0 = 2 + k * .20; f = (i - t0) / 4
            if f < 0: continue
            z = .09 + .185 * c + (0 if f >= 1 else 1.6 * (1 - f) ** 2); put("cb", T3(-.45 - .185 * a, -1.16 + .185 * b, z + .0)); m_ = k + 1
        f = (i - 26) / 4; f >= 0 and put("cb", T3(.95, .86, .745 + (0 if f >= 1 else 1.8 * (1 - f) ** 2)))
        w = math.sin(i * .6); M = T3(-1.55, .30, 0); u = ss(i, 24, 29); q = coat("s", reach(pose(head=(2 - 10 * (1 - u) * ss(i, 6, 12), 3 * w, 24 * u - 24 * (1 - u) * ss(i, 2, 6))), M, hl=M @ V((.24, .46, .74 + .05 * w)) if u > .3 else None, hr=M @ V((.24, -.34, .80 + .05 * w)) if u < .3 else None), M)
        return dict(a=dict(st=V((1.05, -.78, .5)), ice=V((1.25, .86, .5)), cnt=V((-.4, -.8, 1.9)), one=V((1.0, .86, .75)), man=q["head"]))
    return loop(n, build, CC, a=dict(hz=HZ(CC)))
# d·f) 망치질
CD = ((8.0, .10, 1.55), (0, .02, 1.02), 62)
def pulpblock(nm, M, h, seed=1):
    """나무 섬유가 박힌 얼음(파이크리트)"""
    nets(nm, lambda p: rbox(p, M, h, .05) - .012 * vn(loc(p, M) / .05 + seed), M.translation - V(h) * 1.3, M.translation + V(h) * 1.3, "paper", .016); rn = random.Random(seed)
    for k in range(70):
        y, z, a = rn.uniform(-h[1] * .88, h[1] * .88), rn.uniform(-h[2] * .84, h[2] * .84), rn.uniform(0, 3.14); l = rn.uniform(.025, .06); rod(f"{nm}f{k}", M @ V((h[0] + .010, y - l * math.cos(a), z - l * math.sin(a))), M @ V((h[0] + .010, y + l * math.cos(a), z + l * math.sin(a))), .007, ("wood", "khaki")[k % 2], None, 4)
def mallet_kit():
    def f():
        rod("mh", (0, 0, 0), (0, 0, 1.02), .028, "wood", .024, 10); rod("mk", (-.19, 0, 1.02), (.19, 0, 1.02), .135, "steel", None, 20); [rod(f"mr{s}", (s * .17, 0, 1.02), (s * .21, 0, 1.02), .147, "gun", None, 20) for s in (1, -1)]
    group("mal", f)
ANG = lambda i, hit=13: -52 + 8 * math.sin(i * .5) - 16 * ss(i, 4, 9) if i < 9 else -60 + 150 * min(1, ((i - 9) / (hit - 9)) ** 1.8)
def hammer(n, pyk):
    dock(5); mallet_kit(); HIT = 13; BX = V((.10, .52, .0)); bx("st", T3(.10, .52, .22), (.34, .50, .22), "wood", .03); [bx(f"sb{k}", T3(.445, .52, .10 + .24 * k), (.012, .49, .025), "steel", .004) for k in (0, 1)]; fix(); rn = random.Random(7)
    SH = [(rn.uniform(-.22, .22), rn.uniform(-.34, .34), rn.uniform(-.20, .22), rn.uniform(.06, .15), rn.uniform(0, 360), rn.uniform(-1, 1), rn.uniform(-1.5, 1.5), rn.uniform(.8, 2.3)) for _ in range(34)]
    def build(p, i):
        M = T3(-.30, -.62, 0) @ E(0, 0, 62); a = ANG(i, HIT)
        if i >= HIT: a = 88 - (62 * math.sin(math.pi * .5 * min(1, (i - HIT) / 5)) if pyk else 0) + (5 * math.sin((i - HIT) * 2.6) * max(0, 1 - (i - HIT) / 14) if pyk else 2 * ss(i, HIT, HIT + 3)) + (40 * ss(i, 24, 30) if pyk else 0)
        top = V((.06, .52, .985 if pyk or i < HIT else .62)); piv = V((-.02, -.44, .84)); d = V((.06, 0, 0)) + V((0, math.sin(R(a)), math.cos(R(a)))); d = d.normalized(); g0 = piv - d * .04
        lb = 10 * ss(a, 10, 90) - 10 * ss(-a, 20, 60); vib = .018 * math.sin(i * 3.1) * (pyk and HIT <= i < HIT + 9)
        k = reach(pose(hip=(lb, 0, 0), chest=(lb * .6, 0, 0), head=(4 - lb * .4, 0, -14 - 26 * (i > HIT + 3)), fl=(.18, .15, .09), fr=(-.14, -.16, .09), el=(.0, 1, -.5), er=(.0, -1, -.5)), M, hl=g0 + d * .30 + V((0, 0, vib)), hr=g0 + d * .08 + V((0, 0, vib))); q = coat("s", k, M, hat="cap", hatc="denim")
        Mm = along(g0 + V((0, 0, vib)), g0 + d); put("mal", Mm @ E(0, 0, 90)); C = T3(.10, .52, .70); h = (.27, .42, .255)
        if pyk: pulpblock("pb", C, h); i >= HIT and nets("dt", lambda p: ell(p, T3(.10, .50, .965), (.085, .085, .02)), (-.05, .35, .9), (.25, .65, 1.02), "wood", .010)
        elif i < HIT: bx("ib", C, h, "ice", .05); bx("ic", C @ T3(h[0] + .003, -.05, .03), (.004, .26, .14), "screen", 0); [rod(f"ig{k}", C @ V((h[0] + .010, -.30 + .15 * k, -.16 + .06 * (k % 3))), C @ V((h[0] + .010, -.20 + .15 * k, -.05 + .06 * (k % 3))), .008, "snow", None, 5) for k in range(4)]; bx("is", C @ T3(0, 0, h[2]), (.24, .39, .012), "snow", .008)
        else:
            t = (i - HIT + 1) / 12
            for k, (x, y, z, r, a0, vx, vy, vz) in enumerate(SH):
                px_, py, pz = .10 + x + (vx * .9 + .7) * t, .52 + y * (1 + .6 * min(t, 1)) + vy * t, .70 + z + vz * t - 3.6 * t * t; on = abs(px_ - .10) < .40 and abs(py - .52) < .55; fl = (.44 if on else 0) + r * .5
                if pz < fl: pz = fl; q_ = 1
                mesh(f"sd{k}", [T3(px_, py, pz) @ E(a0 + 200 * min(t, .6) * vx, a0 * 2, a0 + 120 * min(t, .6)) @ V(v) * 1.0 for v in ((r, 0, 0), (-r * .5, r * .7, 0), (-r * .6, -r * .6, .1 * r), (0, .1 * r, r * .8), (.1 * r, 0, -r * .7))], [(0, 1, 3), (1, 2, 3), (2, 0, 3), (1, 0, 4), (2, 1, 4), (0, 2, 4)], ("ice", "screen", "ice", "snow")[k % 4])
        return dict(a=dict(hit=V((.12, .50, .98)), blk=V((.38, .62, .72)), man=q["head"]))
    return loop(n, build, CD, a=dict(hz=HZ(CD)))
def s_d(n=28): return hammer(n, False)
def s_f(n=32): return hammer(n, True)
# e) 물 86 + 펄프 14
CE = ((8.5, 0, 2.85), (0, .0, 1.24), 62)
def s_e(n=30):
    """통 속 물에 나무 펄프를 붓고 → 얼어서 덩어리로 들어 올린다"""
    dock(6); rn = random.Random(3); c = V((.35, .05, 0)); MT = T3(*c); bx("tb", MT @ T3(0, 0, .12), (.42, .62, .03), "steel", .01)
    for s in (1, -1): bx(f"tx{s}", MT @ T3(s * .41, 0, .36), (.022, .62, .26), "steel", .01); bx(f"ty{s}", MT @ T3(0, s * .61, .36), (.42, .022, .26), "steel", .01); bx(f"tz{s}", MT @ T3(s * .425, 0, .62), (.035, .65, .022), "gun", .006); bx(f"tv{s}", MT @ T3(0, s * .625, .62), (.44, .035, .022), "gun", .006)
    for a in (-.45, 0, .45): bx(f"tr{a}", MT @ T3(.437, a, .36), (.014, .03, .24), "gun", .004)
    bx("stp", T3(-.80, .05, .10), (.32, .75, .10), "wood", .02); PP_ = [(rn.uniform(-.1, .1), rn.uniform(-.16, .16), rn.uniform(0, 9), rn.uniform(0, 6.28), rn.uniform(.03, .05)) for _ in range(80)]; fix()
    def build(p, i):
        fz = ss(i, 16, 20); up = ss(i, 20, 27); pr = ss(i, 1, 4) * (1 - ss(i, 14, 17)); M = T3(-.78, .05, .20); bk = V((-.20, .05, 1.02 + .12 * pr - .22 * up)); tilt = 100 * pr
        q = coat("s", reach(pose(hip=(6, 0, 0), head=(16 - 30 * up, 0, 0), el=(-.1, 1, -.4), er=(-.1, -1, -.4)), M, hl=bk + V((0, .19, 0)), hr=bk + V((0, -.19, 0))), M, hat="hair")
        if i < 18 or True:
            B = Matrix.Translation(bk) @ E(0, tilt, 0) @ T3(0, 0, -.14); m_ = 18; vs = [B @ V((r * math.cos(6.2832 * k / m_), r * math.sin(6.2832 * k / m_), z)) for z, r in ((0, .13), (.28, .17), (.28, .150), (.04, .115)) for k in range(m_)]; mesh("bk", vs, [(a * m_ + k, a * m_ + (k + 1) % m_, a * m_ + m_ + (k + 1) % m_, a * m_ + m_ + k) for a in range(3) for k in range(m_)] + [tuple(range(m_))[::-1]], "teal", True)
        for k, (x, y, t0, a, l) in enumerate(PP_):                                                        # 쏟아지는 펄프 조각
            t = (i - 3 - t0) / 12
            if 0 <= t < .45 and i < 16: P = V((bk.x + .20 + .35 * t + x * .5, .05 + y, 1.18 - .2 * t - 3.2 * t * t)); P.z > .5 and rod(f"pc{k}", P, P + V((l * math.cos(a), l * .6, l * math.sin(a))), .016, ("paper", "khaki", "wood")[k % 3], .012, 5)
        z = .50 + .03 * ss(i, 4, 14)
        if fz < .5:
            nets("wa", lambda p: np.maximum(np.maximum(np.abs(p[..., 0] - c.x) - .39, np.abs(p[..., 1] - c.y) - .59), np.abs(p[..., 2] - .32) - (z - .32) - .015 * np.sin(p[..., 1] * 16 + i * .9) * np.sin(p[..., 0] * 13 - i * .6)), (c.x - .42, c.y - .62, .14), (c.x + .42, c.y + .62, .62), "water", .030)
            for k in range(int(70 * ss(i, 5, 15))): a, r, h = rn.random(), 0, 0; u, v, w = (k * .618) % 1, (k * .414 + .1) % 1, k * 1.7; P = V((c.x - .33 + .66 * u, c.y - .52 + 1.04 * v, z + .018 + .01 * math.sin(i * .8 + k))); rod(f"fl{k}", P, P + V((.05 * math.cos(w), .05 * math.sin(w), 0)), .015, ("paper", "khaki", "wood")[k % 3], None, 5)
        else:
            C = T3(c.x, c.y, .36 + .62 * up) @ E(0, 0, 6 * math.sin(i * .3) * up); pulpblock("pb", C, (.34, .52, .20), 3); [rod(f"rp{s}", C @ V((0, s * .30, .20)), V((c.x, c.y, 2.6)), .016, "gun", None, 6) for s in (1, -1)]
            if up > .1: [rod(f"dr{k}", (c.x - .2 + .1 * k, c.y - .4 + .2 * k, max(.4, .62 * up + .1 - .09 * ((i + k) % 5))), (c.x - .2 + .1 * k, c.y - .4 + .2 * k, max(.45, .62 * up + .16 - .09 * ((i + k) % 5))), .012, "water", .003, 5) for k in range(5)]
        return dict(a=dict(tub=MT @ V((.45, .3, .35)), blk=V((c.x + .34, c.y + .3, .36 + .62 * up)), bk=bk))
    return loop(n, build, CE, a=dict(hz=HZ(CE)))

# g·h) 캐나다 호수의 시험 모형(약 18 x 9 m, 얼음 덩이 + 냉각관 + 지붕)
CG = ((13.0, -1.2, 2.5), (0, 0, 1.62), 58)
def rockies(snow):
    def h(X, Y): return -1.2 + .44 * np.clip((-X - 13) / 15, 0, 1.2) ** 1.1 * (5.5 + 8.5 * (1 - np.abs(2 * LD.fb(X * .045 + 3, Y * .060, 11) - 1)) ** 2.2 + 2.2 * LD.fb(X * .3, Y * .3, 5, 3))
    fn = lambda x, y: np.where(h(x, y) + 1.2 * (LD.fb(x * .5, y * .5, 9) - .5) > (.2 if snow else 3.1), 0, np.where(h(x, y) > (-.9 if snow else .9), 1, 2)); LD.ground(h, (-46, -11), (-40, 40), (fn, ["snow", "rock", "snow" if snow else "uni"]), 190, 260, "mt", 1.0, -11)
    rn = random.Random(4)
    for k in range(34): y = -17 + k * 1.03 + rn.uniform(-.3, .3); x = -11.8 - rn.uniform(0, 2.4); LD.pine(x, y, -.2, rn.uniform(1.9, 3.1), 400 + k, "grass" if k % 2 else "uni2", snow, 6)
def model(cut=0.0, snow=True, lid=True):
    """시험 모형: x 앞쪽 단면이 열려 벽 속 관이 보인다"""
    B = []; rn = random.Random(6); hx, hy, hz = 1.35, 2.25, 1.35
    for z in range(4):
        for y in range(8): w = 2 * hy / 8; B.append((hx, -hy + (y + .5) * w, .04 + (z + .5) * .33, .10 + rn.uniform(0, .02), w / 2 - .016, .150))
        for x in range(5): w = 2 * hx / 5; [B.append((-hx + (x + .5) * w, s * hy, .04 + (z + .5) * .33, w / 2 - .016, .10 + rn.uniform(0, .02), .150)) for s in (1, -1)]
    return B, (hx, hy, hz)
def s_lake(n, summer):
    rockies(not summer); B, (hx, hy, hz) = model()
    if summer: mesh("bkd", [(-11.2, -40, -.05), (-10.6, -40, -.05), (-10.6, 40, -.05), (-11.2, 40, -.05)], [(0, 1, 2, 3)], "uni")
    else:
        LD.ground(lambda X, Y: (LD.fb(X * .4, Y * .4, 3) - .5) * .08 - .02, (-13, 9), (-15, 15), "snow", 190, 200, "ice0"); bx("hole", T3(2.55, 1.55, .035), (.70, .78, .02), "water", 0); [LD.stone(2.55 + .78 * math.cos(k * .55) * (1 + .12 * (k % 2)), 1.55 + .86 * math.sin(k * .55), .05, .11, 700 + k, "snow") for k in range(12)]
    OP = lambda b: summer and b[0] > hx - .05 and abs(b[1]) < 1.15 and b[2] < 1.2                                                                       # 여름 장면은 앞벽을 열어 속 관을 보여 준다
    boxes("ib", [b for k, b in enumerate(B) if not OP(b) and k % 3], "ice"); boxes("ic", [b for k, b in enumerate(B) if not OP(b) and not k % 3], "screen"); bx("in", T3(-.1 if not summer else -.60, 0, .66), (hx - .15 if not summer else .72, hy - .15, .64), "ice" if not summer else "denim", .01); bx("fl", T3(0, 0, .02), (hx + .25, hy + .25, .05), "wood", .01)
    for y in (-hy - .16, -1.18, 1.18, hy + .16): bx(f"ps{y}", T3(hx + .15, y, .82), (.05, .05, .82), "wood", .008)
    bx("bm", T3(hx + .15, 0, 1.56), (.05, hy + .22, .06), "wood", .008)
    if summer:
        bx("rm", T3(.75, 0, .66), (.50, 1.12, .62), "ice", .0); rm = bpy.data.objects["rm"]; rm.hide_render = True
        for s in (-1, 1): bx(f"jw{s}", T3(.85, s * 1.13, .68), (.50, .04, .64), "ice", .005)
        bx("jb", T3(.22, 0, .68), (.03, 1.12, .64), "screen", 0); bx("jf", T3(.85, 0, .07), (.60, 1.12, .03), "snow", 0)
        for k in range(6): y = -.92 + .368 * k; rod(f"pv{k}", (.42, y, .08), (.42, y, 1.34), .062, "steel", None, 12); [rod(f"pz{k}{q}", (.42, y, q), (.42, y, q + .05), .078, "snow", None, 12) for q in (.35, .72, 1.08)]
        rod("ph", (.42, -1.05, 1.30), (.42, 1.05, 1.30), .062, "steel", None, 12); rod("pg", (.42, -1.05, .16), (.42, 1.05, .16), .062, "steel", None, 12)
    R_ = [(hx + .5, 1.60), (0, 2.42), (-hx - .5, 1.60)]
    for (x0, z0), (x1, z1) in zip(R_, R_[1:]): mesh(f"rf{x0}", [(x0, -hy - .45, z0), (x0, hy + .45, z0), (x1, hy + .45, z1), (x1, -hy - .45, z1), (x0, -hy - .45, z0 + .07), (x0, hy + .45, z0 + .07), (x1, hy + .45, z1 + .07), (x1, -hy - .45, z1 + .07)], [(4, 5, 6, 7), (3, 2, 1, 0), (0, 1, 5, 4), (1, 2, 6, 5), (3, 0, 4, 7)], "steel" if summer else "snow")
    if summer: [mesh(f"rc{k}", [(hx + .5, y - .025, 1.70), (hx + .5, y + .025, 1.70), (0, y + .025, 2.52), (0, y - .025, 2.52)], [(0, 1, 2, 3)], "gun") for k in range(15) for y in (-hy - .38 + .375 * k,)]
    for s in (-1, 1): mesh(f"gb{s}", [(hx + .1, s * (hy + .1), 1.60), (-hx - .1, s * (hy + .1), 1.60), (0, s * (hy + .1), 2.36)], [(0, 1, 2)], "wood")
def s_g(n=32):
    """겨울: 얼음을 잘라 밀어 모형을 쌓는다"""
    s_lake(n, False); rn = random.Random(5); [bx(f"xb{k}", T3(x, y, z) @ E(0, 0, a), (.20, .26, .17), ("ice", "screen")[k % 2], .02) for k, (x, y, z, a) in enumerate(((3.1, -2.2, .20, 12), (3.0, -1.55, .20, -8), (3.05, -1.9, .55, 20), (2.0, 2.9, .2, 30)))]; rod("sw", (3.45, 2.2, .1), (3.75, 2.55, 1.0), .018, "wood"); fix()
    def build(p, i):
        out = {}; y = .62 - .045 * i
        for j, (x, s) in enumerate(((2.25, 0),)):
            M = T3(3.35, y + .62, .03) @ E(0, 0, -90); k = walk((i / 12 * .9) % 1, hands=False, lean=16); k = reach({**k, "el": (0, 1, -.4), "er": (0, -1, -.4)}, M, hl=V((3.52, y + .18, .56)), hr=V((3.18, y + .18, .56))); q = person("w0", k, dict(top="red", bot="denim", hat="beanie", hatc="mustard", hand="glove", cargo=False, nape=-.16), ("scarf",), M, puff=.2); bx("bk", T3(3.35, y - .10, .28), (.25, .27, .25), "ice", .03); bx("bks", T3(3.35, y - .10, .535), (.22, .24, .012), "snow", .008); out["w"] = q["head"]
        a = math.sin(i * .5); M = T3(2.05, -1.15, .03) @ E(0, 0, 176); k = reach(pose(head=(-8, 0, 0), hip=(6, 0, 0), el=(0, 1, 0), er=(0, -1, 0)), M, hl=V((1.72, -1.28, .84 + .05 * a)), hr=V((1.72, -1.02, .84 + .05 * a))); q = person("w1", k, dict(top="teal", bot="denim", hat="beanie", hatc="red", hand="glove", cargo=False, nape=-.16), (), M, puff=.2); bx("bu", T3(1.62, -1.15, .96 + .05 * a), (.15, .24, .15), "screen", .03)
        return dict(a=out)
    return loop(n, build, CG, a=dict(hz=HZ(CG), top=V((1.5, 0, 2.1)), side=V((1.6, .9, .9))))
def s_h(n=42):
    """여름: 지붕 아래 얼음은 그대로. 냉각기는 겨우 1마력 → 말이 들여다본다"""
    s_lake(n, True); LD.ground(lambda X, Y: -.30 + .62 * np.clip((X - 2.3 + .35 * np.sin(Y * .9)) / 1.0, 0, 1) + (LD.fb(X * 2, Y * 2, 3) - .5) * .05, (1.9, 9), (-9, 9), "uni", 120, 240, "sh"); rn = random.Random(6); LD.tufts("tf", [(rn.uniform(3.4, 6.4), rn.uniform(-3.6, 3.6), .30) for _ in range(240)], .16, "canopy2", 8, 5); [nets(f"fw{k}", lambda p, x=x, y=y: np.linalg.norm(p - np.array((x, y, .46)), axis=-1) - .035, (x - .05, y - .05, .40), (x + .05, y + .05, .52), ("mustard", "red", "cream")[k % 3], .012) for k, (x, y) in enumerate((rn.uniform(3.6, 5.6), rn.uniform(-2.6, 2.6)) for _ in range(24))]
    M = T3(1.72, -1.72, .06); bx("mt", M @ T3(.25, 0, .36), (.24, .30, .26), "teal", .04); rod("mw", M @ V((.49, 0, .40)), M @ V((.56, 0, .40)), .17, "gun", None, 20); rod("mx", M @ V((.3, .12, .6)), M @ V((.3, .12, .86)), .030, "steel"); rod("mp", M @ V((.2, .3, .5)), (1.25, -1.0, .30), .045, "steel", None, 10); bx("mb", M @ T3(.25, 0, .08), (.30, .36, .05), "wood", .01); fix()
    HM = lambda i: T3(4.1, 1.50 - .035 * min(i, 24), .30) @ E(0, 0, -112) @ SC_(.74)
    def build(p, i):
        nod = .05 * math.sin(i * .45) + .10 * ss(i, 24, 28) * math.sin(i * .9); SA.horse("h", HM(i), "teal", "khaki", nod); [rod(f"sp{k}", T3(2.29, -1.72, .46) @ E(i * 48 + 60 * k, 0, 0) @ V((0, 0, .02)), T3(2.29, -1.72, .46) @ E(i * 48 + 60 * k, 0, 0) @ V((0, 0, .15)), .018, "cream", None, 6) for k in range(6)]
        return dict(a=dict(h=HM(i) @ V((.9, 0, 1.75)), mot=V((2.28, -1.72, .48)), ice=V((1.45, 1.6, .8)), pipe=V((.5, .2, .9))))
    return loop(n, build, CG, a=dict(hz=HZ(CG), top=V((1.5, 0, 2.1))))

# i) 진짜 크기로 키우면: 벽 속 배관 → 철 더미
CI = ((11.6, .0, 2.3), (0, .0, 1.40), 60)
def s_i(n=46):
    """왼쪽 얼음 선체 단면에 관이 하나씩 꽂히고, 오른쪽 철 더미는 작은 강철 항공모함보다 높아진다"""
    dock(8); M = T3(.0, -.98, .10); O, I_ = .86, .52; z0 = .98
    for s in (1, -1): bx(f"sw{s}", M @ T3(0, s * (O + I_) / 2, z0), (.55, (O - I_) / 2, O), "ice", .05); bx(f"sz{s}", M @ T3(0, 0, z0 + s * (O + I_) / 2), (.55, O, (O - I_) / 2), "ice", .05)
    for s in (1, -1): bx(f"sk{s}", M @ T3(0, s * (O + .035), z0), (.56, .030, O + .03), "wood", .008); bx(f"sl{s}", M @ T3(0, 0, z0 + s * (O + .035)), (.56, O + .06, .030), "wood" if s < 0 else "snow", .008)
    bx("bkp", M @ T3(-.5, 0, z0), (.04, I_, I_), "denim", 0); [bx(f"cr{s}", M @ T3(0, s * .6, .03), (.5, .10, .09), "wood", .01) for s in (1, -1)]
    SL = [M @ V((.0, y, z)) for y, z in [(s * .69, .45 + .215 * k) for s in (-1, 1) for k in range(6)] + [(-.42 + .21 * k, z0 + s * .69) for s in (-1, 1) for k in range(5)]]
    plane_kit(2); P0 = T3(.15, .98, .05)
    put("pl2", M @ T3(-.05, -.12, .70) @ E(0, 0, 18) @ SC_(.44)); S_ = P0 @ T3(.95, -.1, .0)
    fix(); rn = random.Random(9); HP = []; rows = [7, 7, 6, 6, 5, 5, 4, 4, 3, 3, 2, 1]; z = .10
    for r, c in enumerate(rows): HP += [(.98 + (k - (c - 1) / 2) * .185, .085 + r * .152, rn.uniform(-.05, .05), rn.uniform(-2, 2)) for k in range(c)]
    def build(p, i):
        for k, q in enumerate(SL):
            t = (i - 2 - k * .62) / 4
            if t > 0: d = 1.5 * (1 - min(1, t)) ** 2; rod(f"sp{k}", q + V((-.45 + d, 0, 0)), q + V((.60 + d, 0, 0)), .050, "steel", None, 12); rod(f"se{k}", q + V((.595 + d, 0, 0)), q + V((.606 + d, 0, 0)), .032, "gun", None, 12); t >= 1 and rod(f"sf{k}", q + V((.555, 0, 0)), q + V((.580, 0, 0)), .068, "snow", None, 12)
        m_ = 0
        for k, (y, zz, dx, a) in enumerate(HP):
            t = (i - 8 - k * .56) / 4
            if t > 0: f = 0 if t >= 1 else 1.9 * (1 - t) ** 2; B = T3(-.35 + dx, y, zz + f) @ E(0, 0, a); rod(f"hp{k}", B @ V((-.7, 0, 0)), B @ V((.7, 0, 0)), .078, "steel", None, 12); rod(f"hq{k}", B @ V((.698, 0, 0)), B @ V((.708, 0, 0)), .052, "gun", None, 12); m_ = max(m_, zz + .08 if t >= 1 else 0)
        w = math.sin(i * .5); SM = T3(1.35, 1.0, .10) @ E(0, 0, 90); ship("ss", SM, .46); return dict(a=dict(pipe=SL[9] + V((.62, 0, 0)), heap=V((.3, 1.0, m_)), top=V((.3, 1.0, 1.95)), ss=V((1.45, 1.1, .32)), hull=M @ V((.56, 0, 1.9)), core=M @ V((.3, 0, 1.0))))
    return loop(n, build, CI, a=dict(hz=HZ(CI)))
def ship(nm, M, k=1.0):
    """작은 강철 항공모함 모형(비교용 개략). 길이 2.9k, 앞=+X"""
    M = M @ SC_(k); w = lambda x: .25 * (1 - max(0, (x - .7) / .8) ** 2) ** .5 if x < 1.5 else 0; X_ = [-1.4 + .0725 * j for j in range(41)]
    for z0, z1, c in ((0, .10, "rust"), (.10, .36, "steel")): [mesh(f"{nm}{s}{z0}", [M @ V((x, s * w(x) * (.75 + .25 * z / .36), z)) for z in (z0, z1) for x in X_], [(j, j + 1, 42 + j, 41 + j) for j in range(40)], c) for s in (1, -1)]
    bx(nm + "d", M @ T3(0, 0, .39), (1.52, .33, .030), "asph", .02); [bx(f"{nm}r{j}", M @ T3(-1.2 + .4 * j, 0, .423), (.11, .016, .003), "cream", 0) for j in range(7)]; bx(nm + "i", M @ T3(.1, -.25, .55), (.22, .07, .14), "steel", .01); bx(nm + "j", M @ T3(.16, -.25, .74), (.11, .06, .06), "steel", .01); rod(nm + "m", M @ V((.1, -.25, .78)), M @ V((.1, -.25, 1.08)), .016, "gun")

# k) 양팔저울: 왼쪽 안 녹은 얼음배, 오른쪽 철관과 빈 자리
CK = ((9.0, 0, 1.92), (0, 0, 1.24), 60)
def s_k(n=48):
    """끝내 기울지 않고 흔들리는 저울"""
    dock(4); plane_kit(2); bx("bs", T3(0, 0, .10), (.34, .52, .10), "wood", .03); bx("bt", T3(0, 0, .24), (.24, .38, .05), "mustard", .02); rod("pl", (0, 0, .28), (0, 0, 2.02), .065, "mustard", .045, 16); nets("kn", lambda p: np.linalg.norm(p - np.array((0, 0, 2.10)), axis=-1) - .11, (-.13, -.13, 1.96), (.13, .13, 2.24), "mustard", .014)
    o0 = set(bpy.data.objects); berg(7.0, 3.0, 1.25, 3); bpy.context.view_layer.update(); S_ = [o for o in bpy.data.objects if o not in o0 and not o.get("keep_")]
    keep("mini", S_); fix()
    def build(p, i):
        a = 7.5 * math.sin(TAU * p) + 2.2 * math.sin(TAU * p * 3); A_ = T3(.03, 0, 2.02) @ E(a, 0, 0); rod("bm", A_ @ V((0, -.84, 0)), A_ @ V((0, .84, 0)), .042, "mustard", None, 12); out = {}
        for s, nm in ((-1, "l"), (1, "r")):
            t = A_ @ V((0, s * .80, 0)); sw = 2.0 * math.sin(TAU * p * 2 + s); c = t + V((.03 * math.sin(TAU * p * 2), 0, -1.16)); [rod(f"c{nm}{k}", t, c + V((.40 * math.cos(x), .44 * math.sin(x), .06)), .011, "gun", None, 6) for k, x in enumerate((.5, 2.6, 4.7))]; rod(f"p{nm}", c, c + V((0, 0, .05)), .46, "mustard", .50, 28); rod(f"q{nm}", c + V((0, 0, .045)), c + V((0, 0, .055)), .46, "copper" if "copper" in S.M else "rust", None, 28); out[f"p{nm}"] = c
            if s < 0:
                put("mini", Matrix.Translation(c + V((.10, .40, .10))) @ E(0, 0, 70) @ SC_(.125)); nets("wt", lambda p: np.maximum(np.hypot(p[..., 0] - c.x, p[..., 1] - c.y) - .43, np.abs(p[..., 2] - c.z - .085) - .03 - .010 * np.sin(p[..., 1] * 30 + i * .8)), c + V((-.46, -.46, .0)), c + V((.46, .46, .16)), "water", .020)
            else:
                for k, (y, z) in enumerate(((-.27, .11), (-.09, .11), (.09, .11), (.27, .11), (-.18, .262), (0, .262), (.18, .262), (-.09, .415), (.09, .415))): B = Matrix.Translation(c + V((0, y, z))); rod(f"t{k}", B @ V((-.27, 0, 0)), B @ V((.30, 0, 0)), .082, "steel", None, 12); rod(f"u{k}", B @ V((.298, 0, 0)), B @ V((.306, 0, 0)), .055, "gun", None, 12)
        M = T3(-1.15, 0, 0); q = coat("s", reach(pose(head=(-4, 7 * math.sin(TAU * p), -20 * math.sin(TAU * p)), er=(.2, -1, -.5)), M, hr=M @ V((.34, -.07, .86)), hl=M @ V((.24, -.02, .62))), M); out["man"] = q["head"]; return dict(a=out)
    return loop(n, build, CK, a=dict(hz=HZ(CK)))
SHOTS = {k: (lambda f=f: (KIT.clear(), f())[1]) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i, j=s_j, k=s_k).items()}   # 장면이 바뀌면 부품 묶음도 새로
if __name__ == "__main__": main(SHOTS)
