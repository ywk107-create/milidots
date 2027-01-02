"""MD183 월급 모아 군함을 샀다고? 3D(1949~50년, 백두산함). 배는 공개 사진(미 해군 PC-461급·NH 97002)의 겉모습을 크게 단순화한 개략: 함번·부대 표지 없음. 태극기는 자료로 확인되는 1949-12-26 뉴욕 장면(j)에만. 사람은 지어낸 캐릭터이고 전투는 그리지 않는다.
배: 앞 = +X, 1단위 = 약 4m(길이 13 = 53m). 사람 장면은 카메라가 +X 쪽, 화면 오른쪽 = +Y.
샷: a 월급봉투에서 동전 물결을 타고 / b 텅 빈 부두 / c 봉투가 모금함으로 / d 가족의 바느질·빨래 / e 동전 산 / f 바다 위 네 척 / g 낡은 훈련선 / h 녹 닦기 / i 물살을 가르는 뱃머리 / j 뉴욕에서 오른 태극기 / k 하와이에서 대포 얹기 / l 진해 마중 / m 밤바다로 / n 지켜 낸 바다 / o 지금도 서 있는 돛대
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_payship.py <샷,…> px3/MD183 [장 번호,…]"""
import assets_px_reserve as RV
from assets_px_oneshot import *
from assets_px_reserve import A_, loc, smin, cone, ell, rbox, vn, mix, patch, body_, leafy, person as person0, pose, gobo, LD, nets, bx, rod, tube, group, put, face, FACES, mixf, JOY, LK, reach, walk
from assets_px_habit import loop
from px_payship_mat import PSM
S.M.update({k: c for k, (c, _) in PSM.items()})
I4 = Matrix.Identity(4); PL, PB = 13.0, 1.80
JACK = dict(top="coat", bot="coat", boot="gun", hat="hair", nape=-.12, cargo=False, face="none")      # 흰 수병복
WORKN = dict(top="denim", bot="navy_", boot="gun", hat="hair", nape=-.12, cargo=False, face="none")    # 작업복
def scarfv(q, nm, c="navy_"):
    patch(nm + "v", q, c, lambda l: np.maximum(np.abs(np.abs(l[..., 1]) - .46 * (l[..., 2] - .08)) - .020, np.maximum(.07 - l[..., 2], l[..., 2] - .30)), .016, .007); patch(nm + "k", q, c, lambda l: np.maximum(np.abs(l[..., 1]) - .018, np.maximum(-.02 - l[..., 2], l[..., 2] - .10)), .024, .007)
def hat_kit():
    """수병 모자: 남색 띠 + 둥글고 납작한 흰 윗면(표지·글자 없음). 원점 = 머리 가운데"""
    def g(): rod("b", (0, 0, .115), (0, 0, .185), .262, "navy_", .258, 30); rod("t", (0, 0, .182), (0, 0, .235), .262, "coat", .318, 30); rod("u", (0, 0, .235), (0, 0, .262), .318, "coat", .285, 30); rod("v", (0, 0, .262), (0, 0, .280), .285, "coat", .16, 30)
    group("hat", g)
def person(nm, k, w, gear, M, cut=()):
    """머리 모양이 hair인 수병에게는 모자를 씌운다(bare=True면 맨머리)"""
    w = dict(w); mom = w.get("hat") == "bun"; bare = w.pop("bare", False) or mom; w.update(hat="hair") if mom else None; q = person0(nm, k, w, gear, M, cut=cut) if cut else person0(nm, k, w, gear, M)
    if w.get("hat") == "hair" and not bare: "hat" in KIT or hat_kit(); put("hat", q["Mh"] @ SC_(q["U"] * (M.to_scale().x if M.to_scale().x < .6 else 1)) @ E(4, -7, 0))
    if mom:                                                                                           # 쪽 찐 머리: 뒤통수의 둥근 머리와 머리띠
        H_ = q["Mh"] @ SC_(q["U"]); o = np.array(tuple(H_ @ V((-.20, 0, .19)))); nets(nm + "bu", lambda p: ell(p, H_ @ T3(-.20, 0, .19), (.105, .125, .105)) - .006 * np.sin(p[..., 2] * 110), o - .2, o + .2, "hair", .011); tube(nm + "hb", [H_ @ V((.055 - .02 * abs(math.cos(a)), .262 * math.cos(a), .262 * math.sin(a) + .005)) for a in (math.pi * j / 20 for j in range(21))], [.020] * 21, "red" if w["top"] != "red" else "coat", 8)
    return q
def jack(nm, k, M, w=JACK, **x): q = person(nm, k, {**w, **x}, (), M); scarfv(q, nm) if w is JACK else None; return q
# ---------------- 배 ----------------
def gun3(nm="g3"):
    """앞갑판에 얹는 대포(개략): 원점 = 받침 아래, 앞 = +X"""
    rod(nm + "a", (0, 0, 0), (0, 0, .10), .34, "steel", .30, 26); rod(nm + "b", (0, 0, .10), (0, 0, .42), .17, "side", .13, 20); [bx(f"{nm}c{s}", T3(.02, s * .13, .52) @ E(0, 0, 0), (.14, .030, .15), "side", .01) for s in (-1, 1)]; el = E(0, -9, 0); M = T3(.05, 0, .58) @ el
    rod(nm + "d", M @ V((-.34, 0, 0)), M @ V((.34, 0, 0)), .095, "steel", .080, 18); rod(nm + "e", M @ V((.34, 0, 0)), M @ V((1.55, 0, 0)), .058, "side", .038, 16); rod(nm + "f", M @ V((1.50, 0, 0)), M @ V((1.60, 0, 0)), .052, "steel", .052, 16); rod(nm + "g", M @ V((-.10, 0, .11)), M @ V((.52, 0, .11)), .036, "steel", None, 12); bx(nm + "h", M @ T3(-.40, 0, 0), (.10, .085, .10), "steel", .02)
    for s in (-1, 1): tube(f"{nm}w{s}", [(.02 + .12 * math.cos(a), s * .24, .50 + .12 * math.sin(a)) for a in (TAU * j / 14 for j in range(15))], [.014] * 15, "gun", 6); bx(f"{nm}s{s}", T3(-.24, s * .25, .34), (.07, .06, .016), "wood", .006); rod(f"{nm}t{s}", (-.24, s * .25, .10), (-.24, s * .25, .34), .016, "gun", None, 6)
def pmast(r, z0, h=3.5, x=.55):
    """높은 외기둥 돛대: 가로대·망대·받침줄"""
    Q = []; add_ = lambda o: (setattr(o, "parent", r) if r else None, Q.append(o)); add_(rod("mm", (x, 0, z0), (x - .10, 0, z0 + h), .060, "steel", .030, 14)); add_(rod("my", (x - .07, -.95, z0 + h * .70), (x - .07, .95, z0 + h * .70), .026, "steel", None, 8)); add_(rod("mz", (x - .09, -.52, z0 + h * .88), (x - .09, .52, z0 + h * .88), .020, "steel", None, 8)); add_(rod("mn", (x - .04, 0, z0 + h * .46), (x - .04, 0, z0 + h * .56), .20, "hull", .24, 20)); add_(rod("mo", (x - .04, 0, z0 + h * .56), (x - .04, 0, z0 + h * .575), .25, "steel", None, 20)); add_(rod("mt", (x - .10, 0, z0 + h), (x - .11, 0, z0 + h + .34), .012, "steel", None, 6)); add_(bx("ml", T3(x - .10, 0, z0 + h * .97), (.07, .07, .06), "cream", .015))
    for k in range(7): add_(rod(f"mr{k}", (x + .05, -.09, z0 + .22 + .19 * k), (x + .05, .09, z0 + .22 + .19 * k), .011, "gun", None, 5))
    for s in (-1, 1): add_(rod(f"ms{s}", (x - .09, 0, z0 + h * .9), (x - 1.25, s * .72, z0 - .35), .011, "gun", None, 5)); add_(rod(f"mu{s}", (x - .07, s * .9, z0 + h * .70), (x - .45, s * .70, z0 - .35), .008, "gun", None, 4)); [add_(rod(f"mi{s}{k}", (x - .07, s * (.28 + .22 * k), z0 + h * .70 - .05), (x - .07, s * (.28 + .22 * k), z0 + h * .70 + .05), .028, "cream", None, 8)) for k in range(3)]
    return Q
