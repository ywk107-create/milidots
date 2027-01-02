"""MD171 섬으로 변장한 소해함(1942년 아브라함 크레인선) 3D. 배·섬·정찰기는 모두 개략이고 국기·번호·휘장이 없다. 정찰기 그림자는 편 파일이 2D로 얹는다.
물은 재질 "water" 판(z 0)으로 깔아 그림자만 받고, 편 파일이 그 자리를 2D 물결로 바꾼다. 앞=+X(뱃머리), 카메라가 +X에 있으면 화면 오른쪽=+Y.
샷: a 저녁 바다를 가는 '섬' / c 나뭇가지 꽂기·위장색 칠 / d 위에서 본 배와 정찰기 그림자 / e 나뭇잎 사이 숨죽인 얼굴과 요리사 / f 달밤 항해 / g 1번 근거(섬 옆에 숨기 → 시든 가지 갈기) / h 2번 근거(맨몸으로 전속력) / j 잎을 날리며 큰 바다로 / i 고민하는 선장 / k 지도용 작은 배 8방향 / m0·m1 지도
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_isleship.py <샷,…> px3/MD171 [장 번호,…]   ·   지도: … mil/assets_px_isleship.py map px3/MD171"""
import sys, json, os
import numpy as np
LANDF = "mil/data/java_australia_land.json"
def use_map():
    """공용 지도 코드에 자바~호주 해안선(Natural Earth 1:10m)과 이 바다의 산줄기 개략을 끼운다"""
    import assets_px_map as MP
    MP._P[:] = [np.array(p, float) for p in json.load(open(os.path.join(MP.ROOT, LANDF)))["polys"] if len(p) > 2]
    MP.RIDGE = [(1.1, .30, [(105.6, -6.7), (107.6, -7.1), (109.2, -7.25), (110.4, -7.5), (112.0, -7.9), (113.0, -8.0), (114.1, -8.1)]), (.9, .16, [(115.1, -8.35), (115.5, -8.35)]), (1.1, .16, [(116.45, -8.42), (116.5, -8.42)]), (.9, .2, [(117.0, -8.7), (118.0, -8.3), (118.8, -8.6)]), (.6, .25, [(119.3, -9.6), (120.4, -10.0)]), (.8, .2, [(120.2, -8.6), (121.6, -8.7), (122.8, -8.4)]), (.9, .9, [(112, 1), (115, 1.5), (116, 4)]), (1.0, .8, [(119.5, -3), (120.2, -1), (122, -3.5)]), (.5, 1.0, [(117.5, -22.5), (119.5, -23)]), (.28, 1.6, [(118, -30), (121, -27), (125, -24)]), (.35, .8, [(126, -16.5), (128, -17)]), (.9, .5, [(102, -3), (104, -5)])]
    return MP
if __name__ == "__main__" and sys.argv[1] == "map":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); MP = use_map(); o = os.path.abspath(sys.argv[2])
    MP.render("m0", o, (115.9, -8.55), 9.6, 62, 0, 50, 1.0, 1100); MP.render("m1", o, (114.2, -17.2), 33, 66, 0, 50, 1.0, 1200); sys.exit()
from assets_px_bergship import *
from assets_px_face import face, FACES
from assets_px_colafleet import mixf, mixc, hop, lathe, A_, wline
import assets_px_people as Q
Q.S.M.update(leafa=(.05, .35, .04), leafb=(.14, .50, .05), leafc=(.02, .17, .04), wilt=(.52, .34, .08), sand=(.90, .74, .44))
GREEN, WILT = ("leafa", "leafb", "leafc", "leafa"), ("wilt", "khaki", "wood", "wilt")
# ---------------- 나무·섬 ----------------
def leaves(name, c, r, seed, n=500, cols=GREEN, size=.17, lo=-.35):
    """잎을 하나하나 붙인 덤불"""
    rn = random.Random(seed)
    for j, col in enumerate(dict.fromkeys(cols)):
        vs, fs = [], []
        for _ in range(n // len(set(cols))):
            a, b = rn.uniform(0, TAU), math.asin(rn.uniform(lo, 1)); d = V((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))); k = rn.uniform(.76, 1.08) - .10 * (col == "leafc"); p = V((c[0] + d.x * r[0] * k, c[1] + d.y * r[1] * k, c[2] + d.z * r[2] * k)); s_ = size * rn.uniform(.6, 1.25)
            u = (d.cross(V((rn.uniform(-1, 1), rn.uniform(-1, 1), rn.uniform(-1, 1))))).normalized(); w = d.cross(u); t = (u + d * rn.uniform(-.1, .7)).normalized(); i = len(vs); vs += [p, p + t * s_ * .5 + w * s_ * .30, p + t * s_ * 1.1, p + t * s_ * .5 - w * s_ * .30]; fs.append((i, i + 1, i + 2, i + 3))
        mesh(f"{name}{j}", vs, fs, col)
def clump(c, r, seed, n=420, cols=GREEN, size=.17):
    """속이 찬 덤불: 어두운 덩어리 + 잎"""
    nets(f"cl{seed}", lambda p: ell(p, T3(*c), tuple(x * .86 for x in r)) - .10 * min(r) * (vn(p / (.5 * min(r)) + seed) - .5), tuple(a - b * 1.1 for a, b in zip(c, r)), tuple(a + b * 1.1 for a, b in zip(c, r)), cols[2], .07 * max(r)); leaves(f"lv{seed}", c, r, seed, n, cols, size)