def pship(rust=0, gun=True, seed=7, fine=True):
    """작은 구잠함: 낮고 긴 갑판, 앞쪽 1/3에 둥근 조타실과 방패 두른 개방 함교, 바로 뒤 높은 돛대, 뒤로 낮은 갑판실"""
    M = SE._mats(); r = empty("ps", (0, 0, 0)); zf = SE.hull("phull", PL, PB, .78, .55, M, r, sheer=.50, bow_len=.32, bow_min=.02); H = m("hull"); f = FORM[(PL, PB)]; o0 = set(bpy.data.objects)
    zg = zf(4.0); rod("gp", (4.0, 0, zg - .02), (4.0, 0, zg + .10), .50, "hull", .46, 28); rod("gq", (4.0, 0, zg + .10), (4.0, 0, zg + .115), .46, "asph", None, 28)
    def hoop(nm, x, z0, z1, rr, c="hull", a0=0, a1=TAU, th=.03):
        n = 24; P = [(math.cos(a0 + (a1 - a0) * i / n), math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]; vs = [(x + q * (rr + d), y * (rr + d), z) for d in (0, th) for z in (z0, z1) for q, y in P]; N1 = n + 1; F = []
        for i in range(n): F += [(i, i + 1, N1 + i + 1, N1 + i), (2 * N1 + i + 1, 2 * N1 + i, 3 * N1 + i, 3 * N1 + i + 1), (N1 + i, N1 + i + 1, 3 * N1 + i + 1, 3 * N1 + i)]
        mesh(nm, vs, F, c, True)
    bx("d0", T3(1.25, 0, 1.06), (.78, .58, .30), "hull", .05); rod("d1", (2.0, 0, .74), (2.0, 0, 1.36), .58, "hull", .58, 28); rod("d1b", (2.0, 0, 1.35), (2.0, 0, 1.40), .63, "steel", None, 28); bx("d1c", T3(1.25, 0, 1.38), (.80, .62, .025), "steel", .01)
    rod("d2", (1.85, 0, 1.40), (1.85, 0, 1.92), .47, "hull", .47, 28); rod("d2w", (1.85, 0, 1.60), (1.85, 0, 1.75), .478, "glass", .478, 28); [bx(f"d2f{k}", T3(1.85, 0, 1.675) @ E(0, 0, a) @ T3(.478, 0, 0), (.012, .022, .085), "hull", 0) for k, a in enumerate(range(-150, 180, 30))]
    bx("d2b", T3(1.25, 0, 1.64), (.42, .42, .24), "hull", .03); rod("d3", (1.75, 0, 1.92), (1.75, 0, 1.97), .58, "steel", None, 28); hoop("d3s", 1.75, 1.97, 2.28, .55); rod("d4", (2.02, 0, 1.97), (2.02, 0, 2.32), .045, "gun", None, 8); nets("d4b", lambda p: np.linalg.norm(p - A_(2.02, 0, 2.38), axis=-1) - .085, (1.9, -.12, 2.26), (2.14, .12, 2.5), "gun", .02)
    for s in (-1, 1): rod(f"sl{s}", (1.28, s * .34, 1.90), (1.28, s * .34, 2.10), .022, "steel", None, 8); rod(f"sm{s}", (1.20, s * .34, 2.16), (1.38, s * .34, 2.16), .095, "steel", .11, 16); rod(f"sn{s}", (1.38, s * .34, 2.16), (1.395, s * .34, 2.16), .095, "glass", None, 16)
    pmast(None, 1.40); bx("h1", T3(-1.55, 0, .98), (1.55, .50, .22), "hull", .04); bx("h1r", T3(-1.55, 0, 1.21), (1.60, .55, .022), "steel", .01); bx("h2", T3(-.75, 0, 1.36), (.42, .34, .14), "hull", .03); rod("h3", (-1.55, 0, 1.22), (-1.60, 0, 1.64), .17, "hull", .15, 20); rod("h3c", (-1.60, 0, 1.62), (-1.60, 0, 1.72), .165, "gun", None, 20); [rod(f"vt{k}", (x, y, 1.2), (x, y, 1.42), .035, "steel", None, 8) for k, (x, y) in enumerate(((-2.3, .25), (-2.3, -.25), (-1.0, .30)))]
    [rod(f"wv{s}{k}", (-2.7 + .55 * k, s * .49, 1.02), (-2.7 + .55 * k, s * .512, 1.02), .062, "glass", None, 12) for s in (-1, 1) for k in range(5)]
    for j, x in enumerate((-3.75, -4.9)): rod(f"ag{j}", (x, 0, .74), (x, 0, .98), .26, "hull", .24, 20); hoop(f"ah{j}", x, .98, 1.16, .33); rod(f"ai{j}", (x, 0, 1.0), (x, 0, 1.18), .05, "steel", None, 8); rod(f"aj{j}", (x + .10, 0, 1.20), (x - .68, 0, 1.38), .024, "gun", None, 8)
    nets("bt", lambda p: np.maximum(ell(p, T3(-.15, -.66, 1.02), (.62, .17, .17)), p[..., 2] - 1.08), (-.85, -.9, .8), (.55, -.42, 1.12), "coat", .022); bx("bt2", T3(-.15, -.66, 1.09), (.52, .13, .012), "wood", .005); [tube(f"dv{k}", [(x, -.50, .76), (x, -.50, 1.34), (x, -.60, 1.44), (x, -.72, 1.40)], [.020] * 4, "steel", 6) for k, x in enumerate((-.60, .30))]
    rn = random.Random(seed); [rod(f"rf{k}", (x, s * .62, .80), (x, s * .62, 1.02), .075, "mustard", None, 12) for k, (x, s) in enumerate(((.95, 1), (-2.9, 1), (-2.9, -1)))]
    bx("wd", T3(5.0, 0, zf(5.0) + .07), (.13, .12, .07), "steel", .02); tube("st", [(-6.35, 0, .78), (-6.48, 0, 1.55)], [.016, .012], "steel", 6)
    if gun: o1 = set(bpy.data.objects); gun3(); [setattr(o, "matrix_world", T3(4.0, 0, zg + .11) @ o.matrix_world) for o in bpy.data.objects if o not in o1]
    for k in range(rust):                                                                             # 녹 얼룩과 흘러내린 자국
        x = rn.uniform(-6.2, 5.6); s = rn.choice((-1, 1)); t0 = rn.uniform(.40, .97); h = rn.uniform(.10, .45); w = rn.uniform(.03, .11); P = [f.p(x + dx, max(.06, tt), s, .012) for dx, tt in ((-w, t0), (-w * .3, t0 + .05), (w * .8, t0), (w * .45, t0 - h * .5), (w * .1, t0 - h), (-w * .5, t0 - h * .6))]; mesh(f"ru{k}", P, [tuple(range(6)), tuple(range(6))[::-1]], "rust")
    for k in range(rust // 3): a = rn.uniform(-2.2, 2.2); z = rn.uniform(.95, 1.9); rr = .585 if z < 1.36 else .485; cx = 2.0 if z < 1.36 else 1.85; h = rn.uniform(.08, .2); w = rn.uniform(.05, .12); mesh(f"rv{k}", [(cx + rr * math.cos(a + u), rr * math.sin(a + u), zz) for u, zz in ((-w, z), (w, z + .02), (w * .4, z - h), (-w * .3, z - h * .8))], [(0, 1, 2, 3), (3, 2, 1, 0)], "rust")
    bpy.context.view_layer.update()
    for o in bpy.data.objects:
        if o not in o0: o.parent = r
    deco(r, PL, PB, zf, -6.3, 6.0, "p"); return carry(bake(r))
def wlp(M, side=-1, n=12):
    f = FORM[(PL, PB)]; q = {}
    for i in range(n): x = -PL / 2 + (f.tip(0) + PL / 2) * i / (n - 1); q[f"wl{i:02d}"] = M @ V((x, side * f.w(x, 0), 0))
    return q
DK = lambda x: FORM[(PL, PB)].zd(x)
PS = .36                                                                                              # 갑판 위 사람 크기(알아보기 쉽게 조금 크게)
def crewon(nm, M, x, y, r=0, z=None, k=None, w=JACK, s=PS): return person(nm, k or pose(chest=(-3, 0, 0), hl=(.03, .27, .86), hr=(.03, -.27, .86), el=(-.2, 1, 0), er=(-.2, -1, 0)), w, (), M @ T3(x, y, DK(x) + .01 if z is None else z) @ E(0, 0, r) @ SC_(s))
def coin_kit():
    def g(): rod("c", (0, 0, -.045), (0, 0, .045), .30, "coin", None, 22); rod("d", (0, 0, .044), (0, 0, .054), .22, "brass", None, 20); bx("e", T3(0, 0, .056), (.03, .11, .006), "coin", 0)
    def e():
        bx("a", T3(0, 0, 0), (.155, .10, .012), "kraft", .004); mesh("f", [(-.155, -.10, .014), (-.155, .10, .014), (-.02, 0, .020)], [(0, 1, 2), (2, 1, 0)], "buns"); rod("s", (-.03, 0, .018), (-.03, 0, .026), .024, "red", None, 12); [bx(f"l{j}", T3(.06, -.03 + .03 * j, .013), (.055, .005, .002), "gun", 0) for j in range(3)]
    group("coin", g); group("env", e)

# a) 월급봉투에서 동전 물결을 타고
CA, CA1 = ((15.5, -8.2, 3.5), (.8, .1, 2.55), 46), ((12.2, -6.2, 2.5), (.9, .1, 2.45), 44)
def s_a(n=29):
    mv = pship(); coin_kit()
    bx("e0", T3(-6.4, 0, -.25) @ E(0, 0, 0), (4.0, 4.4, .12), "kraft", .05); bx("e1", T3(-6.4, 0, 5.3), (4.0, 4.4, .12), "kraft", .05); [bx(f"e2{s}", T3(-6.4, s * 4.3, 2.5), (4.0, .12, 2.8), "buns", .05) for s in (-1, 1)]; bx("e3", T3(-10.3, 0, 2.5), (.1, 4.3, 2.8), "wood", 0); mesh("e4", [(-2.45, -4.4, 5.4), (-2.45, 4.4, 5.4), (-3.9, 0, 9.6)], [(0, 1, 2), (2, 1, 0)], "buns"); rod("e5", (-2.95, 0, 7.3), (-2.75, 0, 7.25), .62, "red", None, 26)
    bx("gd", T3(0, 0, -1.6), (60, 60, .5), "brass", 0); fix(); rn = random.Random(3); C = []
    for a in range(30):
        for b in range(25):
            x = -7.6 + .52 * a + rn.uniform(-.1, .1); y = -6.2 + .52 * b + .26 * (a % 2)
            if a > 8 or abs(y) < 4.1: C.append((x, y, rn.uniform(-25, 25), rn.uniform(-25, 25), rn.uniform(0, 360)))
    def build(p, i):
        t = i / 12.25; wz = lambda x, y: .34 * math.sin(.95 * x - 3.9 * t) + .16 * math.sin(.8 * y + 2.2 * t) - .42; u = ease(min(1, t / 1.9)); X = -3.3 + 3.5 * u; M = T3(X, 0, .05 + .14 * math.sin(t * 3.6)) @ E(3.5 * math.sin(t * 2.9), 3.0 * math.sin(t * 3.6 + .8), 0); mv(M)
        for x, y, a, b, c in C:
            d = max(0, 1 - abs(abs(y) - 1.0) / 1.1) * max(0, 1 - abs(x - X - 4.6) / 2.4); put("coin", T3(x, y, wz(x, y) + .75 * d) @ E(a + 30 * d, b - 18 * math.cos(.95 * x - 3.9 * t), c))
        for k in range(26):                                                                              # 뱃머리에서 튀는 동전
            v = (t * 1.35 + k * .137) % 1; s = 1 if k % 2 else -1; q = random.Random(k + 9); put("coin", T3(X + 5.3 - 2.2 * v + q.uniform(-.5, .5), s * (.5 + (1.4 + q.random() * 1.5) * v), .2 + (4.6 + q.random() * 1.6) * v - 5.6 * v * v) @ E(360 * v * s, 200 * v + k * 40, k * 50) @ SC_(.8))
        for j, (x, y) in enumerate(((1.75, .14), (1.62, -.2))): crewon(f"c{j}", M, x, y, -8, 1.97, pose(head=(-5, 0, 0), hl=(.2, .3, 1.05), hr=(.05, -.34, 1.66 + .1 * math.sin(i * .9)) if j else (.2, -.3, 1.05), el=(0, 1, -.3), er=(0, -1, 0)))
        return dict(a=dict(bow=M @ V((6.0, 0, 1.2)), top=M @ V((.5, 0, 4.8)), gun=M @ V((5.4, 0, 1.7)), br=M @ V((1.9, 0, 1.8))), cam=mixc(CA, CA1, ease(p)))
    return loop(n, build, CA, sun=(.80, -.55, .75), amb=.24, pow=3.3)

# b) 1949년: 텅 빈 부두에 선 세 사람(뒷모습)
def pier(x0=-1.2, y=7.5, z=.0, post=True):
    for k in range(int(y * 2 / .42)): bx(f"pk{k}", T3(x0 + 3.2, -y + .42 * k, z - .06), (3.3, .195, .06), ("wood", "lineb", "wood")[k % 3], .012)
    bx("pe", T3(x0 - .12, 0, z - .02), (.10, y, .10), "wood", .02)
    if post:
        for k in range(7): rod(f"po{k}", (x0 - .16, -y + 2.3 * k, z - 2.2), (x0 - .16, -y + 2.3 * k, z + .30), .13, "wood", .12, 12); rod(f"pt{k}", (x0 - .16, -y + 2.3 * k, z + .30), (x0 - .16, -y + 2.3 * k, z + .34), .15, "iron" if "iron" in S.M else "gun", None, 12)
def bollard(x, y, z=0): rod("bo", (x, y, z), (x, y, z + .34), .12, "gun", .10, 16); rod("bp", (x, y, z + .34), (x, y, z + .42), .17, "gun", .15, 16); tube("bq", [(x + .15 * math.cos(a), y + .15 * math.sin(a), z + .14 + .012 * a) for a in (TAU * j / 12 for j in range(37))], [.030] * 37, "lineb", 7)
CB_, CB1 = ((5.6, -1.7, 2.5), (-1.0, .0, 1.02), 50), ((4.6, -.5, 2.0), (-1.0, .0, 1.05), 50)
def s_b(n=29):
    sea2(-1.1); pier(); bollard(-.75, 1.45)
    for k in range(3): bx(f"cr{k}", T3(-.25, -1.75 + .62 * k * (k < 2), .22 + .44 * (k == 2)) @ E(0, 0, 8 * k), (.24, .26, .21), "wood", .01); [bx(f"cs{k}{j}", T3(-.25, -1.75 + .62 * k * (k < 2), .22 + .44 * (k == 2)) @ E(0, 0, 8 * k) @ T3(.245, 0, -.13 + .13 * j), (.008, .25, .045), "lineb", .004) for j in range(3)]
    fix()
    def build(p, i):
        w = math.sin(i * .28); out = {}
        for j, (y, x, r) in enumerate(((-.62, .0, 176), (.05, -.12, 184), (.72, .02, 188))): q = jack(f"s{j}", pose(chest=(3, 2 * w, 0), head=(4 + 2 * w, 0, (10, 0, -12)[j] * math.sin(i * .16 + j)), hl=(.02, .27, .85), hr=(.02, -.27, .85), el=(-.2, 1, 0), er=(-.2, -1, 0)), T3(x, y, 0) @ E(0, 0, r)); out[f"h{j}"] = q["head"]
        return dict(a=out, cam=mixc(CB_, CB1, ease(p)))
    return loop(n, build, CB_, a=dict(hz=HZ(CB_)), sun=(-.70, .75, .42), amb=.22, pow=2.9)
def sea2(z): bpy.ops.mesh.primitive_plane_add(size=6000, location=(0, 0, z)); o = bpy.context.object; o.name = "water"; o.data.materials.append(m("soil"))

# c) 월급봉투가 모금함으로(결연한 얼굴)
CC, CC1 = ((3.9, -.70, 1.74), (.0, -.02, 1.33), 56), ((3.3, .22, 1.62), (.0, .0, 1.34), 56)
def planks(x=-1.5, z1=3.6, c=("wood", "wood", "lineb")):
    for k in range(18): bx(f"wk{k}", T3(x, -3.4 + .40 * k, z1 / 2), (.05, .192, z1 / 2), c[k % 3], .01)
    bx("wm", T3(x + .08, 0, 1.02), (.05, 3.6, .06), "wood", .01)
def s_c(n=29):
    planks(); coin_kit(); bx("tb", T3(.66, 0, .58), (.34, 2.0, .035), "wood", .01); bx("tf", T3(.98, 0, .28), (.03, 2.0, .28), "lineb", .01)
    for s in (-1, 1): bx(f"bx{s}", T3(.66, s * .25, .745), (.19, .020, .13), "red", .006); bx(f"by{s}", T3(.66 + s * .18, 0, .745), (.020, .25, .13), "red", .006); bx(f"bz{s}", T3(.66 + s * .115, 0, .885), (.085, .28, .014), "mustard", .004)
    bx("bl", T3(.862, 0, .755), (.006, .15, .060), "cream", .004); rod("bm", (.868, -.07, .755), (.876, -.07, .755), .036, "coin", None, 16); [bx(f"bn{k}", T3(.870, .045, .778 - .024 * k), (.003, .060, .005), "gun", 0) for k in range(3)]
    gobo((.75, -.65, .72), (-.1, .0, 1.3), 1.15); fix(); rn = random.Random(5)
    def build(p, i):
        out = {}; c = (i % 15) / 15; dn = ss(c, .0, .45); up = ss(c, .62, .98)
        for j, (x, y, w) in enumerate(((.02, 0, JACK), (-.62, -.66, WORKN), (-.66, .66, JACK))):
            M = T3(x, y, .13 + .02 * (j > 0)); b = math.sin(i * .5 + j * 2); k = pose(chest=(6 if not j else 0, 0, 0), head=(5 * dn * (1 - up) - 2 if not j else -3, 0, 0), hl=(.22, .26, .84), el=(0, 1, -.3), er=(0, -1, -.3))
            if not j: k = reach(k, M, hr=M @ V((.56, -.04, 1.00 - .13 * dn * (1 - up)))); q = jack("s0", k, M, w); h = q["hr"]; c < .58 and put("env", Matrix.Translation(h + V((.07, .03, -.045 - .10 * max(0, c - .40) / .18))) @ E(0, 62, 0) @ E(0, 0, 0)); face(q, nm="f0", **{**FACES["glare"], "mouth": "smile"}) if i < 15 else face(q, nm="f0", **{**FACES["smug"], "mouth": "smile"})
            else: k = reach(k, M, hr=M @ V((.30, -.10, 1.05 + .03 * b))); q = jack(f"s{j}", k, M, w); put("env", Matrix.Translation(q["hr"] + V((.06, .02, .05))) @ E(0, -70, 10)); face(q, nm=f"f{j}", **{**JOY, "mouth": "smile"})
            out[f"h{j}"] = q["head"]
        for k in range(5):
            v = (i / 12.25 * 1.5 + k * .11) % 1; put("coin", T3(.66 + rn.uniform(-.001, .001), -.16 + .04 * k, .90 + .16 * (1 - v * v)) @ E(300 * v + 40 * k, 200 * v, 0) @ SC_(.12))
        return dict(a=dict(out, box=V((.86, 0, .80))), cam=mixc(CC, CC1, ease(p)))
    return loop(n, build, CC, sun=(.75, -.65, .72), amb=.20, pow=3.3)

# d) 가족: 빨래와 뜨개질
CD, CD1 = ((5.3, 1.25, 1.95), (.0, .05, 1.10), 52), ((4.9, .25, 1.70), (.0, .06, 1.12), 50)
MOM = dict(top="cream", bot="navy_", boot="coat", hat="bun", nape=-.12, cargo=False, face="none"); MOM2 = {**MOM, "top": "red", "bot": "lineb"}
def s_d(n=29):
    for a in range(9):
        for b in range(11): bx(f"yd{a}{b}", T3(2.6 - .75 * a, -3.8 + .75 * b, -.03), (.368, .368, .03), ("khaki", "lineb", "pave")[(a * 3 + b * 5) % 3], .012)
    planks(-2.9, 2.2, ("lineb", "wood", "lineb")); [rod(f"lp{s}", (-1.35, s * 2.3, 0), (-1.35, s * 2.3, 2.15), .05, "wood", None, 10) for s in (-1, 1)]; leafy(-3.6, 2.2, 3.9, 61); bx("sta", T3(-.05, .62, .22), (.20, .24, .22), "wood", .01)
    rod("tub", (.42, -.60, 0), (.42, -.60, .36), .40, "wood", .46, 26); [rod(f"tb{z}", (.42, -.60, z), (.42, -.60, z + .03), .425 + .06 * z / .3, "mustard", .43 + .06 * z / .3, 26) for z in (.08, .27)]; rod("tw", (.42, -.60, .30), (.42, -.60, .33), .43, "suds", None, 26); bx("wb", T3(.50, -.60, .40) @ E(0, 38, 0), (.02, .17, .26), "lineb", .01); [bx(f"wr{k}", T3(.50, -.60, .40) @ E(0, 38, 0) @ T3(-.024, 0, -.16 + .07 * k), (.010, .15, .014), "wood", .004) for k in range(6)]
    nets("yb", lambda p: np.linalg.norm(p - A_(.62, .98, .15), axis=-1) - .15 - .008 * np.sin(p[..., 0] * 90 + p[..., 2] * 60), (.44, .8, -.01), (.8, 1.16, .33), "red", .010); gobo((.70, .80, .75), (-.2, .1, 1.0), 1.5); fix()
    def cloth(nm, y, w, h, c, i):
        N, K_ = 10, 9; vs = []
        for a in range(N + 1):
            for b in range(K_ + 1): u, v = a / N, b / K_; vs.append((-1.35 + .22 * v * math.sin(i * .42 + u * 4 + y * 2) + .10 * v, y - w / 2 + w * u, 2.06 - .03 * math.sin(math.pi * u) - h * v))
        F = [(a * (K_ + 1) + b, a * (K_ + 1) + b + 1, (a + 1) * (K_ + 1) + b + 1, (a + 1) * (K_ + 1) + b) for a in range(N) for b in range(K_)]; mesh(nm, vs, F, c, True)
    rn = random.Random(8); SB = [(rn.uniform(-.32, .32), rn.uniform(-.34, .34), rn.uniform(.03, .075)) for _ in range(24)]
    def build(p, i):
        out = {}; tube("ln", [(-1.35, -2.3, 2.12), (-1.35, 0, 2.05), (-1.35, 2.3, 2.12)], [.014] * 3, "coat", 5); [cloth(f"cl{k}", y, w, h, c, i) for k, (y, w, h, c) in enumerate(((-1.62, .8, .72, "coat"), (-.62, .85, .95, "navy_"), (.42, .8, .70, "coat"), (1.45, .85, .92, "tgw")))]
        w = math.sin(i * .95); M = T3(-.28, -.60, 0); k = reach(pose(pel=(0, 0, .42), chest=(20 + 5 * w, 0, 0), head=(-10 - 4 * w, 0, -6), fl=(.10, .26, .09), fr=(.10, -.26, .09), kl=(1, .6, 0), kr=(1, -.6, 0), el=(0, 1, 0), er=(0, -1, 0)), M, hl=M @ V((.62 + .08 * w, .12, .52 - .07 * w)), hr=M @ V((.62 + .08 * w, -.12, .52 - .07 * w))); q = person("m0", k, MOM, (), M); face(q, nm="f0", **{**JOY, "mouth": "smile"}); out["h0"] = q["head"]; o = np.array(tuple((q["hl"] + q["hr"]) / 2)); nets("lw", lambda P_: ell(P_, T3(o[0] + .04, o[1], o[2] - .01), (.11, .20, .07)) - .03 * vn(P_ / .05), o - .3, o + .3, "navy_", .014)
        for j, (x, y, r) in enumerate(SB): z = .33 + .03 * math.sin(i * .7 + j * 2) + (.35 * ((i / 14 + j * .13) % 1) if j % 4 == 0 else 0); nets(f"sb{j}", lambda P_, c=A_(.42 + x, -.60 + y, z), r=r: np.linalg.norm(P_ - c, axis=-1) - r, A_(.42 + x, -.6 + y, z) - r * 1.3, A_(.42 + x, -.6 + y, z) + r * 1.3, "suds", r * .3)
        v = math.sin(i * 1.15); M = T3(0, .62, 0); k = reach(pose(pel=(-.02, 0, .50), fl=(.42, .12, .09), fr=(.44, -.13, .09), kl=(1, .2, .6), kr=(1, -.2, .6), chest=(5, 0, 0), head=(10, 3 * v, 5), el=(0, 1, -.4), er=(0, -1, -.4)), M, hl=M @ V((.40, .10 + .02 * v, .86 + .025 * v)), hr=M @ V((.40, -.10 - .02 * v, .86 - .025 * v))); q = person("m1", k, MOM2, (), M); face(q, nm="f1", **LK({**JOY, "mouth": "smile"}, 0, -.026)); out["h1"] = q["head"]
        for s, h in ((1, q["hl"]), (-1, q["hr"])): rod(f"nd{s}", h + V((.0, s * .05, -.02)), h + V((.12, -s * .20, .12 + .03 * s * v)), .010, "steel", .006, 6)
        c = (q["hl"] + q["hr"]) / 2; o = np.array(tuple(c)); nets("kn", lambda P_: rbox(P_, T3(o[0] + .05, o[1], o[2] - .14), (.020, .13, .15), .02) - .007 * np.sin(P_[..., 2] * 110) * np.sin(P_[..., 1] * 110), o - A_(.08, .22, .36), o + A_(.16, .22, .08), "red", .011); tube("yn", [c + V((.05, .06, -.26)), c + V((.14, .18, -.42)), V((.60, .95, .30))], [.009] * 3, "red", 5)
        return dict(a=out, cam=mixc(CD, CD1, ease(p)))
    return loop(n, build, CD, a=dict(hz=HZ(CD)), sun=(.70, .80, .75), amb=.22, pow=3.3)

# e) 모인 돈: 동전 산 너머로 벅찬 얼굴들
CE_, CE1 = ((4.9, .95, .92), (.0, .0, 1.32), 56), ((3.9, -.20, .98), (.0, .0, 1.34), 56)
def s_e(n=29):
    planks(-1.7); coin_kit(); bx("tb", T3(.35, 0, .48), (.95, 2.4, .05), "wood", .01); [bx(f"tg{k}", T3(1.27, -2.4 + .48 * k, .0), (.03, .232, .46), ("wood", "lineb")[k % 2], .01) for k in range(11)]; bx("fl", T3(2, 0, -.5), (4, 4, .03), "wood", 0); rn = random.Random(2); H_ = lambda x, y: .58 * max(0, 1 - math.hypot((x - .35) / .78, y / 1.35) ** 1.35)
    P = [(x, y, rn.uniform(-28, 28), rn.uniform(-28, 28), rn.uniform(0, 360)) for x, y in ((.35 + .80 * math.sqrt(q) * math.cos(a), 1.35 * math.sqrt(q) * math.sin(a)) for q, a in ((rn.random(), rn.uniform(0, TAU)) for _ in range(620)))]; nets("hp", lambda p: p[..., 2] - .50 - .58 * np.maximum(0, 1 - np.hypot((p[..., 0] - .35) / .78, p[..., 1] / 1.35) ** 1.35) + .03, (-.6, -1.5, .46), (1.25, 1.5, 1.15), "brass", .04); [put("coin", T3(x, y, .55 + H_(x, y)) @ E(a, b, c) @ SC_(.30)) for x, y, a, b, c in P]
    EV = [(.95, -.60, 24), (1.02, .15, -14), (.85, .78, 36), (.60, -1.05, -30)]; [put("env", T3(x, y, .60 + H_(x, y)) @ E(8, 26, r) @ SC_(1.25)) for x, y, r in EV]; gobo((.72, .70, .75), (0, 0, 1.3), 1.5); upd_(); fix()
    for o in list(bpy.data.objects): o["keep_"] = 1
    G0 = [(rn.uniform(.1, 1.0), rn.choice((-1.1, -.36, .36, 1.1)) + rn.uniform(-.10, .10), rn.random()) for _ in range(34)]
    def build(p, i):
        out = {}; t = i / 12.25
        for j, (y, w, f) in enumerate(((-.72, WORKN, {**JOY, "mouth": "O"}), (.0, JACK, {**JOY, "mouth": "smile"}), (.72, JACK, {**FACES["shock"], "mouth": "O"}))): b = abs(math.sin(i * .45 + j)); M = T3(-.85, y, .36 + .05 * b); q = jack(f"s{j}", reach(pose(head=(-3, 6 * math.sin(i * .45 + j), 0), el=(0, 1, 0), er=(0, -1, 0)), M, hl=M @ V((.14, .33, 1.35 + .10 * b)), hr=M @ V((.14, -.33, 1.35 + .10 * b))), M, w); face(q, nm=f"f{j}", **LK(f, 0, -.012)); out[f"h{j}"] = q["head"]
        for k, (x, y, u) in enumerate(G0): v = (t * 1.25 + u) % 1; put("coin", T3(x, y, 2.9 - (2.35 - H_(x, y)) * v * (.35 + .65 * v)) @ E(420 * v + 50 * k, 300 * v, 40 * k) @ SC_(.30))
        return dict(a=dict(out, pile=V((.5, 0, 1.0))), cam=mixc(CE_, CE1, ease(p)))
    return loop(n, build, CE_, sun=(.72, .70, .75), amb=.22, pow=3.4)
def drop1(nm, c): nets(nm, lambda p: smin(np.linalg.norm(p - c, axis=-1) - .013, cone(p, c, c + A_(0, 0, .035), .009, .003), .01), c - .05, c + .07, "sky_", .005)
def upd_(): bpy.context.view_layer.update()

# f) 네 척: 바다 위로 하나씩 떠오른다
CF_, CF1_ = ((27, -4.0, 9.5), (.0, .4, 2.7), 44), ((24, 1.2, 7.0), (.0, .45, 2.7), 42)
def s_f(n=29):
    S_ = []
    mv0 = pship(); o0 = [o for o in bpy.data.objects if o.type == "MESH"]
    me = [(o.data, o.matrix_world.copy()) for o in o0]; S_.append(mv0)
    for j in range(3):
        L_ = []
        for d, w in me: q = bpy.data.objects.new("cp", d); bpy.context.collection.objects.link(q); q.matrix_world = w; L_.append(q)
        S_.append(carry(L_))
    sea(); fix(); X = ((1.6, -3.3), (-.6, -1.1), (-.6, 1.1), (1.6, 3.3)); T0 = (-9, 7.35, 14.7, 22.0)
    def build(p, i):
        out = {}
        for j, ((x, y), t0) in enumerate(zip(X, T0)): d = i - t0; u = hop(d, 0, 5, 1.7) if d >= 0 else 0; M = T3(x, y, -7.5 * (1 - u) + .05 * math.sin(i * .4 + j)) @ E(2 * math.sin(i * .35 + j), 2.2 * math.sin(i * .3 + j * 1.3), 0); S_[j](M); out[f"b{j}"] = M @ V((5.9, 0, 1.0)); out[f"m{j}"] = V((x + 2, y, 0)); out[f"u{j}"] = V((x + 5.2, y, max(0, min(1, d / 5)) if d >= 0 else 0))
        return dict(a=out, cam=mixc(CF_, CF1_, ease(p)))
    return loop(n, build, CF_, a=dict(hz=HZ(CF_)), sun=(.80, -.50, .55), amb=.24, pow=3.2)

# g) 뉴욕 부두의 낡은 훈련선
def city(x=-40, seed=4, y0=-46, y1=46, c=("wall", "brickw", "steel", "lineb")):
    """먼 도시: 계단식으로 높은 건물들(특정 건물 아님)"""
    rn = random.Random(seed); y = y0; k = 0
    while y < y1:
        w = rn.uniform(1.8, 3.4); h = rn.uniform(7, 20) * (.7 + .5 * math.exp(-((y) / 22) ** 2)); d = rn.uniform(-5, 5); cc = c[rn.randrange(len(c))]; z = 0
        for j, (a, b) in enumerate(((1, .62), (.72, .26), (.42, .12))): bx(f"ct{k}{j}", T3(x + d, y + w, z + h * b / 2), (w * a, w * a, h * b / 2), cc, .05); [bx(f"cw{k}{j}{q}{s}", T3(x + d + w * a + .03, y + w + (s - 1.5) * w * a * .46, z + .7 + 1.15 * q), (.03, w * a * .13, .34), "winl" if (q * 3 + s + k) % 4 == 0 else "glass", 0) for q in range(int(h * b / 1.15)) for s in range(4)]; z += h * b
        rod(f"cs{k}", (x + d, y + w, z), (x + d, y + w, z + h * .12), .12, "steel", .03, 6); y += 2 * w + rn.uniform(.1, 1.2); k += 1
CG, CG1 = ((11.8, -5.2, .95), (3.0, -.1, 1.95), 36), ((8.8, -7.0, 1.25), (1.4, -.1, 1.95), 34)
def s_g(n=29):
    mv = pship(rust=150, gun=False); sea()
    YW = -6; bx("pr", T3(-2, 2.3, .55), (16, 1.0, .55), "wood", .03); [bx(f"ps{k}", T3(-14 + .5 * k, 2.3, 1.12), (.235, 1.02, .03), ("wood", "lineb")[k % 2], .01) for k in range(56)]; [rod(f"pq{k}", (-12 + 2.4 * k, 1.22, -.5), (-12 + 2.4 * k, 1.22, 1.35), .14, "wood", .13, 10) for k in range(11)]; city(-46, 4, -10, 70)
    for k, x in enumerate((4.6, -4.5)): tube(f"ro{k}", [(x, .7, .95), (x + .5, 1.1, .72), (x + .9, 1.9, 1.35)], [.03] * 3, "lineb", 6)
    fix()
    def build(p, i): M = T3(0, 0, .04 * math.sin(i * .3)) @ E(1.4 * math.sin(i * .25) + 1.5, .4 * math.sin(i * .2), 0); mv(M); return dict(a=dict(wlp(M), bow=M @ V((6.0, 0, 1.1)), br=M @ V((1.9, -.5, 1.6))), cam=mixc(CG, CG1, ease(p)))
    return loop(n, build, CG, a=dict(hz=HZ(CG)), sun=(.55, -.80, .50), amb=.26, pow=2.6)

# h) 숨 고르기: 직접 닦고 고친다
CH, CH1 = ((3.1, -1.30, 1.50), (.05, .05, 1.27), 56), ((2.7, -.55, 1.40), (.05, .06, 1.33), 56)
def s_h(n=29):
    R_ = random.Random(6)
    for a in range(5):
        for b in range(5): bx(f"hp{a}{b}", T3(-.52, -1.9 + .95 * a, .1 + .78 * b), (.05, .468, .383), "side", .012); [rod(f"hr{a}{b}{k}", (-.475, -1.9 + .95 * a + sx * .41, .1 + .78 * b + sz * .33), (-.455, -1.9 + .95 * a + sx * .41, .1 + .78 * b + sz * .33), .020, "steel", None, 8) for k, (sx, sz) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1), (0, 1), (0, -1)))]
    SP = []
    for k in range(70):
        y, z = R_.uniform(-1.5, 1.6), R_.uniform(.3, 2.6); r = R_.uniform(.03, .10); SP.append((y, z, r)); o = mesh(f"rs{k}", [(-.462 + .0006 * k / 7, y + r * (1 + .35 * math.sin(j * 2.3 + k)) * math.cos(TAU * j / 12), z + r * (1 + .35 * math.sin(j * 2.3 + k)) * math.sin(TAU * j / 12) - (.14 if j in (8, 9, 10) else 0) * (k % 3 == 0)) for j in range(12)], [tuple(range(12))], "rust")
    fix(); RS = [bpy.data.objects[f"rs{k}"] for k in range(70)]
    def build(p, i):
        w = math.sin(i * 1.05); M = T3(.05, -.16, 0) @ E(0, 0, 8); g = ss(i, 17, 22); HB = V((-.36, .50 + .15 * w, 1.34 + .10 * math.sin(i * .5))); k = reach(pose(chest=(4, 0, 10), head=(-2, 4 * w * (1 - g), 14 * (1 - g) - 14 * g), hr=(.20, -.24, .84), er=(0, -1, -.3), el=(0, 1, -.1)), M, hl=HB); q = person("s0", k, WORKN, (), M); face(q, nm="f0", **(LK({**FACES["glare"], "mouth": "grit"}, .026, .0) if i < 17 else LK({**JOY, "mouth": "smile"}, 0, 0))); h = q["hl"]
        bx("bb", Matrix.Translation(V((-.415, h.y, h.z))), (.022, .10, .045), "wood", .008); [rod(f"bh{j}", (-.436, h.y - .08 + .027 * j, h.z + d), (-.462, h.y - .08 + .027 * j, h.z + d), .010, "mustard", None, 4) for j in range(7) for d in (-.025, .025)]
        H_ = q["Mh"] @ SC_(q["U"])
        for j in range(2): drop1(f"sw{j}", np.array(tuple(H_ @ V((.19 - .03 * j, -.13 + .05 * j, -.02 - .10 * ((i / 11 + j * .4) % 1))))))
        for (y, z, r), o in zip(SP, RS): d = math.hypot(y - .50, (z - 1.34) * .8); o.hide_render = d < .10 + .62 * ease(i / 24)
        M = T3(.0, .98, .0) @ E(0, 0, 196); q2 = person("s1", reach(pose(chest=(3, 0, 0), head=(-4, 5 * w, 0), hl=(.1, .25, .85), el=(0, 1, -.3), er=(0, -1, -.1)), M, hr=V((-.34, .98 - .16 * w, 1.52))), {**WORKN, "bare": True}, (), M); bx("rg", T3(-.41, q2["hr"].y, q2["hr"].z), (.03, .09, .07), "cream", .02)
        return dict(a=dict(h0=q["head"], br=h), cam=mixc(CH, CH1, ease(p)))
    return loop(n, build, CH, sun=(.85, -.45, .62), amb=.20, pow=3.2)

# i) 터짐: 물살을 가르며 정면으로
CI_, CI1_ = ((12.4, -3.3, .75), (2.0, .1, 2.15), 34), ((9.7, -3.1, .55), (2.0, .12, 2.10), 31)
def s_i(n=29):
    mv = pship(gun=False); sea(); fix()
    def build(p, i):
        M = T3(-1.2 + 1.6 * ease(p), 0, .16 * math.sin(i * .42)) @ E(2.2 * math.sin(i * .3), -2.5 - 3.2 * math.sin(i * .42 + .6), 0); mv(M)
        for j, (x, y, z, s) in enumerate(((1.95, .12, 1.97, 1), (1.72, -.22, 1.97, 1))): crewon(f"c{j}", M, x, y, -10, z, pose(chest=(-4, 0, 0), head=(-3, 0, 0), hl=(.24, .24, .98), hr=(.24, -.24, .98), el=(0, 1, -.3), er=(0, -1, -.3)))
        return dict(a=dict(wlp(M), bow=M @ V((6.1, 0, 1.3)), bw=M @ V((5.6, 0, 0)), br=M @ V((1.9, 0, 1.8)), top=M @ V((.5, 0, 4.9))), cam=mixc(CI_, CI1_, ease(p)))
    return loop(n, build, CI_, a=dict(hz=HZ(CI_)), sun=(.72, -.62, .42), amb=.22, pow=3.5)