def palm(h, seed, cols=("leafa", "leafb"), at=(0, 0, 0), tag=""):
    """야자나무: 밑동이 원점"""
    rn = random.Random(seed); b = V((rn.uniform(-.14, .14), rn.uniform(-.14, .14), 0)) * h; pt = [V(at) + b * (u / 6) ** 2 + V((0, 0, h * u / 6)) for u in range(7)]
    for u in range(6): rod(f"pt{tag}{u}", pt[u], pt[u + 1], h * (.040 - u * .003), "khaki" if u % 2 else "wood", h * (.034 - u * .003), 8)
    t = pt[-1]
    for k in range(11):
        a = k * .571 + rn.uniform(-.2, .2); L_ = h * .48 * rn.uniform(.85, 1.15); d = V((math.cos(a), math.sin(a), 0)); s = V((-d.y, d.x, 0)); v = []
        for u in range(6): q = u / 5; c = t + d * L_ * q + V((0, 0, L_ * (.46 * q - .85 * q * q))); ww = L_ * .15 * math.sin(math.pi * min(1, q + .12)) ** .6 if q < .99 else .004; v += [c + s * ww - V((0, 0, ww * .6)), c, c - s * ww - V((0, 0, ww * .6))]
        mesh(f"fr{tag}{k}", v, [f for u in range(5) for f in ((u * 3, u * 3 + 1, u * 3 + 4, u * 3 + 3), (u * 3 + 1, u * 3 + 2, u * 3 + 5, u * 3 + 4))], cols[k % 3 > 0])
    for k in range(3): nets(f"co{tag}{k}", lambda p, k=k: np.linalg.norm(p - np.array(t) - h * A_(.05 * math.cos(k * 2.1), .05 * math.sin(k * 2.1), -.04), axis=-1) - .040 * h, tuple(x - .12 * h for x in t), tuple(x + .12 * h for x in t), "wood", .016 * h)
def isle(R_=3.0, H_=1.5, seed=1, trees=9, cl=10):
    """작은 섬: 모래밭 → 풀 → 바위 높낮이 + 야자·덤불"""
    n = 96; s = np.linspace(-R_ * 1.25, R_ * 1.25, n); X, Y = np.meshgrid(s, s, indexing="ij"); nz = S.noise2(X * 1.1 / R_ * 3 + 7 * seed, Y * 1.1 / R_ * 3 + 3, seed); n2 = S.noise2(X * 3.2 + 5, Y * 3.2 + seed, seed + 4); r = np.hypot(X, Y * 1.25) / R_ + (nz - .5) * .55; u = np.clip(1 - r, -.3, 1); Z = np.where(u > 0, .16 * np.clip(u / .16, 0, 1) + H_ * np.clip((u - .14) / .86, 0, 1) ** 1.15 * (.75 + .5 * nz) + .16 * (n2 - .5) * np.clip(u * 4, 0, 1), u * 1.2); hf = lambda x, y: float(Z[int(np.clip(round((x + R_ * 1.25) / (2.5 * R_) * (n - 1)), 0, n - 1)), int(np.clip(round((y + R_ * 1.25) / (2.5 * R_) * (n - 1)), 0, n - 1))]); gx, gy = np.gradient(Z, s[1] - s[0]); sl = np.hypot(gx, gy)
    F = {}
    for i in range(n - 1):
        for j in range(n - 1):
            z = Z[i:i + 2, j:j + 2].max()
            if z < -.06: continue
            F.setdefault("sand" if z < .20 else "wall" if sl[i, j] > .95 else "leafc" if n2[i, j] < .45 else "leafa", []).append((i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1))
    vs = [(float(a), float(b), float(c)) for a, b, c in zip(X.ravel(), Y.ravel(), Z.ravel())]
    for c, f in F.items():
        ix = sorted({v for q in f for v in q}); mp = {v: k for k, v in enumerate(ix)}; mesh("is" + c, [vs[v] for v in ix], [tuple(mp[v] for v in q) for q in f], c, c == "sand")
    rn = random.Random(seed); k = 0
    while k < cl:
        a, q = rn.uniform(0, TAU), rn.uniform(.05, .68) * R_; x, y = q * math.cos(a), q * math.sin(a) / 1.25
        if hf(x, y) < .22: k += .2; continue
        rr = rn.uniform(.30, .52); k += 1; clump((x, y, hf(x, y) + rr * .35), (rr, rr, rr * .8), int(seed * 100 + k), 150, GREEN, .20)
    for j in range(trees): a, q = TAU * j / trees + rn.uniform(-.3, .3), rn.uniform(.25, .74) * R_; x, y = q * math.cos(a), q * math.sin(a) / 1.25; z = hf(x, y); z > .08 and palm(rn.uniform(1.0, 1.6), seed * 10 + j, at=(x, y, z - .03), tag=f"_{j}_")
def branch(h=.95, seed=1, cols=GREEN):
    """꽂는 나뭇가지: 밑동이 원점"""
    rn = random.Random(seed); rod("st", (0, 0, -.12), (.02, .01, h * .8), .022, "wood", .012, 7)
    for j in range(4): a = j * 2.4; z = h * (.30 + .14 * j); rod(f"sb{j}", (.01, 0, z), (.01 + .17 * math.cos(a), .17 * math.sin(a), z + .15), .012, "wood", .007, 6)
    leaves("bl", (0, 0, h * .66), (.24, .26, h * .36), seed, 110, cols, .19, -1)