# j) 1949-12-26 뉴욕: 태극기가 오른다
def flag(nm, M, w, i, n=(108, 72)):
    """태극기(3:2). M 원점 = 깃대 쪽 위 모서리, 깃발은 +Y(화면 오른쪽)로 펄럭인다. 그림은 정해진 비례로 칸마다 칠한다"""
    h = w * 2 / 3; X, Y = n; u = h / 96; vs = []; F = []; mi = []; c, s = math.cos(math.atan2(2, 3)), math.sin(math.atan2(2, 3))
    def col(a, b):
        x, y = (a - .5) * 144, (b - .5) * 96; p, q = x * c + y * s, -x * s + y * c                       # x 오른쪽, y 아래(세로 96)
        if x * x + y * y < 576: return 1 if (q < 0 and math.hypot(p - 12, q) >= 12) or math.hypot(p + 12, q) < 12 else 2
        for sx, sy, B_ in ((-1, -1, "111"), (1, 1, "000"), (1, -1, "010"), (-1, 1, "101")):               # 건 왼위 · 곤 오른아래 · 감 오른위 · 리 왼아래
            dx, dy = sx * 3 / 13 ** .5, sy * 2 / 13 ** .5; d = x * dx + y * dy; e = -x * dy + y * dx
            for r, b_ in zip((38, 44, 50), B_):
                if abs(d - r) < 2.1 and abs(e) < 12 and (b_ == "1" or abs(e) > 1.5): return 3
        return 0
    for b in range(Y + 1):
        for a in range(X + 1): q, r = a / X, b / Y; z = .085 * w * q ** .8 * math.sin(q * 6.0 - i * .62 + r * .7); vs.append(M @ V((z, w * q * .985, -h * r - .03 * w * q + .018 * w * math.sin(q * 5 - i * .62))))
    for b in range(Y):
        for a in range(X): F.append((b * (X + 1) + a, (b + 1) * (X + 1) + a, (b + 1) * (X + 1) + a + 1, b * (X + 1) + a + 1)); mi.append(col((a + .5) / X, (b + .5) / Y))
    o = mesh(nm, vs, F, "tgw", True); [o.data.materials.append(m(k)) for k in ("tgr_", "tgb", "tgk")]; o.data.polygons.foreach_set("material_index", mi); o.data.update(); return o
def sal(M, k, s=1): return reach(k, M, hr=M @ V((.16, -.265, 1.34)))
CJ_, CJ1_ = ((5.9, -1.15, .62), (.0, .10, 1.82), 50), ((5.0, -.25, .78), (.0, .08, 1.84), 50)
def s_j(n=29):
    city(-34, 11, -26, 24); rod("fp", (-.55, -.42, 0), (-.55, -.42, 5.2), .045, "steel", .035, 14); rod("fq", (-.55, -.98, 4.35), (-.55, .2, 4.35), .025, "steel", None, 8); bx("dk", T3(-1, 0, -.05), (3.4, 4, .05), "lineb", 0); [bx(f"dl{k}", T3(-1, -3.8 + .30 * k, .004), (3.4, .012, .004), "wood", 0) for k in range(26)]
    for z in (.45, .85): rod(f"ra{z}", (-1.5, -4, z), (-1.5, 4, z), .022, "steel", None, 8)
    [rod(f"rb{k}", (-1.5, -3.9 + .9 * k, 0), (-1.5, -3.9 + .9 * k, .9), .026, "steel", None, 8) for k in range(9)]; rod("hl", (-.51, -.36, 0), (-.51, -.36, 5), .008, "coat", None, 5); fix()
    def build(p, i):
        out = {}; u = ease(min(1, i / 17)); z = 2.10 + .57 * u; fl = flag("tg", T3(-.50, -.36, z), 1.30, i)
        for j, (x, y, w) in enumerate(((.55, -.50, JACK), (.45, .22, WORKN), (.58, .90, JACK))): M = T3(x, y, -.10) @ E(0, 0, (4, 0, -6)[j]); q = jack(f"s{j}", sal(M, pose(chest=(-5, 0, 0), head=(-6 - 3 * u, 0, 0), hl=(.02, .27, .85), el=(-.2, 1, 0), er=(.1, -1, .05), gr=(0, .8, .6))), M, w); ey = {**FACES["sad"], "mouth": "smile"} if j == 1 else {**JOY, "mouth": "smile"}; face(q, nm=f"f{j}", **LK(ey, 0, .020)); out[f"h{j}"] = q["head"]
            # 눈물 한 방울
        H_ = q["Mh"]; return dict(a=dict(out, fl=V((-.5, -.36, z)), fc=V((-.5, .28, z - .43)), fe=V((-.5, .92, z - .1))), cam=mixc(CJ_, CJ1_, ease(p)))
    return loop(n, build, CJ_, a=dict(hz=HZ(CJ_)), sun=(.80, -.45, .55), amb=.28, pow=3.1)