# ---------------- 배(길이 5.2) ----------------
LS, BS = 5.2, 1.16
WB = lambda x: BS / 2 * (1 - max(0, (x - .5) / 2.1) ** 2.1) ** .6 if x < 2.6 else 0
SHR = lambda x: .48 + .32 * max(0, x / 2.6) ** 2
def ship():
    """소형 소해함: 회색 선체·조타실·굴뚝·돛대·뒤 갑판 윈치. 번호·국기 없음"""
    X_ = [-LS / 2 + LS * j / 44 for j in range(45)]; n = len(X_); fx = lambda x, z: x + (.16 * z if x > 2.2 else 0)
    for z0, z1, c in ((-.30, .14, "asph"), (.14, .90, "steel"), (.90, 1.0, "wall")):
        for s in (1, -1): mesh(f"h{s}{z0}", [(fx(x, z), s * (WB(x) * (.82 + .18 * z) + (.012 if z0 == .90 else 0)), z * SHR(x)) for z in (z0, z1) for x in X_], [(j, j + 1, n + 1 + j, n + j) if s < 0 else (n + j, n + 1 + j, j + 1, j) for j in range(n - 1)], c)
    mesh("dk", [(fx(x, 1), s * WB(x) * .97, SHR(x) - .09) for s in (-1, 1) for x in X_], [(j, j + 1, n + 1 + j, n + j) for j in range(n - 1)], "wood"); mesh("tr", [(-LS / 2, s * WB(-2) * (.82 + .18 * z), z * .48) for s, z in ((-1, -.3), (1, -.3), (1, 1), (-1, 1))], [(0, 1, 2, 3)], "steel")
    bx("d0", T3(.30, 0, .62), (.92, .40, .22), "steel", .02); bx("d1", T3(.30, 0, .85), (.95, .43, .018), "asph", .004); bx("br", T3(.78, 0, 1.05), (.34, .36, .20), "wall", .02); bx("bt", T3(.78, 0, 1.27), (.40, .42, .022), "steel", .006)
    [bx(f"bw{k}", T3(1.122, -.25 + .125 * k, 1.11), (.006, .046, .062), "glass", 0) for k in range(5)]; [bx(f"bs{s}{k}", T3(.60 + .18 * k, s * .361, 1.11), (.060, .006, .062), "glass", 0) for s in (1, -1) for k in range(3)]
    for s in (1, -1):
        for k in range(4): rod(f"po{s}{k}", (-.35 + .36 * k, s * .395, .66), (-.35 + .36 * k, s * .412, .66), .048, "mustard", None, 12); rod(f"pg{s}{k}", (-.35 + .36 * k, s * .40, .66), (-.35 + .36 * k, s * .418, .66), .034, "glass", None, 12)
        for k in range(6): rod(f"hp{s}{k}", (-1.8 + .55 * k, s * (WB(-1) * .9), .30), (-1.8 + .55 * k, s * (WB(-1) * .955), .30), .042, "gun", None, 12)
        q = V((2.15, s * (WB(2.15) + .0), .50)); rod(f"an{s}", q, q + V((.05, s * .05, -.20)), .020, "gun", None, 8); rod(f"ab{s}", q + V((-.07, s * .05, -.17)), q + V((.16, s * .05, -.19)), .022, "gun", None, 8)
    rod("fu", (-.28, 0, .80), (-.34, 0, 1.52), .17, "steel", .15, 20); rod("fb", (-.325, 0, 1.34), (-.335, 0, 1.46), .163, "asph", .160, 20); rod("fc", (-.338, 0, 1.50), (-.342, 0, 1.54), .135, "gun", .13, 20)
    rod("ms", (.36, 0, 1.2), (.32, 0, 2.15), .026, "gun"); rod("my", (.33, -.32, 1.82), (.33, .32, 1.82), .014, "gun"); [rod(f"mw{s}", (.33, s * .30, 1.82), (-.9, s * .1, .9), .006, "gun", None, 4) for s in (1, -1)]
    rod("gp", (1.62, 0, .55), (1.62, 0, .74), .085, "steel", .06, 14); rod("gb", (1.55, 0, .78), (2.12, 0, .86), .026, "gun", .020, 10); bx("gs", T3(1.66, 0, .80), (.022, .13, .10), "steel", .01)
    rod("wd", (-1.5, -.24, .58), (-1.5, .24, .58), .13, "khaki", None, 16); [rod(f"we{s}", (-1.5, s * .24, .58), (-1.5, s * .28, .58), .17, "steel", None, 16) for s in (1, -1)]; [rod(f"ga{s}", (-2.25, s * .34, .40), (-2.35, s * .26, 1.05), .030, "steel") for s in (1, -1)]; rod("gt", (-2.35, -.26, 1.05), (-2.35, .26, 1.05), .030, "steel")