# k) 1950년 3월 하와이: 대포가 앉는다
CK_, CK1_ = ((11.6, -6.3, 3.9), (3.2, .0, 2.05), 42), ((10.1, -5.3, 2.5), (3.4, .0, 1.95), 42)
def palm_(x, y, h, seed=1):
    rn = random.Random(seed); P = [(x + .5 * (q / 8) ** 2, y + .7 * (q / 8) ** 2, h * q / 8) for q in range(9)]; tube(f"pm{seed}", P, [.20 - .012 * q for q in range(9)], "wood", 9); [rod(f"pn{seed}{q}", V(P[q]), V(P[q]) + V((0, 0, .06)), .215 - .012 * q, "lineb", None, 9) for q in range(1, 8)]; T_ = V(P[-1])
    for k in range(11):
        a = TAU * k / 11 + rn.uniform(-.15, .15); L_ = rn.uniform(1.9, 2.6); C = [T_ + V((math.cos(a) * L_ * u, math.sin(a) * L_ * u, .75 * u - 1.75 * u * u)) for u in (q / 7 for q in range(8))]; sd = V((-math.sin(a), math.cos(a), 0)); vs = []; F = []
        W_ = [.06, .30, .44, .50, .48, .38, .22, .03]
        for s in (-1, 1):
            b = len(vs)
            for q in range(8): vs += [C[q], C[q] + sd * s * W_[q] * (1 if q % 2 else .78) + V((0, 0, -.45 * W_[q]))]
            for q in range(7): F.append((b + 2 * q, b + 2 * q + 2, b + 2 * q + 3, b + 2 * q + 1))
        mesh(f"pf{seed}{k}", vs, F, ("leaf", "leaf2")[k % 2])
    [nets(f"pc{seed}{k}", lambda p, c=np.array(tuple(T_ + V((.2 * math.cos(k * 2.1), .2 * math.sin(k * 2.1), -.12)))): np.linalg.norm(p - c, axis=-1) - .13, np.array(tuple(T_)) - .5, np.array(tuple(T_)) + .5, "wood", .04) for k in range(3)]
def s_k(n=29):
    mv = pship(gun=False); sea(); group("gun3", gun3); bx("qy", T3(-2, 6.5, .55), (22, 4.2, .6), "pave", .03); [bx(f"qz{k}", T3(-22 + 1.4 * k, 2.32, 1.10), (.66, .10, .08), "mustard" if k % 2 else "gun", .01) for k in range(32)]; [palm_(x, y, h, k + 2) for k, (x, y, h) in enumerate(((-9.5, 4.6, 6.2), (-3.8, 6.4, 5.0), (-15, 3.4, 6.6)))]
    for s in (-1, 1): bx(f"kw{s}", T3(-15, 9 + s * 3.4, 2.6), (3, 3, 1.6), "wall", .05); bx(f"kr{s}", T3(-15, 9 + s * 3.4, 4.3), (3.2, 3.2, .16), "red", .05)
    fix(); ZG = .78 + .0; x0 = 4.0; HIT = 14.7
    def build(p, i):
        M = T3(0, 0, .03 * math.sin(i * .35) - .05 * math.exp(-max(0, i - HIT) / 4) * (i >= HIT)) @ E(1.2 * math.sin(i * .3), 0, 0); mv(M); zg = DK(x0) + .115; u = min(1, i / HIT); z = zg + 1.55 * (1 - u) ** 1.0 * (1 - u * .25); sw = 4 * math.sin(i * .5) * (1 - u); G = M @ T3(x0, 0, z); d = i - HIT; sq = math.exp(-d / 2) * math.cos(d * 1.2) if d >= 0 else 0; put("gun3", G @ E(sw, 0, 0) @ Matrix.Diagonal((1.10 * (1 + .08 * sq), 1.10 * (1 + .08 * sq), 1.10 * (1 - .14 * sq), 1)))
        hk = G @ V((.15, 0, 1.55 + 1.2 * ss(i, 18, 28))); tube("ht", [hk + V((0, 0, .34)), hk + V((0, 0, .16)), hk + V((0, .10, .08)), hk + V((0, .05, -.02)), hk + V((0, -.05, .02))], [.05, .045, .04, .035, .025], "mustard", 8); bx("hb", Matrix.Translation(hk + V((0, 0, .46))), (.12, .10, .15), "mustard", .02); rod("hc", hk + V((0, 0, .6)), hk + V((0, 0, 9)), .022, "gun", None, 6)
        if i < 17: [rod(f"sl{k}", hk, G @ V((a, b, .55)), .016, "lineb", None, 5) for k, (a, b) in enumerate(((.95, 0), (-.30, .12), (-.30, -.12)))]
        for j, (x, y, r, w) in enumerate(((2.95, -.42, 10, WORKN), (4.75, .42, -150, JACK), (2.95, .42, -12, JACK))): b = abs(math.sin(i * .6 + j)) * ss(i, 15, 18); crewon(f"c{j}", M, x, y, r, None, pose(chest=(-4, 0, 0), head=(-10 + 10 * u, 0, 0), hl=(.20, .30, 1.35 + .25 * b), hr=(.20, -.30, 1.35 + .25 * b), el=(0, 1, -.1), er=(0, -1, -.1)), w)
        return dict(a=dict(wlp(M), gun=G @ V((.9, 0, .7)), bow=M @ V((6.0, 0, 1.2)), g0=G @ V((0, 0, .3))), cam=mixc(CK_, CK1_, ease(p)))
    return loop(n, build, CK_, a=dict(hz=HZ(CK_)), sun=(.70, -.65, .70), amb=.25, pow=3.4)