def paintjob():
    """뱃전에 칠한 위장색 얼룩"""
    rn = random.Random(5)
    for k in range(22): x = -2.35 + .215 * k; s = (1, -1)[k % 2]; z = rn.uniform(.20, .34) + .1 * max(0, x / 2.6); y = s * WB(x) * .93; nets(f"cp{k}", lambda p, x=x, y=y, z=z, k=k: ell(p, T3(x, y, z), (.27, .050, .13)) - .05 * (vn(p / .10 + k) - .5), (x - .40, y - .12, .04), (x + .40, y + .12, z + .26), ("leafc", "leafa", "khaki", "leafc")[k // 2 % 4], .030)
CL = [((-2.15, 0, .70), (.52, .58, .40)), ((-1.45, .0, .88), (.62, .62, .58)), ((-.55, .05, 1.08), (.62, .60, .66)), ((.25, 0, 1.22), (.46, .58, .52)), ((1.62, 0, .78), (.56, .44, .34)), ((-1.0, .52, .55), (.60, .18, .26)), ((-1.0, -.52, .55), (.60, .18, .26)), ((.35, .50, .60), (.62, .16, .24)), ((.35, -.50, .60), (.62, .16, .24))]
PL = [(-2.0, .15, .80, 1.35, 3), (-1.45, -.18, 1.1, 1.75, 7), (-.75, .12, 1.45, 1.45, 11), (-.1, -.12, 1.5, 1.15, 5), (1.55, .05, .85, .95, 9)]
def kit(wilt=False):
    group("ship", ship); group("pj", paintjob)
    for k, (c, r) in enumerate(CL): group(f"cg{k}", lambda: clump(c, r, 20 + k, int(520 * r[0] / .5))); wilt and group(f"cw{k}", lambda: clump(c, r, 20 + k, int(420 * r[0] / .5), WILT))
    for k, (x, y, z, h, s) in enumerate(PL): group(f"pg{k}", lambda: palm(h, s)); wilt and group(f"pw{k}", lambda: palm(h, s, ("wilt", "khaki")))
def put_ship(M, green=True, sway=0.0, wilt=0.0):
    """배 + 변장. wilt 0~1 = 시든 정도(뒤에서부터)"""
    put("ship", M)
    if not green: return
    put("pj", M)
    for k in range(len(CL)): put(f"cw{k}" if wilt > (k + .5) / len(CL) else f"cg{k}", M)
    for k, (x, y, z, h, s) in enumerate(PL): a = sway * math.sin(k * 1.7 + sway * 0) ; put(f"pw{k}" if wilt > (k + .5) / len(PL) else f"pg{k}", M @ T3(x, y, z) @ E(2.2 * sway * math.sin(k), 3 * sway * math.cos(k * 1.3), 0))
def sea_(): mesh("sea", [(-500, -500, 0), (500, -500, 0), (500, 500, 0), (-500, 500, 0)], [(0, 1, 2, 3)], "water")
CAPT = dict(top="denim", bot="denim", boot="boot", hat="cap", hatc="snow", hair="hair", cargo=False)
CREW = dict(top="snow", bot="denim", boot="boot", hat="bucket", hatc="cream", hair="hair", cargo=False)
def foot(M, n=10):
    """거품 자리: 뱃전 w0·w1(00 배꼬리→13 뱃머리), 뒤로 퍼지는 물길 v0·v1"""
    o = M.translation; G_ = T3(o.x, o.y, 0) @ E(0, 0, math.degrees(M.to_euler().z)) @ SC_(M.to_scale().x); out = wline(LS * .97, BS * .96, G_, "w", 14)
    out.update({f"v{s}{j:02d}": G_ @ V((-LS / 2 - .75 * j, (1 if s else -1) * (.34 + .13 * j), 0)) for s in (0, 1) for j in range(n)}); return out
# a) 저녁 바다, 섬이 간다
CA, CA2 = ((12.2, -6.6, 2.05), (.1, .15, 1.42), 60), ((10.4, -5.2, 2.15), (.75, .10, 1.55), 66)
def s_a(n=42):
    kit(); group("i1", lambda: isle(3.4, 1.9, 2, 9, 10)); sea_(); put("i1", T3(-17, 9.5, 0) @ E(0, 0, 40) @ SC_(1.5)); put("i1", T3(-30, -3.0, 0) @ E(0, 0, 200) @ SC_(1.9)); fix()
    def build(p, i):
        x = -1.5 + 1.9 * i / 41; M = T3(x, 0, -.02 + .035 * math.sin(i * .42)) @ E(1.8 * math.sin(i * .33), -1.4 * math.sin(i * .42 + .6), 0); put_ship(M, True, math.sin(i * .5)); u = hop(i, 7, 12, 1.5) if i >= 7 else 0; y = 24 * math.sin(i * .30)
        up = person("c", pose(head=(0, 0, y), hl=(.24, .12, 1.34), hr=(.24, -.12, 1.34), el=(.1, 1, -.2), er=(.1, -1, -.2)) if i < 24 else pose(head=(0, 0, -30), hr=(.10, -.34, 1.55), er=(0, -1, .1), hl=(.1, .28, .86)), CAPT, (), M @ T3(.62, 0, 1.26 - 1.2 * (1 - u)) @ E(0, 0, -20) @ SC_(.62)); return dict(a={**foot(M), "cap": up["head"]}, cam=mixc(CA, CA2, ss(i, 4, 41)))
    return loop(n, build, CA, a=dict(hz=HZ(CA)), sun=(.62, .80, .50), amb=.20, pow=3.2)
# c) 나뭇가지 꽂고 위장색 칠하기(갑판 위)
CC, CC2 = ((5.4, 1.1, 1.75), (0, .05, 1.34), 62), ((4.7, -.5, 1.65), (.1, -.10, 1.42), 60)
BR = [(3, .55, -1.06, 1.03, 10), (7, .55, .06, 1.03, -5), (11, .55, -.88, 1.03, 6), (15, .55, .16, 1.03, 6), (19, .55, -1.24, 1.03, 14)] + [(5 + int(1.7 * k), -.95 - .25 * (k % 2), -1.15 + .22 * k, 1.25 + .30 * math.sin(k * 1.9), (-12, 9, 4)[k % 3]) for k in range(12)]
def s_c(n=50):
    sea_(); mesh("fl", [(-3, -4, .0), (.9, -4, .0), (.9, 4, .0), (-3, 4, .0)], [(0, 1, 2, 3)], "wood"); [bx(f"bu{k}", T3(.62, -2.1 + .6 * k, .52), (.035, .292, .52), "steel", .012) for k in range(8)]; bx("bc", T3(.62, 0, 1.05), (.075, 2.5, .035), "wall", .01); [rod(f"rv{k}{j}", (.64, -2.35 + .2 * k, .12 + .78 * j), (.668, -2.35 + .2 * k, .12 + .78 * j), .014, "asph", None, 6) for k in range(25) for j in (0, 1)]
    bx("hs", T3(-1.9, -.6, 1.2), (.5, 1.5, 1.2), "steel", .03); bx("hr", T3(-1.9, -.6, 2.43), (.6, 1.6, .04), "asph", .01); [bx(f"hw{k}", T3(-1.39, -1.6 + .55 * k, 1.75), (.012, .19, .22), "glass", .01) for k in range(5)]; rod("fu", (-2.3, .6, 2.2), (-2.4, .6, 4.1), .50, "steel", .46, 24); rod("fb", (-2.37, .6, 3.3), (-2.385, .6, 3.65), .49, "asph", .485, 24); rod("ma", (-1.2, 1.35, 0), (-1.25, 1.35, 4.4), .05, "gun")
    for k in range(16): a = -1.3 + .18 * k; tube(f"nt{k}", [(-1.36, a, 2.36), (-1.10, a + .05 * math.sin(k), 1.7), (-.98, a + .08, 1.0), (-.95, a, .1)], [.011] * 4, "web", 5)
    for k in range(8): z = .25 + .28 * k; tube(f"nh{k}", [(-1.36 + .42 * (1 - z / 2.5) ** .6, -1.35 + .5 * j, z + .05 * math.sin(k + j)) for j in range(7)], [.011] * 7, "web", 5)
    group("bra", lambda: branch(.95, 2)); group("brb", lambda: branch(.80, 5)); group("twg", lambda: branch(.42, 8)); group("pat", lambda: nets("p", lambda p: ell(p, T3(0, 0, 0), (.05, .25, .19)) - .10 * (vn(p / .13) - .5), (-.12, -.45, -.36), (.12, .45, .36), "leafc", .022)); group("pat2", lambda: nets("p", lambda p: ell(p, T3(0, 0, 0), (.05, .20, .24)) - .10 * (vn(p / .13 + 7) - .5), (-.12, -.40, -.40), (.12, .40, .40), "leafa", .022)); group("bru", lambda: (rod("a", (0, 0, 0), (.0, 0, .34), .022, "wood", None, 8), bx("b", T3(0, 0, .38), (.03, .085, .05), "steel", .006), bx("c", T3(0, 0, .47), (.028, .085, .06), "leafa", .01))); group("buc", lambda: (rod("a", (0, 0, 0), (0, 0, .24), .11, "steel", .14, 18), rod("b", (0, 0, .225), (0, 0, .245), .125, "leafa", None, 18))); fix()
    PT = [(9 + 2.6 * k, .70, 1.45 - .33 * k + .1 * (k % 2), (.70, .34, .58)[k % 3]) for k in range(9)]
    def build(p, i):
        for k, (a, x, y, z, r) in enumerate(BR):
            if i >= a: u = hop(i, a, a + 4, 2.4); put("bra" if k % 2 else "brb", T3(x, y, z + .32 * (1 - u)) @ E(r + 3 * math.sin(i * .5 + k), 4 * math.sin(i * .4 + k * 2), 50 * k) @ SC_((.35 + .65 * u) * (.74 if x > 0 else 1)))
        for k, (a, x, y, z) in enumerate(PT):
            if i >= a: u = min(1, (i - a) / 3); put("pat" if k % 2 else "pat2", T3(x - .03, y, z) @ SC_(.2 + .8 * u))
        nx = next((b for b in BR[:5] if b[0] > i - 1), None); ph = ss(i, nx[0] - 3, nx[0]) if nx else 0; MA = T3(.0, -.42 + .06 * math.sin(i * .3), .05) @ E(1.5 * math.sin(i * .6), 0, 6)
        hand = V((.50, nx[2], 1.40 - .28 * ph)) if nx else None; k = pose(hip=(4, 0, 0), chest=(4, 0, 0), head=(-2, 0, 8 * math.sin(i * .25)), hl=(.20, .30, .95), hr=(.20, -.30, .95)); k = reach(k, MA, **({"hr": hand} if nx[2] < -.4 else {"hl": hand})) if nx else {**k, **pose(hip=(0, 0, 0), chest=(-3, 0, 0), head=(-4, 0, 6), hl=(.12, .40, .98), hr=(.12, -.40, .98), el=(0, 1, .3), er=(0, -1, .3))}
        q = person("s", k, {**CREW, "face": "none"}, (), MA); face(q, nm="f", **(FACES["glare"] if i < 20 else mixf("glare", "smug", ss(i, 20, 25)))); nx and put("brb", T3(*hand) @ E(6, -8, 40) @ SC_(.74) @ T3(0, 0, .05))
        for j in range(3): (i >= 26 + 4 * j) and put("twg", q["Mh"] @ SC_(q["U"]) @ T3(-.02, (-.14, .14, .0)[j], .20) @ E((28, -28, 0)[j], 0, 60 * j) @ SC_(1.05 * hop(i, 26 + 4 * j, 30 + 4 * j, 2.4)))
        b = min(PT, key=lambda c: abs(c[0] - i)); MB = T3(.10, .62, -.02) @ E(0, 0, -6); ha = V((.80, b[2] * .4 + .30, 1.12 + .14 * math.sin(i * 1.1))); r = person("t", reach(pose(hip=(8, 0, 0), chest=(8, 0, 0), head=(6, 0, 10)), MB, hl=ha, hr=V((.45, .36, 1.12))), {**CREW, "top": "blue"}, (), MB); put("bru", T3(*ha) @ E(0, 150, 0)); put("buc", T3(.46, 1.02, 1.085))
        return dict(a=dict(head=q["head"], tip=V((.55, -.2, 1.9))), cam=mixc(CC, CC2, ss(i, 6, 44)))
    return loop(n, build, CC, a=dict(hz=HZ(CC)), sun=(.80, .62, .70), amb=.20, pow=3.2)
# d) 위에서 본 배와 그림자
CD, CD2 = ((6.2, -.4, 16.5), (.35, .1, 0), 62), ((5.0, .2, 14.4), (.25, .3, 0), 62)
SUND = V((.62, .62, .78)).normalized()
def shade_plane(x, y, r, k=1.5, z=9.0):
    """그림자가 (x, y)에 떨어지게 정찰기를 해 쪽 하늘에 놓는다(화면 밖)"""
    put("pl2", T3(x + SUND.x / SUND.z * z, y + SUND.y / SUND.z * z, z) @ E(0, 0, r) @ SC_(k))
def s_d(n=30):
    kit(); plane_kit(2); group("i1", lambda: isle(3.6, 1.7, 3, 11, 13)); group("i2", lambda: isle(1.5, .7, 6, 4, 4)); sea_(); put("i1", T3(-.6, -3.3, 0) @ E(0, 0, 70)); put("i2", T3(-4.4, 2.6, 0)); put("i2", T3(3.9, 2.9, 0) @ E(0, 0, 120) @ SC_(.7)); fix()
    def build(p, i):
        M = T3(.25, .75, .02 * math.sin(i * .4)) @ E(.8 * math.sin(i * .4), 0, 3) @ SC_(.86); put_ship(M, True, math.sin(i * .4)); u = i / 29; return dict(a=dict(ship=M @ V((0, 0, 1)), bow=M @ V((2.4, 0, .6)), sh=V((4.3 - 8.0 * u, -3.4 + 7.2 * u, 0))), cam=mixc(CD, CD2, ss(i, 0, 29)))
    return loop(n, build, CD, sun=tuple(SUND), amb=.22, pow=3.2)
# e) 나뭇잎 사이
CE, CE2 = ((5.9, -.5, 1.30), (0, 0, 1.56), 62), ((5.3, .45, 1.42), (0, .08, 1.55), 61)
def s_e(n=40):
    sea_(); bx("fl", T3(-.6, 0, -.03), (1.3, 3.4, .03), "wood", 0); [bx(f"bu{k}", T3(.74, -2.4 + .6 * k, .02), (.035, .292, .62), "steel", .012) for k in range(9)]; bx("bc", T3(.74, 0, .66), (.07, 2.8, .035), "wall", .01); [rod(f"rv{k}{j}", (.76, -2.5 + .2 * k, -.45 + .92 * j), (.790, -2.5 + .2 * k, -.45 + .92 * j), .014, "asph", None, 6) for k in range(26) for j in (0, 1)]
    for k, (y, z, c) in enumerate(((-.95, .25, "leafa"), (-.35, -.05, "leafc"), (.25, .30, "leafa"), (.75, -.02, "khaki"), (1.15, .32, "leafc"), (-.75, -.35, "leafc"), (.35, -.42, "leafa"))): nets(f"pt{k}", lambda p, y=y, z=z, k=k: ell(p, T3(.77, y, z), (.05, .26, .20)) - .10 * (vn(p / .13 + k) - .5), (.64, y - .46, z - .38), (.90, y + .46, z + .38), c, .022)
    for k in range(7): clump((.42 + .06 * (k % 2), -1.15 + .38 * k, .74 + .05 * (k % 3)), (.24, .32, .24), 40 + k, 190, GREEN, .21)
    for k in range(6): clump((-.75, -1.3 + .52 * k, 1.85 + .30 * (k % 2)), (.34, .44, .55), 50 + k, 420, GREEN, .16)
    for s in (-1, 1): clump((.30, s * 1.06, 1.60), (.24, .24, .55), 60 + s, 190, GREEN, .21)
    group("twg", lambda: branch(.42, 8)); group("toq", lambda: nets("t", lambda p: smin(ell(p, T3(0, 0, .30), (.24, .25, .13)) - .02 * np.cos(9 * np.arctan2(p[..., 1], p[..., 0])), cone(p, A_(0, 0, .08), A_(0, 0, .24), .205, .20), .04), (-.34, -.34, .0), (.34, .34, .50), "snow", .018)); group("pot", lambda: (rod("a", (0, 0, 0), (0, 0, .24), .19, "steel", .20, 24), rod("b", (0, 0, .235), (0, 0, .25), .18, "mustard", None, 24), [rod(f"h{s}", (0, s * .2, .17), (0, s * .27, .17), .022, "gun", None, 8) for s in (1, -1)])); fix()
    def build(p, i):
        u = i / 24; SH = V((1, .15, 1.55)); sd = V((.70, .45, .72)).normalized(); P0 = V((0.1, -2.6 + 5.2 * u, 1.5)); lk = (-.032 + .064 * min(1, u), .024); ck = ss(i, 22, 26); breath = .006 * math.sin(i * .7); out = {}
        for k, (x, y, z, w, nm) in enumerate(((.0, .0, .12, CAPT, "shock"), (-.14, -.56, .02, CREW, "sad"), (-.10, .56, .0 - .55 * (1 - hop(i, 20, 25, 1.5) if i >= 20 else 1), {**CREW, "hat": "hair"}, "smug"))):
            M = T3(x, y, z + breath * (k + 1)); hd = (-9 * (1 - ck) * (k < 2), 0, (-16 + 32 * min(1, u)) * (1 - ck) * (k < 2) + (26, 34, -18)[k] * ck); kk = pose(head=hd, hl=(.20, .17, 1.24), hr=(.20, -.17, 1.24), el=(.1, 1, -.5), er=(.1, -1, -.5)) if k == 2 else pose(head=hd, hl=(.1, .28, .9), hr=(.1, -.28, .9)) if k == 0 else pose(head=hd, hl=(.20, .05, 1.30), hr=(.21, -.05, 1.30), el=(.1, 1, -.5), er=(.1, -1, -.5))
            q = person(f"p{k}", kk, {**w, "face": "none"}, (), M); HM = q["Mh"] @ SC_(q["U"]); out[f"h{k}"] = q["head"]
            if k == 2: face(q, nm="f2", **mixf("smug", "shock", ss(i, 30, 33))); put("toq", HM @ T3(0, 0, .03)); PM_ = T3(*((q["hl"] + q["hr"]) / 2 + V((.10, 0, -.10)))) @ E(0, 0, 0) @ SC_(.82); put("pot", PM_); out["pot"] = PM_ @ V((0, 0, .3))
            else: face(q, nm=f"f{k}", look=lk if ck < .5 else (.034, 0), **(FACES[nm] if ck < .01 else mixf(nm, "glare", ck))); [put("twg", HM @ T3(-.02, (-.13, .13)[j], .19) @ E((26, -26)[j], 0, 70 * j) @ SC_(1.0)) for j in (0, 1)]
        return dict(a=out, cam=mixc(CE, CE2, ss(i, 12, 32)))
    return loop(n, build, CE, a=dict(hz=HZ(CE)), sun=(.70, .45, .72), amb=.17, pow=3.3)
# f) 달밤 항해
CF, CF2 = ((10.8, 7.6, 1.25), (-.1, -.1, 1.55), 58), ((9.6, 7.6, 1.15), (.35, -.1, 1.50), 58)
def s_f(n=42):
    kit(); group("i1", lambda: isle(3.4, 1.9, 2, 9, 10)); sea_(); put("i1", T3(-16, -15, 0) @ E(0, 0, 30) @ SC_(1.9)); put("i1", T3(-28, 1.5, 0) @ E(0, 0, 210) @ SC_(1.5)); fix()
    def build(p, i):
        M = T3(-1.3 + 1.9 * i / 41, 0, .035 * math.sin(i * .40)) @ E(2.0 * math.sin(i * .30), -1.6 * math.sin(i * .40 + .6), 0); put_ship(M, True, math.sin(i * .45)); y = 34 * math.sin(i * .17)
        q = person("c", pose(head=(0, 0, 30 + y), hr=(.27, -.05, 1.42), er=(.1, -1, .1), hl=(.08, .28, .86)), CAPT, (), M @ T3(.62, 0, 1.27) @ E(0, 0, 20) @ SC_(.62)); r = person("d", pose(head=(0, 0, 15 - y), hl=(.34, .12, .95), hr=(.34, -.12, .95)), CREW, (), M @ T3(2.05, 0, .58) @ E(0, 0, 25) @ SC_(.56)); return dict(a={**foot(M), "cap": q["head"]}, cam=mixc(CF, CF2, ss(i, 0, 41)))
    return loop(n, build, CF, a=dict(hz=HZ(CF)), sun=(-.35, .90, .62), amb=.10, pow=3.4)
# g) 1번 근거: 숨기 → 시든 가지 갈기
CG, CG2 = ((4.2, -16.5, 2.5), (.1, 0, 1.55), 58), ((4.4, -9.8, 2.3), (-.30, .0, 1.82), 56)
def s_g(n=44):
    kit(True); plane_kit(2); group("i1", lambda: isle(4.2, 2.3, 4, 11, 14)); sea_(); put("i1", T3(-1.2, 7.6, 0) @ E(0, 0, 15) @ SC_(1.25)); group("bra", lambda: branch(.95, 2)); fix()
    def build(p, i):
        M = T3(0, 0, .02 * math.sin(i * .4)) @ E(.9 * math.sin(i * .35), 0, 0); w = ss(i, 19, 29) * 1.05; put_ship(M, True, math.sin(i * .4), w); out = foot(M); u = i / 20
        if i < 22: x, y = -7 + 15 * u, -1.5 + 1.0 * u; sd = V((.55, -.50, .78)).normalized(); put("pl2", T3(x + sd.x / sd.z * 14, y + sd.y / sd.z * 14, 14) @ SC_(2.0))
        for k, (x, y, z, r, a) in enumerate(((-1.30, -.50, .46, -80, 22), (.62, .0, 1.27, -95, 20))):
            uu = hop(i, a, a + 5, 1.4) if i >= a else 0
            if not uu: continue
            t = i * .95 + k * 2; q = person(f"p{k}", pose(head=(-4, 0, 14 * math.sin(t * .6)), chest=(0, 6 * math.sin(t), 0), hl=(.12, .47, 1.42 + .10 * math.sin(t)), hr=(.12, -.47, 1.42 - .10 * math.sin(t)), el=(0, 1, .1), er=(0, -1, .1)), {**(CREW, CAPT)[k], "face": "none"}, (), M @ T3(x, y, z - .9 * (1 - uu)) @ E(0, 0, r) @ SC_(.80)); face(q, ("tired", "sad")[k], nm=f"f{k}"); out[f"h{k}"] = q["head"]
            [put("bra", T3(*q[h]) @ E((-20, 20)[j] + 8 * math.sin(t), 0, 90 * j) @ SC_(.72)) for j, h in enumerate(("hl", "hr"))]
        rn = random.Random(4); vs, fs = [], []
        for j in range(34):
            a = 20 + rn.uniform(0, 20); x, y, z = rn.uniform(-2.5, 1.9), -rn.uniform(.5, .9), rn.uniform(.9, 2.4); t = (i - a) / 10; ph = rn.uniform(0, 6)
            if 0 < t < 1 and z - 1.9 * t > 0: c = V((x + .18 * math.sin(i * .6 + ph), y - .5 * t, z - 1.9 * t)); m_ = (T3(*c) @ E(i * 31 + 60 * j, i * 23, 40 * j)); k0 = len(vs); vs += [m_ @ V(v) for v in ((-.10, 0, 0), (0, .045, 0), (.10, 0, 0), (0, -.045, 0))]; fs.append((k0, k0 + 1, k0 + 2, k0 + 3))
        vs and mesh("fall", vs, fs, "wilt"); return dict(a=out, cam=mixc(CG, CG2, ss(i, 15, 27)))
    return loop(n, build, CG, a=dict(hz=HZ(CG)), sun=(.55, -.50, .78), amb=.20, pow=3.2)
# h) 2번 근거: 맨몸으로 전속력, 그림자가 따라온다
CH, CH2 = ((11.6, -6.8, 5.6), (-.3, .25, 1.05), 54), ((9.8, -5.4, 6.4), (-.3, .35, 1.20), 50)
def s_h(n=44):
    kit(); plane_kit(2); sea_(); fix()
    def build(p, i):
        M = T3(-.6 + .9 * ss(i, 0, 18), 0, .05 + .05 * math.sin(i * .9)) @ E(1.8 * math.sin(i * .6), -3.5 - 1.6 * math.sin(i * .9), 0); put_ship(M, False); out = foot(M)
        u = max(0, (i - 20) / 23); sd = V((.55, .62, .78)).normalized(); x, y = -9.5 + 10.8 * u, 2.2 - 1.9 * u
        b = ss(i, 22, 26); q = person("c", pose(head=(-6 * b, 0, 14 * math.sin(i * .9) * b), chest=(8 - 10 * b, 0, 0), hr=(.44 - .30 * b, -.20 - .16 * b, 1.22 + .36 * b), er=(0, -1, .1), hl=(.10, .28 + .08 * b, .90 + .68 * b), el=(0, 1, .1)), {**CAPT, "face": "none"}, (), M @ T3(.66, 0, 1.28) @ E(0, 0, -22) @ SC_(.86)); face(q, nm="f", **mixf("smug", "shock", b)); out["cap"] = q["head"]
        return dict(a=out, cam=mixc(CH, CH2, ss(i, 18, 32)))
    return loop(n, build, CH, a=dict(hz=HZ(CH)), sun=(.55, .62, .78), amb=.20, pow=3.2)
# j) 잎을 날리며 큰 바다로
CJ, CJ2 = ((9.0, 5.8, 1.1), (.2, 0, 1.78), 55), ((8.2, 4.5, 1.2), (.5, 0, 1.78), 54)
def s_j(n=34):
    kit(); sea_(); fix()
    def build(p, i):
        M = T3(-1.0 + 1.5 * i / 33, 0, .07 + .07 * math.sin(i * .8)) @ E(2.4 * math.sin(i * .5), -3.2 - 3.0 * math.sin(i * .8 + .5), 0); put("ship", M); put("pj", M); gone = 1.1 * ss(i, 5, 30)
        for k in range(len(CL)): (gone < (len(CL) - k - .5) / len(CL) or k in (1, 6)) and put(f"cg{k}", M)
        for k, (x, y, z, h, s) in enumerate(PL):
            a = 7 + 5 * k; t = (i - a) / 14
            if t < 0: put(f"pg{k}", M @ T3(x, y, z) @ E(0, -16 - 8 * math.sin(i * 1.1 + k), 0))
            elif t < 1: put(f"pg{k}", M @ T3(x - 4.5 * t, y + (.9 if k % 2 else -.9) * t, z + 1.8 * t - 1.2 * t * t) @ E(60 * t, -200 * t, 0))
        rn = random.Random(9); G_ = {c: ([], []) for c in ("leafa", "leafb")}
        for j in range(90):
            a = rn.uniform(-6, 32); t = (i - a) / 11; x, y, z = rn.uniform(-2, 1.6), rn.uniform(-.5, .5), rn.uniform(.8, 1.9); s = rn.uniform(-1, 1)
            if 0 < t < 1: c = V((x - 5.0 * t, y + 1.2 * s * t, z + 1.1 * t * rn.random() + .15 * math.sin(i + j))); m_ = T3(*c) @ E(i * 40 + 60 * j, i * 33, 40 * j); vs, fs = G_[("leafa", "leafb")[j % 2]]; k0 = len(vs); vs += [m_ @ V(v) for v in ((-.13, 0, 0), (0, .05, 0), (.13, 0, 0), (0, -.05, 0))]; fs.append((k0, k0 + 1, k0 + 2, k0 + 3))
        [mesh("lf" + c, vs, fs, c) for c, (vs, fs) in G_.items() if vs]
        q = person("c", pose(head=(-4, 0, 10), chest=(6, 0, 0), hr=(.46, -.16, 1.45), er=(0, -1, 0), hl=(.1, .30, .95)), {**CAPT, "face": "none"}, (), M @ T3(.66, 0, 1.28) @ E(0, 0, 26) @ SC_(.86)); face(q, "smug", nm="f", mouth="O"); return dict(a={**foot(M), "cap": q["head"]}, cam=mixc(CJ, CJ2, ss(i, 0, 33)))
    return loop(n, build, CJ, a=dict(hz=HZ(CJ)), sun=(.50, .85, .45), amb=.18, pow=3.3)
# i) 고민하는 선장: 왼쪽은 나뭇가지, 오른쪽은 속력 지시기
CI, CI2 = ((5.0, .0, 1.35), (0, .06, 1.18), 62), ((4.6, .0, 1.42), (0, .06, 1.20), 62)
def s_i(n=44):
    sea_(); mesh("fl", [(-1.6, -4, .0), (.9, -4, .0), (.9, 4, .0), (-1.6, 4, .0)], [(0, 1, 2, 3)], "wood"); [rod(f"rl{k}", (-1.1, -3, .75 + .35 * k), (-1.1, 3, .75 + .35 * k), .026, "wall", None, 8) for k in range(2)]; [rod(f"rp{k}", (-1.1, -2.6 + .65 * k, 0), (-1.1, -2.6 + .65 * k, 1.1), .030, "wall", None, 8) for k in range(9)]
    for k, (x, y, z, a, b, c) in enumerate(((-.25, -.98, .75, .30, .36, .55), (-.10, -.92, 1.50, .28, .30, .48), (-.45, -1.05, 2.15, .30, .36, .40), (.35, -.72, .70, .24, .28, .34))): clump((x, y, z), (a, b, c), 70 + k, 240, GREEN, .22)
    TM = T3(.05, .62, 0) @ E(0, 0, -14); rod("tp", TM @ V((0, 0, 0)), TM @ V((0, 0, 1.08)), .085, "mustard", .065, 18); rod("td", TM @ V((-.09, 0, 1.33)), TM @ V((.09, 0, 1.33)), .275, "mustard", None, 32); rod("tf", TM @ V((.085, 0, 1.33)), TM @ V((.100, 0, 1.33)), .235, "snow", None, 32); [mesh(f"ts{k}", [TM @ V((.106, .05 * math.cos(a), 1.33 + .05 * math.sin(a))) for a in (b0, b0 + .48)] + [TM @ V((.106, .22 * math.cos(a), 1.33 + .22 * math.sin(a))) for a in (b0 + .48, b0 + .24, b0)], [(0, 1, 2, 3, 4)], ("red", "mustard", "leafa", "blue", "red")[k]) for k, b0 in enumerate((.10, .72, 1.33, 1.95, 2.56))]
    group("hdl", lambda: (rod("a", (.13, 0, 0), (.13, 0, .36), .024, "gun", .018, 10), nets("k", lambda p: np.linalg.norm(p - A_(.13, 0, .38), axis=-1) - .050, (.05, -.08, .30), (.21, .08, .46), "red", .012))); group("twg", lambda: branch(.55, 8)); fix()
    def build(p, i):
        t = i / 12.; side = math.sin(TAU * i / 17.3); s = math.copysign(min(1, abs(side) * 2.2), side); MC = T3(0, -.04, -.03 + .008 * math.sin(i * .5)); HA_ = TM @ T3(0, 0, 1.33) @ E(-55 + 12 * max(0, s) * math.sin(i * 1.3), 0, 0); hr_ = V((.34, -.44, 1.18 + .06 * max(0, -s))); hl_ = HA_ @ V((.20, 0, .36)); k = reach(pose(head=(-2, 4 * s, 20 * s), el=(.1, 1, -.2), er=(.1, -1, -.3)), MC, hl=hl_, hr=hr_)
        q = person("c", k, {**CAPT, "face": "none"}, (), MC); face(q, nm="f", look=(.030 * s, .004), **({**FACES["shock"], "mouth": "wob"} if i < 30 else {**mixf("shock", "glare", ss(i, 30, 36)), "mouth": "wob"})); put("hdl", HA_); put("twg", T3(*q["hr"]) @ E(10 + 10 * math.sin(i * .8), 0, 20) @ SC_(1.25)); put("twg", q["Mh"] @ SC_(q["U"]) @ T3(-.03, -.13, .17) @ E(24, 0, 0) @ SC_(.7)); return dict(a=dict(head=q["head"]), cam=mixc(CI, CI2, ss(i, 0, 43)))
    return loop(n, build, CI, a=dict(hz=HZ(CI)), sun=(.72, .72, .42), amb=.18, pow=3.3)
# k) 지도용 작은 배: 0=동쪽으로, 45도씩 반시계 방향
CK = ((0, -48, 83), (0, 0, .6), 50)
def s_k(n=8):
    kit(); fix()
    def build(p, i): put_ship(E(0, 0, 45 * i) @ SC_(1.5), True); return {}
    return loop(n, build, CK, sun=(1, .25, .72), amb=.24, pow=3.0)
SHOTS = {k: (lambda f=f: (KIT.clear(), f())[1]) for k, f in dict(a=s_a, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, j=s_j, i=s_i, k=s_k).items()}
if __name__ == "__main__": main(SHOTS)