# l) 4월 10일 진해: 부두에서 손을 흔든다(뒷모습 너머로 배가 들어온다)
CL_, CL1_ = ((6.0, -1.1, 3.0), (-3.0, .1, 1.25), 44), ((5.3, -.2, 2.75), (-3.0, .1, 1.28), 44)
def s_l(n=29):
    mv = pship(); sea2(-1.1); pier(); fix(); rn = random.Random(3); P = [(-.25, -1.25, JACK), (.10, -.75, MOM), (.05, .85, WORKN), (-.25, 1.35, MOM2), (-.5, 1.95, JACK), (-.5, -1.85, MOM2)]
    def build(p, i):
        out = {}; M = T3(-16.0 + 4.6 * ease(p), 1.2 - .9 * p, -1.1 + .05 * math.sin(i * .4)) @ E(1.2 * math.sin(i * .3), .8 * math.sin(i * .35), -28); mv(M)
        for j, (x, y, w) in enumerate(P):
            b = abs(math.sin(i * .5 + j * 1.3)); v = math.sin(i * .9 + j * 2); R_ = T3(x, y, .09 * b) @ E(0, 0, 180 + (y - .2) * 9) @ SC_(.93); s = 1 if j % 2 else -1; k = pose(chest=(-4, 0, 0), head=(-6, 5 * v, 0), hl=(.05, .34 + .10 * v * (s > 0), 1.68 if s > 0 else .86), hr=(.05, -.34 + .10 * v * (s < 0), 1.68 if s < 0 else .86), el=(0, 1, .0), er=(0, -1, .0), gl=(0, 0, 1) if s > 0 else None, gr=(0, 0, 1) if s < 0 else None); k = {a: c for a, c in k.items() if c is not None}; q = person(f"s{j}", k, w, (), R_); out[f"h{j}"] = q["head"]
        return dict(a=dict(out, **wlp(M, -1), bow=M @ V((6.0, 0, 1.1)), top=M @ V((.5, 0, 4.9)), br=M @ V((1.9, 0, 1.8))), cam=mixc(CL_, CL1_, ease(p)))
    return loop(n, build, CL_, a=dict(hz=HZ(CL_)), sun=(-.35, -.85, .55), amb=.27, pow=3.2)

# m) 6월 25일: 밤바다로 나서는 뒷모습
CM_, CM1_ = ((-15.0, -5.4, 3.6), (1.5, .2, 1.75), 42), ((-12.2, -3.6, 2.5), (1.5, .2, 1.85), 42)
def s_m(n=29):
    mv = pship(); sea(); fix()
    def build(p, i):
        M = T3(-.6 + 1.8 * p, 0, .08 * math.sin(i * .36)) @ E(2 * math.sin(i * .28), 1.8 * math.sin(i * .36), 0); mv(M)
        for j, (x, y) in enumerate(((-2.95, -.30), (-2.95, .30), (-5.75, .0), (1.5, -.2))): crewon(f"c{j}", M, x, y, 0, 1.97 if x > 1 else None, pose(chest=(2, 0, 0), head=(-2, 0, 0), hl=(.02, .27, .85), hr=(.02, -.27, .85), el=(-.2, 1, 0), er=(-.2, -1, 0)))
        return dict(a=dict(wlp(M), st=M @ V((-6.5, 0, 0)), br=M @ V((1.3, 0, 1.9)), top=M @ V((.5, 0, 4.9)), bw=M @ V((5.6, 0, 0))), cam=mixc(CM_, CM1_, ease(p)))
    return loop(n, build, CM_, a=dict(hz=HZ(CM_)), sun=(.55, -.55, .50), amb=.26, pow=2.9)

# n) 지켜 낸 바다: 높은 곳에서 본 배와 긴 물길
CN, CN1 = ((15.0, -17.0, 11.0), (.2, .0, 1.7), 34), ((13.5, -16.5, 5.6), (.3, .0, 2.0), 32.5)
def s_n(n=29):
    mv = pship(); sea(); fix()
    def build(p, i): M = T3(-.9 + .9 * p, 0, .07 * math.sin(i * .34)) @ E(1.8 * math.sin(i * .26), 1.5 * math.sin(i * .34), 12); mv(M); return dict(a=dict(wlp(M), bow=M @ V((6.1, 0, 1.2)), bw=M @ V((5.6, 0, 0)), st=M @ V((-6.5, 0, 0)), br=M @ V((1.9, 0, 1.8)), gun=M @ V((5.5, 0, 1.8))), cam=mixc(CN, CN1, ease(p)))
    return loop(n, build, CN, a=dict(hz=HZ(CN)), sun=(.75, -.50, .38), amb=.26, pow=3.3)

# o) 지금도 서 있는 돛대(해돋이, 경례하는 뒷모습)
CO_, CO1_ = ((6.9, -1.3, 1.15), (-1.0, .0, 2.35), 46), ((6.1, -.2, 1.35), (-1.0, .0, 2.30), 46)
def s_o(n=29):
    sea2(-3.0); [bx(f"st{k}", T3(-1.9, 0, .12 + .24 * k), (1.5 - .28 * k, 1.9 - .30 * k, .12), ("wall", "pave", "wall")[k], .02) for k in range(3)]; Q = pmast(None, 0, 3.7, 0); RL = T3(-1.9, 0, .72); [setattr(o, "matrix_world", RL @ o.matrix_world) for o in Q]
    for a in range(9):
        for b in range(13): bx(f"pv{a}{b}", T3(3.4 - .70 * a, -4.2 + .70 * b, -.03), (.343, .343, .03), ("pave", "wall", "pave", "cream")[(a * 3 + b * 5) % 4], .012)
    LD.tufts("tf", [(x, y, -.05) for x, y in ((random.Random(k).uniform(-3.4, -2.6), random.Random(k + 90).uniform(-5, 5)) for k in range(150))], .34, "leaf2", 8, 4); [leafy(-3.6, s * 3.6, 2.7, 80 + s) for s in (-1, 1)]; fix()
    def build(p, i):
        out = {}
        for j, (y, w) in enumerate(((-.72, JACK), (.0, {**JACK, "top": "navy_", "bot": "navy_"}), (.72, JACK))): M = T3(.9, y, 0) @ E(0, 0, 180); b = .012 * math.sin(i * .3 + j); q = person(f"s{j}", sal(M, pose(chest=(-4, 0, 0), head=(-5, 0, 0), hl=(.02, .27, .85 + b), el=(-.2, 1, 0), er=(.1, -1, .05), gr=(0, .8, .6))), w, (), M); out[f"h{j}"] = q["head"]
        return dict(a=dict(out, top=V((-2.0, 0, 4.4)), nest=V((-1.9, 0, 2.6)), y0=V((-1.97, -.95, 3.3)), y1=V((-1.97, .95, 3.3))), cam=mixc(CO_, CO1_, ease(p)))
    return loop(n, build, CO_, a=dict(hz=HZ(CO_)), sun=(-.60, .55, .40), amb=.27, pow=3.2)

def shot(f): KIT.clear(); RV.RD.KIT.clear(); FORM.clear(); return f()
SHOTS = {k: (lambda f=f: shot(f)) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i, j=s_j, k=s_k, l=s_l, m=s_m, n=s_n, o=s_o).items()}
if __name__ == "__main__": main(SHOTS)
