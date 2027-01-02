"""MD175 곰이랑 한 텐트를 쓴다고? 3D(보이텍 이야기의 개략. 국기·휘장·계급장·술·담배·무기·다친 모습은 그리지 않는다). 앞=+X(카메라 쪽), 화면 오른쪽=+Y.
샷: a 한 이불 속 곰 / b 새끼 곰과 우유병 / c 쑥쑥 자람 / d 텐트 입구에 낀 엉덩이(밤) / e 물 만난 곰 / f 레슬링 / g 상자를 나르는 곰 / h 동물원에서 들린 반가운 말 / i 옆자리를 두드리는 곰
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_wojtek.py <샷,…> px3/MD175 [장 번호,…]"""
from assets_px_ghost import *
from assets_px_pigwar import HZ
from px_wild_mat import WOJ
S.M.update({k: c for k, (c, _) in WOJ.items()})
W_ = lambda M, *p: M.inverted() @ V(p)
fur = lambda p, a=.018: a * vn(p / A_(.06, .035, .05))
# ---------------- 곰(몸통 원점=엉덩이 밑, 위=+Z, 배=+X, 선 키 약 2.0) ----------------
def bear_kit():
    def body():
        f = lambda p: smin(smin(ell(p, T3(.06, 0, .36), (.385, .405, .42)), ell(p, T3(.01, 0, .80), (.315, .390, .34)), .16), ell(p, T3(.03, 0, 1.06), (.20, .24, .20)), .12)
        nets("b", lambda p: f(p) - fur(p, .026), (-.5, -.52, -.14), (.56, .52, 1.34), "bear", .019); nets("bl", lambda p: np.maximum(f(p) - fur(p, .026) - .006, ell(p, T3(.42, 0, .36), (.22, .27, .32))), (.1, -.34, -.02), (.58, .34, .74), "bearl", .017); nets("bc", lambda p: np.maximum(f(p) - fur(p, .026) - .007, np.abs(p[..., 2] - .93 - 1.1 * p[..., 1] ** 2) - .045), (.1, -.25, .84), (.5, .25, 1.12), "bearl", .013)
        nets("tl", lambda p: ell(p, T3(-.37, 0, .20), (.085, .08, .085)) - fur(p), (-.5, -.13, .08), (-.24, .13, .33), "bear", .014); rn = random.Random(8); P = []
        for _ in range(230):
            a = rn.uniform(1.45, TAU - 1.45); z = rn.uniform(.06, 1.10); r = (.40 if z < .6 else .37) * math.sqrt(max(.05, 1 - ((z - .5) / .78) ** 2)); P.append(((.03 + r * math.cos(a), r * 1.03 * math.sin(a), z), (math.cos(a), math.sin(a), 0)))
        shag("sh", P, "bear", .085, .014, 5, .22)
    group("bb", body)
    def limb(key, r0, r1, L_):
        def g():
            nets("l", lambda p: cone(p, A_(0, 0, 0), A_(0, 0, L_), r0, r1) - fur(p, .020), (-r0 - .04,) * 2 + (-r0 - .04,), (r0 + .04, r0 + .04, L_ + r1 + .04), "bear", .016); rn = random.Random(len(key) + int(r0 * 99)); P = [(((r0 + (r1 - r0) * z) * math.cos(a), (r0 + (r1 - r0) * z) * math.sin(a), z * L_), (math.cos(a), math.sin(a), 0)) for z, a in ((rn.uniform(.05, .95), rn.uniform(0, TAU)) for _ in range(12))]; shag("s", P, "bear", .060, .011, 4, .2)
        group(key, g)
    limb("ba", .165, .130, .40); limb("bf", .135, .112, .36); limb("bt", .215, .160, .26); limb("bs", .165, .135, .24)
    def paw():                                                                                           # z=손가락 쪽, +x=손바닥
        nets("p", lambda p: ell(p, T3(0, 0, .06), (.095, .130, .130)) - fur(p, .012), (-.13, -.17, -.10), (.13, .17, .23), "bear", .012); nets("pd", lambda p: ell(p, T3(.082, 0, .035), (.030, .070, .050)), (.03, -.09, -.03), (.13, .09, .10), "bearp", .009); [nets(f"pt{k}", lambda p, k=k: ell(p, T3(.074, (k - 1.5) * .053, .128 - .012 * abs(k - 1.5)), (.030, .022, .026)), (.02, (k - 1.5) * .053 - .04, .06), (.12, (k - 1.5) * .053 + .04, .18), "bearp", .007) for k in range(4)]; [rod(f"pc{k}", (-.005, (k - 1.5) * .056, .165), (.025, (k - 1.5) * .058, .215), .013, "bearp", .004, 7) for k in range(4)]
    group("bp", paw)
    def foot():                                                                                          # 바닥 z 0, 발끝 +x
        nets("f", lambda p: np.maximum(ell(p, T3(.07, 0, .075), (.215, .135, .125)) - fur(p, .012), -p[..., 2] + .004), (-.18, -.17, -.02), (.32, .17, .24), "bear", .013); nets("fp", lambda p: ell(p, T3(.02, 0, .006), (.095, .075, .020)), (-.1, -.1, -.03), (.14, .1, .04), "bearp", .009); [nets(f"ft{k}", lambda p, k=k: ell(p, T3(.185 - .016 * abs(k - 1.5), (k - 1.5) * .056, .012), (.028, .023, .020)), (.1, (k - 1.5) * .056 - .04, -.03), (.24, (k - 1.5) * .056 + .04, .05), "bearp", .007) for k in range(4)]
    group("bo", foot)
    def head():                                                                                          # 원점=목, 코가 +X
        nets("h", lambda p: smin(smin(ell(p, T3(.05, 0, .13), (.27, .295, .255)), np.minimum(ell(p, T3(.05, .17, .05), (.17, .155, .16)), ell(p, T3(.05, -.17, .05), (.17, .155, .16))), .06), ell(p, T3(.24, 0, .05), (.15, .125, .10)), .06) - fur(p, .014), (-.28, -.37, -.16), (.46, .37, .44), "bear", .014)
        nets("m", lambda p: smin(ell(p, T3(.275, 0, .055), (.165, .142, .098)), ell(p, T3(.24, 0, .15), (.10, .07, .07)), .05) - .004 * vn(p / .04), (.08, -.17, -.08), (.47, .17, .26), "bearl", .010); nets("n", lambda p: ell(p, T3(.425, 0, .098), (.040, .068, .044)), (.36, -.09, .04), (.49, .09, .16), "eye", .007); nets("nh", lambda p: ell(p, T3(.452, .022, .120), (.012, .016, .010)), (.42, 0, .1), (.48, .05, .14), "cream", .005)
        rod("mv", (.447, 0, .062), (.440, 0, .020), .008, "eye", None, 6); [tube(f"ms{s}", [(.440, 0, .022), (.425, s * .035, -.002), (.392, s * .070, -.004), (.350, s * .100, .016)], [.0075] * 4, "eye", 6) for s in (-1, 1)]
        rn = random.Random(2); shag("hs", [((.02 + .1 * rn.random(), s * (.27 + .04 * rn.random()), rn.uniform(-.06, .16)), (-.1, s, -.1)) for s in (-1, 1) for _ in range(20)] + [((rn.uniform(-.05, .14), rn.uniform(-.1, .1), .375), (-.1, 0, 1)) for _ in range(14)], "bear", .085, .017, 7, .5)
    group("bh", head)
    def ear(): nets("e", lambda p: np.maximum(ell(p, T3(0, 0, .07), (.055, .105, .105)) - fur(p, .010), .015 - p[..., 2] - .03), (-.08, -.14, -.03), (.08, .14, .21), "bear", .011); nets("ei", lambda p: ell(p, T3(.036, 0, .068), (.028, .066, .066)), (0, -.08, -.01), (.08, .08, .15), "bearl", .009)
    group("be", ear)
    def jaw(): nets("j", lambda p: np.maximum(cone(p, A_(.02, 0, -.01), A_(.15, 0, -.010), .085, .062), p[..., 2] - .004), (-.09, -.11, -.11), (.24, .11, .02), "bearl", .010); nets("t", lambda p: ell(p, T3(.105, 0, .004), (.095, .052, .018)), (0, -.07, -.03), (.22, .07, .035), "jamh", .007)
    group("bj", jaw); group("bm", lambda: nets("mo", lambda p: ell(p, I4, (.11, .082, .040)), (-.13, -.1, -.06), (.13, .1, .06), "eye", .009))
    group("ew", lambda: nets("w", lambda p: ell(p, I4, (.020, .060, .066)), (-.04, -.08, -.09), (.04, .08, .09), "white_", .008)); group("ep", lambda: nets("p", lambda p: ell(p, I4, (.020, .038, .043)), (-.03, -.05, -.06), (.03, .05, .06), "eye", .006)); group("ec", lambda: nets("c", lambda p: np.linalg.norm(p, axis=-1) - .012, (-.02,) * 3, (.02,) * 3, "cream", .004)); group("eh", lambda: tube("h", [(0, -.050, -.016), (.006, -.025, .012), (.008, 0, .022), (.006, .025, .012), (0, .050, -.016)], [.0105] * 5, "eye", 7)); group("es", lambda: tube("h", [(0, -.048, .010), (.006, -.022, -.008), (.007, 0, -.013), (.006, .022, -.008), (0, .048, .010)], [.0105] * 5, "eye", 7))
def bear(M, hl, hr, fl, fr, head=(0, 0, 0), jaw=0.0, eye="dot", look=(0, 0), ears=0.0, hk=1.12, el=(-.3, 1, -.3), er=(-.3, -1, -.3), gl=(1, 0, 0), gr=(1, 0, 0), kl=(1, .5, 0), kr=(1, -.5, 0), sq=1.0, Mh=None, up=None):
    """M=몸통 행렬(크기 포함). 손 hl·hr은 몸통 기준 자리. 발 fl·fr=(자리, 발끝 내림°, 벌림°). head=(숙임, 기울임, 돌림)°, eye=dot|wide|happy|sleep, gl·gr=손바닥이 보는 쪽"""
    put("bb", M @ Matrix.Diagonal((1 + (1 - sq) * .5, 1 + (1 - sq) * .5, sq, 1))); out = {}
    for s, h, e, g in ((1, hl, el, gl), (-1, hr, er, gr)):
        a = V((.03, s * .315, .90 * sq)); k, b = bend(a, h, .40, .37, e); put("ba", M @ along(a, k, .40)); put("bf", M @ along(k, b, .36)); z = (b - k).normalized(); x = V(g); x = x - z * x.dot(z); x = x.normalized() if x.length > .05 else V((0, s, 0)); y = z.cross(x); R_ = Matrix((x, y, z)).transposed().to_4x4(); R_.translation = b; put("bp", M @ R_); out["hl" if s > 0 else "hr"] = M @ (b + z * .08)
    for s, (p, pit, yaw), e in ((1, fl, kl), (-1, fr, kr)):
        a = V((.03, s * .215, .20 * sq)); k, b = bend(a, p, .27, .25, e); put("bt", M @ along(a, k, .26)); put("bs", M @ along(k, b, .24)); put("bo", M @ T3(*b) @ E(0, 0, s * yaw) @ E(0, pit, 0) @ T3(-.02, 0, -.09))
    H_ = (Mh if Mh is not None else M @ T3(.06, 0, 1.12 * sq)) @ E(0, 0, head[2]) @ E(0, head[0], 0) @ E(head[1], 0, 0) @ SC_(hk); put("bh", H_); put("bj", H_ @ T3(.20, 0, -.016) @ E(0, 3 + jaw, 0)); jaw > 6 and put("bm", H_ @ T3(.30, 0, -.022 - jaw * .0008) @ E(0, jaw * .5, 0) @ Matrix.Diagonal((1, 1, .3 + jaw / 34, 1)))
    for s in (-1, 1):
        put("be", H_ @ T3(-.01, s * .205, .315) @ E(-s * (34 + ears), -6, s * 12)); R_ = H_ @ T3(.296, s * .118, .185) @ E(0, -14, s * 22)
        if eye in ("happy", "sleep"): put("eh" if eye == "happy" else "es", R_ @ T3(.008, 0, 0)); continue
        if eye == "wide": put("ew", R_); put("ep", R_ @ T3(.010, *look) @ SC_(.66)); put("ec", R_ @ T3(.024, look[0] + .010, look[1] + .013))
        else: put("ep", R_ @ T3(.002, look[0] * .3, look[1] * .3)); put("ec", R_ @ T3(.019, look[0] * .3 + .012, look[1] * .3 + .015))
    out.update(head=H_ @ V((.1, 0, .15)), nose=H_ @ V((.46, 0, .09)), mouth=H_ @ V((.40, 0, -.03)), Mh=H_, top=H_ @ V((0, 0, .40))); return out
FT = ((.04, .23, -.24), 0, 10), ((.04, -.23, -.24), 0, 10)                                                # 선 발(몸통을 z .33에 둔다)
SIT = ((.52, .30, .06), -78, 14), ((.52, -.30, .06), -78, 14)                                             # 앉아 뻗은 발
DAYS = dict(sun=(.62, .80, .95), amb=.30, pow=3.3); LAMP = dict(sun=(.75, .50, .85), amb=.18, pow=3.2); DUSK = dict(sun=(.55, .95, .45), amb=.22, pow=3.4)
# ---------------- 텐트·소품 ----------------
def canvas(nm, P, nu, nv, c, amp=.035, seed=3):
    """천 한 장: 네 귀(왼아래·오른아래·오른위·왼위) 사이를 잇고 처짐·주름을 준다"""
    a, b, c_, d = (V(p) for p in P); n = (b - a).cross(d - a).normalized(); vs = []
    for i in range(nu + 1):
        for j in range(nv + 1): u, v = i / nu, j / nv; p = (a * (1 - u) + b * u) * (1 - v) + (d * (1 - u) + c_ * u) * v; w = float(vn(A_(u * 7, v * 2.2, seed))) + .5 * float(vn(A_(u * 17, v * 5, seed + 5))); vs.append(p + n * (amp * (w - .7) - .10 * math.sin(math.pi * u) * math.sin(math.pi * v) * (amp > .02)))
    return mesh(nm, vs, [(i * (nv + 1) + j, (i + 1) * (nv + 1) + j, (i + 1) * (nv + 1) + j + 1, i * (nv + 1) + j + 1) for i in range(nu) for j in range(nv)], c, True)
def tent_in(x0=-2.1, x1=2.2, w=2.5, h=2.75):
    """텐트 속: 비탈 천 둘·뒤쪽 천·기둥·등불·깔개"""
    for s in (-1, 1): canvas(f"ts{s}", [(x0, s * w, .0), (x1, s * w, .0), (x1, 0, h), (x0, 0, h)], 46, 26, "canopy", .05, 4 + s); [rod(f"sm{s}{k}", (x0 + .05 + .86 * k, s * (w - .03), .02), (x0 + .05 + .86 * k, s * .02, h - .05), .014, "canopy2", None, 6) for k in range(6)]
    for s in (-1, 1): canvas(f"tb{s}", [(x0, 0, 0), (x0, s * w, 0), (x0, s * .05, h), (x0, 0, h)], 20, 26, "canopy2", .06, 9 + s)
    rod("po", (x0 + .12, 0, 0), (x0 + .12, 0, h - .05), .045, "wood", .04, 10); rod("ri", (x0, 0, h - .04), (x1, 0, h - .04), .035, "wood", None, 10); [rod(f"bt{k}", (x0 + .10, 0, 1.0 - .07 * k), (x0 + .14, .0, 1.0 - .07 * k), .05, "khaki", None, 10) for k in range(3)]
    for o in bpy.data.objects:
        if o.name[:2] in ("ts", "tb", "sm", "ri"): o.visible_shadow = False                            # 천을 지나 들어오는 빛으로 친다
    rn = random.Random(4); LD.ground(lambda X, Y: .03 * (LD.fb(X, Y, 5) - .5), (x0, 4.5), (-3.2, 3.2), "soil", 90, 90); [bx(f"rg{k}", T3(.2, -1.75 + .25 * k, .025 + rn.uniform(0, .005)), (1.7, .118, .012), ("blanket", "mustard", "blanket", "red", "blanket")[k % 5], .006) for k in range(15)]
def lantern(p):
    """걸린 기름등. 불빛 자리를 돌려준다"""
    p = V(p); rod("lw", p + V((0, 0, .15)), p + V((0, 0, .34)), .008, "gun", None, 6); rod("l0", p + V((0, 0, -.13)), p + V((0, 0, -.08)), .085, "gun", .075, 14); rod("l1", p + V((0, 0, -.08)), p + V((0, 0, .08)), .062, "winl", .052, 14); rod("l2", p + V((0, 0, .08)), p + V((0, 0, .15)), .078, "gun", .03, 14)
    for k in range(4): a = k * TAU / 4 + .5; rod(f"lg{k}", p + V((.07 * math.cos(a), .07 * math.sin(a), -.09)), p + V((.065 * math.cos(a), .065 * math.sin(a), .09)), .007, "gun", None, 5)
    return p
def crate(nm, M, h=(.20, .36, .17)):
    """널빤지 상자(표지 없음)"""
    x, y, z = h; bx(nm + "i", M, (x - .02, y - .02, z - .02), "wood", 0); rn = random.Random(5)
    for k in range(3):
        for s in (-1, 1): bx(f"{nm}f{k}{s}", M @ T3(s * x, 0, (k - 1) * z * .66), (.014, y, z * .30), ("khaki", "wood")[rn.random() < .35], .005); bx(f"{nm}t{k}{s}", M @ T3((k - 1) * x * .66, 0, s * z), (x * .30, y, .014), "khaki", .005); bx(f"{nm}s{k}{s}", M @ T3(0, s * y, (k - 1) * z * .66), (x, .014, z * .30), "khaki", .005)
    for s in (-1, 1): bx(f"{nm}b{s}", M @ T3(x + .020, s * (y - .07), 0), (.014, .035, z + .01), "wood", .005); [rod(f"{nm}n{s}{q}", M @ V((x + .03, s * (y - .07), q * z * .66)), M @ V((x + .042, s * (y - .07), q * z * .66)), .010, "steel", None, 7) for q in (-1, 0, 1)]
def tent_out(nm, M, glow=False, bul=0.0, open_=.34):
    """텐트 바깥(앞이 +X): 앞문이 갈라져 있다. bul=안에서 밀어 불룩한 정도"""
    L_, w, h = 2.7, 1.35, 2.05; P = lambda *p: M @ V(p)
    for s in (-1, 1): canvas(f"{nm}s{s}", [P(0, s * w, 0), P(-L_, s * w, 0), P(-L_, 0, h), P(0, 0, h)][:: 1], 26, 18, "canvas_", .05 + .10 * bul, 6 + s)
    for s in (-1, 1): canvas(f"{nm}f{s}", [P(.01, s * open_, 0), P(.01, s * w, 0), P(.01, s * .03, h), P(.01, s * .015, h * .97)], 14, 18, "khaki", .03, 12 + s); tube(f"{nm}r{s}", [P(.03, s * (open_ + .02 - open_ * v * .96), h * .965 * v + .01) for v in (0, .25, .5, .75, 1)], [.045, .05, .05, .045, .03], "khaki", 8); [rod(f"{nm}g{s}{k}", P(-.1 - 1.2 * k, s * w * .5, h * .5), P(.15 - 1.3 * k, s * (w + .75), .02), .010, "cream", None, 5) for k in range(3)]; [rod(f"{nm}p{s}{k}", P(.15 - 1.3 * k, s * (w + .75), -.05), P(.12 - 1.3 * k, s * (w + .80), .16), .022, "wood", None, 7) for k in range(3)]
    rod(f"{nm}o", P(.0, 0, h - .1), P(.0, 0, h + .14), .035, "wood", .02, 8); mesh(f"{nm}d", [P(-L_ + .03, -w, 0), P(-L_ + .03, w, 0), P(-L_ + .03, 0, h)], [(0, 1, 2)], "winl" if glow else "gun")
CAMP = lambda X, Y: .12 * (LD.fb(X * .8, Y * .8, 5) - .5) + np.clip((-X - 7) / 14, 0, 1) ** 1.3 * (1.2 + 7.5 * LD.fb(X * .22, Y * .22, 11) ** 2)
def camp(seed=3, tents=((-4.4, -2.9, 12), (-5.2, 2.9, -12)), x=(-34, 4.5)):
    """낮 야영지: 돌밭·마른 풀·텐트·뒤쪽 민둥산"""
    LD.ground(CAMP, x, (-22, 22), (lambda X, Y: np.where(X < -7, (LD.fb(X * .9, Y * .9, 8) > .52) * 1, (LD.fb(X * 2.2, Y * 2.2, 8) > .60) * 2).astype(int), ["sand_", "rock", "khaki"]), 300, 260, cx=.5); rn = random.Random(seed); [LD.stone(rn.uniform(-4, 2.6), rn.choice((-1, 1)) * rn.uniform(.9, 3), .0, rn.uniform(.05, .17), 20 + k) for k in range(12)]
    LD.tufts("gr", [(a, b, float(CAMP(A_(a), A_(b))[0])) for a, b in ((rn.uniform(-6, 3.0), rn.uniform(-3.6, 3.6)) for _ in range(110))], .16, "dry_", 8, seed); [tent_out(f"tn{k}", T3(a, b, .0) @ E(0, 0, r)) for k, (a, b, r) in enumerate(tents)]
def bottle(M, u=1.0):
    """젖꼭지 달린 평범한 우유병. 원점=바닥, +Z=꼭지, u=남은 우유"""
    p = lambda z: M @ V((0, 0, z)); rod("b0", p(0), p(.22), .062, "glass", None, 16); rod("b1", p(.004), p(.02 + .20 * u), .064, "milk_", None, 16); rod("b2", p(.22), p(.27), .062, "glass", .036, 16); rod("b3", p(.27), p(.30), .040, "mustard", None, 14); rod("b4", p(.30), p(.345), .026, "bearp", .014, 10)
WKIT = lambda: (cap_kit(), bear_kit())

# a) 한 이불 속
CA_ = ((3.5, .08, 2.25), (-.85, .08, 1.52), 62)
def bedbig():
    bx("bd", T3(-.75, 0, .16), (1.42, 1.28, .13), "wood", .03); nets("mt", lambda p: rbox(p, T3(-.75, 0, .40), (1.40, 1.25, .13), .09) - .012 * vn(p / .09), (-2.3, -1.4, .2), (.8, 1.4, .62), "cream", .034)
    for y in (-.60, .56): nets(f"pl{y}", lambda p: rbox(p, T3(-1.76, y, .68) @ E(0, 24, 0), (.30, .50, .11), .10) - .022 * vn(p / .09), (-2.3, y - .6, .4), (-1.3, y + .6, 1.1), ("paper", "sugar")[y > 0], .022)
def stripe(o, bands, wrap=0.0):
    """이불 메시의 면을 x 자리별 띠 색으로 칠한다(wrap=앞면으로 이어 내릴 윗면 높이). bands=[(x0, x1, 색)]"""
    me = o.data; n = len(me.polygons); c = np.zeros(n * 3); me.polygons.foreach_get("center", c); x = c[::3] + (np.clip(wrap - c[2::3], 0, 1) if wrap else 0); ix = np.zeros(n, int)
    for k, (a, b, q) in enumerate(bands): me.materials.append(m(q)); ix[(x >= a) & (x < b)] = k + 1
    me.polygons.foreach_set("material_index", ix); me.update(); return o
BANDS = [(-.62, -.54, "cream"), (-.30, -.16, "red"), (-.10, -.05, "cream"), (.16, .30, "mustard"), (.36, .41, "cream"), (.56, .68, "red"), (.74, .79, "cream")]
quilt = lambda p: .016 * np.exp(-(np.abs(np.mod(p[..., 1] + .15, .30) - .15) / .018) ** 2)                 # 누빔 골
def duvet(b, seed=3):
    dv = nets("dv", lambda p: smin(smin(rbox(p, T3(.05, 0, .66), (.84, 1.30, .10), .09), ell(p, T3(-.25, -.50, .78 + b), (.62, .46, .33)), .16), ell(p, T3(-.20, .58, .70), (.66, .30, .14)), .14) + quilt(p) - .040 * np.abs(vn(p / A_(.24, .13, .15) + seed) - .5) - .010 * vn(p / .05), (-.98, -1.42, .44), (1.0, 1.42, 1.30), "blue", .022); stripe(dv, BANDS); bx("dvf", T3(-.82, .60, .80) @ E(0, 14, 0), (.10, .52, .030), "cream", .025)
def s_a(n=40):
    WKIT(); tent_in(); bedbig(); lp = lantern((-.55, .0, 2.16)); fix()
    def build(p, i):
        br = math.sin(i * .42); hit = ss(i, 4, 8); q_ = .05 * max(0, 1 - abs(i - 9) / 2.5); hug = ss(i, 20, 27); out = dict(lamp=lp)
        M = T3(-.42, -.50 + .05 * hug, .60) @ E(6 * hug, 0, 0) @ E(0, -58, 0); H = T3(-1.30, -.47 + .10 * hug, 1.22 + .012 * br); hd = (-20 + 4 * br, 10 + 8 * hug, 9 + 10 * hug); tgt = mix((-.95, -.10, 2.05), (-.42, .52 - .08 * hug, .98 - q_), hit); h1 = W_(M, *tgt)
        q = bear(M, h1, W_(M, -.45, -1.06, 1.05 + .02 * br), ((.45, .24, -.05), -60, 8), ((.45, -.24, -.05), -60, 8), hd, 8 + 9 * max(0, br), "sleep", hk=1.16, Mh=H, el=(.6, .3, .8), er=(.2, -1, .3), gl=(-.2, -.2, -1), gr=(1, 0, 0), ears=3 * br); M2 = T3(-.98, .40 - .05 * hug, .72 - q_) @ E(0, -52, 0) @ T3(0, 0, -.62)
        w = person("s", pose(head=(10, 3 * math.sin(i * 1.9) * (i > 9) - 6 * hug, -10 - 12 * ss(i, 12, 18) + 30 * max(0, 1 - abs(i - 17) / 3) * 0), hl=(.16, .30, .84), hr=(.20, -.16, .92), el=(.2, 1, -.3), er=(.2, -1, -.3)), dict(top="cream", bot="uni2", hat="hair", nape=-.08, cargo=False, face="none"), (), M2); lk = (-.034, .0) if 11 < i < 21 else (0, .012) if i < 30 else (.020 * math.sin(i * .8), .01); face(w, nm="f", **{**mixf("sleepy", "shock", ss(i, 7, 9)), "look": lk, "mouth": "o" if i < 8 else "O" if i < 20 else "wob"}); duvet(.02 * br)
        out.update(head=w["head"], bear=q["head"], nose=q["nose"]); return dict(a=out, cam=mixc(CA_, ((3.2, .08, 2.15), (-.90, .08, 1.50), 62), ss(i, 0, 38)))
    return loop(n, build, CA_, **LAMP)

# b) 1942년 산길: 상자 속 새끼 곰과 우유병
CB_ = ((4.3, .14, 1.15), (0, .14, 1.05), 58)
def s_b(n=44):
    WKIT(); camp(5, ()); crate("cr", T3(-.10, -.40, .20), (.30, .44, .20)); LD.stone(-.45, .70, .05, .30, 90, "rock", (1.1, 1.3, .8)); fix()
    def build(p, i):
        out = {}; u = ss(i, 12, 18); dr = i > 18; pop_ = hop(i, 11, 17, 1.6); sk = math.sin(i * 1.5) * dr; cr_ = math.sin(i * .9) * (1 - u)
        M = T3(-.02, -.42, .42 + .07 * pop_ + .010 * sk) @ E(0, 4 + 5 * u, 16 * u) @ SC_(.44)
        q = bear(M, mix((.28, .30, .62), (.56, .30, 1.16), u), mix((.28, -.30, .62), (.60, -.10, 1.10), u), ((.16, .22, -.02), 0, 10), ((.16, -.22, -.02), 0, 10), (mix((16,), (-10 + 3 * sk,), u)[0], 7 * cr_, mix((-6,), (24,), u)[0]), 11 * u, "happy" if dr and (i // 9) % 2 == 0 else "wide" if u > .1 else "dot", look=(.014, .016), ears=(-18 * (1 - u) + 10 * abs(sk)), hk=1.66, gl=(-.2, -1, 0), gr=(-.2, 1, 0))
        Mw = T3(-.20, .56, .0) @ E(0, 0, -14); dr_ = V((.30, .78, .42)).normalized(); tip = q["mouth"] + dr_ * (-.035 + .30 * (1 - u)) + V((0, 0, .10 * (1 - u))); bs = tip + dr_ * .345; bottle(along(bs, tip, 1.0) if False else along(bs, tip, .345), 1 - .55 * ss(i, 19, 43)); out["tip"] = tip; hb = tip + dr_ * .29
        w = sol("s", pose(pel=(0, 0, .46), hip=(10, 0, 0), chest=(8 + 6 * u, 0, -8), head=(-4, -4, -22), fl=(.42, .20, .09), fr=(.46, -.10, .09), kl=(.5, .2, 1), kr=(.5, -.1, 1), hl=(.36, .04, .76), hr=tuple(W_(Mw, *hb)), el=(0, 1, -.5), er=(.2, -1, -.5), grip=.8), Mw); face(w, nm="f", **mixf("sad", "smug", ss(i, 14, 20)), look=(-.030, -.016)); out["bear"], out["head"], out["hz"] = q["head"], w["head"], HZ(CB_)
        return dict(a=out, cam=mixc(CB_, ((3.8, .13, 1.15), (0, .13, 1.08), 58), ss(i, 10, 42)))
    return loop(n, build, CB_, **DAYS)

# c) 쑥쑥 자란다: 아래에서 올려다본다
CC_ = ((6.1, .05, .85), (0, .05, 1.72), 60); GROW = [(0, .40), (9, .58), (18, .78), (27, 1.02)]
def s_c(n=44):
    WKIT(); camp(7, ((-4.6, -2.6, 14),)); fix()
    def build(p, i):
        out = {}; k = .40; j = 0; sq = 1.0
        for a, v in GROW[1:]:
            if i >= a: u = hop(i, a, a + 4, 2.2); k0 = k; k = k0 + (v - k0) * u; j = max(0, 1 - abs(i - a - 1) / 1.6); sq = 1 + .10 * j - .08 * max(0, 1 - abs(i - a - 4) / 1.5)
        g = ss(i, 0, 28); b = math.sin(i * .5); wv = ss(i, 30, 34); M = T3(0, -.46, .33 * k + .10 * j) @ E(2 * b, -2, 8) @ SC_(k)
        q = bear(M, mix((.30, .46, .62), (.30, .62, .98), wv), mix((.34, -.38, .66), (.16, -.62, 1.50 + .05 * math.sin(i * 1.4)), wv), *FT, (mix((-16,), (6,), g)[0], 5 * b, mix((24,), (10,), g)[0]), 14 * wv, "happy" if i > 31 else "dot", (.02, .02), 4 * b, 1.55 - .42 * g, gr=(1, 0, 0), sq=sq)
        up = mix((26,), (-22,), g)[0]; w = sol("s", pose(head=(up, 0, -32), chest=(-3 * g, 0, -6), hl=mix((.10, .30, .88), (.10, .46, 1.02), g), hr=mix((.26, -.34, .92), (.16, -.40, 1.10), g), er=(0, -1, -.3)), T3(.05, .54, .0) @ E(0, 0, -8)); face(w, nm="f", **{**mixf("smug", "shock", ss(i, 9, 27)), "look": (-.03, -.018 + .036 * g)})
        out.update(bear=q["top"], head=w["head"], hz=HZ(CC_)); return dict(a=out, cam=mixc(((4.7, .05, .90), (0, .05, 1.02), 60), CC_, ss(i, 6, 28)))
    return loop(n, build, CC_, **DAYS)

# d) 밤: 텐트 입구에 낀 엉덩이
CD_ = ((6.0, .30, 1.55), (0, .30, 1.34), 58)
def s_d(n=50):
    WKIT(); wood_(33, 11, -5.0, 4.2, (-2.5, 2.5)); tent_out("t", T3(-.60, -.25, 0), True, 0, .52); tent_out("t2", T3(-3.4, 3.1, 0) @ E(0, 0, -16)); fix()
    def build(p, i):
        out = dict(moon=V((-60, 15, 26))); go = ss(i, 0, 12) * .55 + .45 * hop(i, 31, 36, 1.3); wg = math.sin(i * 1.55) * (8 < i < 32); inn = ss(i, 36, 40); x = 1.05 - 1.35 * go - .55 * inn; y = -.25 + .05 * wg
        M = T3(x, y, .66 + .012 * wg) @ E(0, 0, 180 + 7 * wg) @ E(0, 84, 0); kx = lambda s, ph: W_(M, x + .32 + .16 * math.sin(i * .9 + ph), y + s * .28, .11)
        fm = lambda s, ph: (tuple(kx(s, ph)), -84, 0); q = bear(M, W_(M, x - .95, y - .28, .14), W_(M, x - .95, y + .28, .14), fm(-1, 0), fm(1, 2.4), hk=1.0, Mh=T3(x - 1.18, y, .80) @ E(0, 0, 180)); out["bum"] = V((x + .45, y, .95))
        sh = math.sin(i * 2.1) * (8 < i < 32); w = sol("s", pose(head=(4, 5 * (i > 34), 62 - 62 * ss(i, 37, 42)), hl=(.30, .10, .86), hr=(.32, -.12, .82), el=(0, 1, -.5), er=(0, -1, -.5), gl=(0, -1, 0), gr=(0, 1, 0)), T3(.45, .82, 0) @ E(0, 0, -14)); face(w, nm="f", **{**mixf("sleepy", "shock", ss(i, 10, 14) * (i < 37) + (i >= 37) * .0), **({"look": (-.03, 0)} if i < 37 else dict(FACES["sad"], look=(0, .006)))}); nets("pw", lambda p: rbox(p, T3(.80, .74, .84) @ E(8, 6, -14), (.10, .26, .19), .09) - .02 * vn(p / .08), (.55, .34, .55), (1.05, 1.14, 1.18), "paper", .018); out["head"] = w["head"]
        return dict(a=out, cam=mixc(CD_, ((5.3, .32, 1.50), (0, .32, 1.34), 58), ss(i, 4, 46)))
    return loop(n, build, CD_, **{**NIGHT_, "amb": .20})

# e) 물 만난 곰
CE_ = ((5.3, .28, 1.45), (0, .28, 1.68), 60)
def s_e(n=50):
    WKIT(); camp(9, ((-4.8, 2.9, -12),)); rn = random.Random(3)
    for k in range(15): bx(f"wp{k}", T3(-.95, -1.75 + .25 * k, .98), (.03, .118, .98), ("wood", "khaki")[rn.random() < .5], .008)
    for s in (-1, 1): rod(f"ps{s}", (-.80, s * 1.5 , 0), (-.80, s * 1.5, 3.12), .05, "wood", None, 9)
    rod("pb", (-.80, -1.6, 3.06), (-.80, 1.6, 3.06), .045, "wood", None, 9); rod("pi", (-.72, -1.5, 2.90), (-.72, -.12, 2.90), .032, "steel", None, 9); rod("pj", (-.72, -.14, 2.90), (-.10, -.14, 2.90), .032, "steel", None, 9); rod("sh", (-.10, -.14, 2.90), (-.10, -.14, 2.76), .035, "steel", .15, 16); rod("tk", (-.72, 1.15, 3.12), (-.72, 1.15, 3.65), .34, "teal", None, 18); [rod(f"tr{z}", (-.72, 1.15, z), (-.72, 1.15, z + .03), .35, "steel", None, 18) for z in (3.14, 3.38, 3.6)]; nets("pud", lambda p: ell(p, T3(.05, -.14, .02), (.95, .95, .045)) - .03 * vn(p / .3), (-1, -1.2, -.05), (1.1, 1, .12), "ice", .03); fix()
    DR = [(rn.uniform(-.16, .16), rn.uniform(-.2, .2), rn.random()) for _ in range(46)]
    def build(p, i):
        out = {}; on = 1 - ss(i, 29, 32); b = math.sin(i * .75); sad = ss(i, 32, 36); M = T3(-.12, -.14, .33 + .015 * abs(b) * on) @ E(5 * b * on, -2, 6 * b * on); rub = .09 * math.sin(i * 1.5) * on
        q = bear(M, mix((.30, .34, .80 + rub), (.20, .46, .48), sad), mix((.34, -.26, .98 - rub), (.20, -.46, .48), sad), *FT, (mix((-20,), (-30,), sad)[0], 9 * b * on, 6 * b * on), 15 * on, "happy" if on > .5 else "wide", (0, .022), 8 * b, 1.14, gl=(-1, -.2, 0), gr=(-1, .2, 0)); out["bear"] = q["head"]; top = 2.74
        for k, (x, y, ph) in enumerate(DR):
            f = (ph + i * .135) % 1; z = top - 2.6 * f; gone = i > 29 and z > top - (i - 29) * .30
            if gone: continue
            hh = math.hypot(x, y) < .30 and z < 2.3; o_ = (2.3 - z) * .55 if hh else 0; a = math.atan2(y, x + .001); xx, yy = -.06 + x * (1 + f) + o_ * math.cos(a) * .6 + (.28 if hh else 0), -.14 + y * (1 + f) + o_ * math.sin(a); rod(f"dr{k}", (xx, yy, z), (xx, yy, z + .13), .012, "ice", .006, 5)
        if i > 33: d = ((i - 33) % 8) / 8; nets("dp", lambda p: np.linalg.norm(p - A_(-.10, -.14, 2.72 - .20 * d * d), axis=-1) - .030, (-.2, -.25, 2.4), (0, 0, 2.82), "ice", .010)
        w = sol("s", pose(head=(-6, 4 * sad, -24), hl=(.20, .40, .95), hr=mix((.24, -.30, 1.10), (.20, -.40, 1.42), sad), el=(0, 1, -.3), er=(0, -1, -.3)), T3(.20, .76, 0) @ E(0, 0, -16)); face(w, nm="f", **{**mixf("tired", "shock", ss(i, 30, 34)), "look": (-.03, .012)}); bx("bk", T3(w["hl"].x + .02, w["hl"].y, w["hl"].z - .20), (.02, .15, .20), "cream", .015); out.update(head=w["head"], hz=HZ(CE_), noz=V((-.1, -.14, 2.76)))
        return dict(a=out, cam=mixc(CE_, ((4.9, .30, 1.55), (0, .30, 1.74), 60), ss(i, 20, 44)))
    return loop(n, build, CE_, **DAYS)

# f) 레슬링: 살살 들어 올린다
CF_ = ((5.4, .10, 1.30), (0, .08, 1.52), 60)
def s_f(n=46):
    WKIT(); camp(11, ((-5.0, -3.0, 10), (-4.6, 3.1, -14))); fix(); rn = random.Random(6); DU = [(rn.uniform(-1, 1), rn.uniform(0, 1), rn.uniform(.03, .08)) for _ in range(16)]
    def build(p, i):
        out = {}; ps = math.sin(i * .62); lf = ss(i, 17, 23); sh = math.sin(i * 2.2); g = ps * (1 - lf); x0 = .10 * g
        M = T3(0, -.42 + x0, .33) @ E(-5 * g, 3 - 8 * lf, 34); hh = .36 * lf
        ws = T3(.22, .46 + x0 - .10 * lf, .48 * lf + .02 * sh * lf) @ E(6 * ps * lf, 0, -62 + 42 * lf); kick = .17 * sh * lf
        q = bear(M, W_(M, .30, .62 + x0 - .05 * lf, .94 + hh * 1.0), W_(M, .44, .20 + x0 + .06 * lf, .90 + hh), ((.02, .24, -.24), 0, 10), ((.02, -.24, -.24), 0, 10), (4 + 4 * ps, 7 * ps, -14 * (1 - lf) - 20 * lf), 13 * lf, "happy" if lf > .6 else "dot", (.01, 0), 5 * ps, 1.14, gl=(0, -.5, -.3), gr=(0, 1, 0)); w = sol("s", pose(pel=(-.10 * (1 - lf), 0, .90), hip=(22 * (1 - lf), 0, 0), chest=(8 * (1 - lf), 0, 0), head=(-14 * (1 - lf), 5 * ps, 0), hl=mix((.44, .18, 1.18), (.20, .62, 1.50 + .10 * sh), lf), hr=mix((.44, -.18, 1.10), (.20, -.62, 1.50 - .10 * sh), lf), el=(0, 1, -.3), er=(0, -1, -.3), fl=mix((-.40, .16, .10), (.10 + kick, .14, .18), lf), fr=mix((.10, -.15, .09), (.10 - kick, -.14, .18), lf)), ws)
        face(w, nm="f", **mixf("glare", "shock", ss(i, 17, 21)))
        for k, (a, v, r) in enumerate(DU):
            f = (v + i / 15) % 1; nets(f"du{k}", lambda p: np.linalg.norm(p - A_(.35 + .2 * f, a * (1 + .5 * f), .05 + .28 * f), axis=-1) - r * (1 - f) - .006, (.2, a * (1 + .5 * f) - .1, -.06), (.75, a * (1 + .5 * f) + .1, .45), "sand_", .016) if lf < .5 else None
        out.update(bear=q["head"], head=w["head"], hz=HZ(CF_)); return dict(a=out, cam=mixc(CF_, ((5.1, .10, 1.35), (0, .10, 1.78), 60), ss(i, 14, 26)))
    return loop(n, build, CF_, **DAYS)

# g) 상자를 안고 걸어온다(전투 묘사 없음)
CG_ = ((5.6, .18, .95), (0, .18, 1.42), 60)
def s_g(n=50):
    WKIT(); camp(13, ((-5.4, -3.2, 10),)); [crate(f"ck{k}", T3(-.9 + .1 * k, -1.50 + .10 * k, .18 + .36 * k) @ E(0, 0, 8 * k), (.20, .36, .17)) for k in range(3)]; [crate(f"cm{k}", T3(-1.5, 1.55, .18 + .36 * k) @ E(0, 0, -7 * k)) for k in range(2)]; fix()
    def build(p, i):
        out = {}; f = i / 14; sw = math.sin(TAU * f); x = -1.9 + 1.95 * ss(i, 0, 36); st = 1 - ss(i, 33, 38); M = T3(x, -.20, .33 + .035 * abs(math.cos(TAU * f)) * st) @ E(6 * sw * st, 4, 0)
        ft = lambda s, ph: ((.06 + .17 * math.sin(TAU * (f + ph)) * st, s * .23, -.24 + .13 * max(0, math.cos(TAU * (f + ph))) * st), 0, 10); Bx = M @ T3(.50, 0, .78) @ E(0, -6, 0); crate("bx", Bx, (.17, .34, .17))
        q = bear(M, (.52, .30, .58), (.52, -.30, .58), ft(1, 0), ft(-1, .5), (-4, 6 * sw * st, 12 * ss(i, 36, 41)), 10 * ss(i, 36, 40), "dot" if i < 38 else "happy", (0, 0), 6 * sw * st, 1.14, gl=(0, -.3, 1), gr=(0, .3, 1)); hd = lambda y: max(-50, min(50, math.degrees(math.atan2(-.2 - y, x - .15 + .9))))
        a = ss(i, 8, 16); w = sol("s", pose(head=(0, 0, -44 + 30 * ss(i, 20, 36)), hl=(.12, .34, .92), hr=mix((.16, -.30, .95), (.34, -.34, 1.44), a), el=(0, 1, -.3), er=(0, -1, -.2), gr=(1, 0, 0)), T3(-.10, .76, 0) @ E(0, 0, -14)); face(w, nm="f", **{**FACES["shock"], "look": (-.03, 0), "mouth": "o" if i % 12 < 6 else "O"})
        out.update(bear=q["head"], box=Bx @ V((.2, 0, 0)), head=w["head"], hz=HZ(CG_)); return dict(a=out, cam=mixc(CG_, ((5.1, .20, 1.05), (0, .20, 1.58), 60), ss(i, 10, 40)))
    return loop(n, build, CG_, **DUSK)

# h) 동물원: 반가운 말이 들리면
CH_ = ((5.5, .12, 1.70), (0, .12, 1.66), 60)
def s_h(n=54):
    WKIT(); LD.ground(lambda X, Y: .05 * (LD.fb(X, Y, 5) - .5) + np.clip((-X - 1.2) / 2, 0, 1) * (1.0 + 1.5 * LD.fb(X * .8, Y * .8, 4)), (-7, 4), (-7, 7), (lambda X, Y: ((X < -1.1) * 1 + (X >= -1.1) * (LD.fb(X * 2, Y * 2, 8) > .55) * 2).astype(int), ["sand_", "rock", "nlf2"]), 200, 200)
    [LD.stone(x, y, z, r, 60 + k, "rock", (1.2, 1.2, .8)) for k, (x, y, z, r) in enumerate(((-.55, -.5, .18, .52), (-1.4, .3, .35, .6), (-1.2, -1.5, .3, .6), (-1.5, 1.5, .35, .7), (-.3, -1.45, .05, .25)))]; [LD.pine(-4.6 - (k % 2), -4 + 1.4 * k, 1.4, 4.0, 70 + k, "nlf2") for k in range(7)]
    for k in range(9): LD.stone(1.25, -2.2 + .55 * k, .16, .27, 80 + k, "rock", (.8, 1.15, .75))
    fix()
    def build(p, i):
        out = {}; u = ss(i, 20, 25); up = hop(i, 22, 30, 1.0); wv = ss(i, 28, 32); b = math.sin(i * .28); s2 = math.sin(i * 1.3); M = mix((0,), (1,), max(0, min(1, up)))[0]
        B_ = T3(-.35 + .25 * M, -.46, mix((.52,), (.35,), M)[0]) @ E(3 * s2 * wv, 9 * (1 - M), 6 + 12 * u); lp = lambda a, b_: mix(a, b_, M); fL, fR = (lp((.48, .28, -.16), (.04, .23, -.24)), -40 * (1 - M), 10), (lp((.48, -.28, -.16), (.04, -.23, -.24)), -40 * (1 - M), 10)
        q = bear(B_, lp((.36, .26, .34), (.24, .60, 1.46 + .07 * s2)), lp((.36, -.26, .34), (.30, -.44, .62)), fL, fR, (mix((20,), (-8,), u)[0], 4 * b + 5 * s2 * wv, mix((-16,), (22,), u)[0]), 15 * wv, "happy" if wv > .6 else "wide" if u > .3 else "sleep" if i % 17 in (7, 8) else "dot", (.02, .012), -16 * (1 - u) + 7 * s2 * wv, 1.14, gl=(1, 0, 0), er=(-.3, -1, -.3)); out["bear"], out["mouth"] = q["head"], q["mouth"]
        a = ss(i, 10, 15); w = person("v", pose(head=(-2, 0, -36), hl=(.10, .30, .88), hr=mix((.14, -.30, .94), (.30, -.34, 1.50 + .05 * math.sin(i * 1.1)), a), er=(0, -1, -.2), gr=(1, 0, .2)), dict(top="wood", bot="denim", boot="boot", hat="hair", nape=-.14, face="none", cargo=False), (), T3(.45, .62, 0) @ E(0, 0, -16)); face(w, nm="f", **{**FACES["smug"], "look": (-.03, .004), "mouth": "smile" if (i // 3) % 2 or i > 24 else "o", **(dict(eL=None, eR=None) if i > 28 else {})}); tube("sc", [w["Mh"] @ V((.10 * math.cos(t) + .02, .15 * math.sin(t), -.25)) for t in np.linspace(0, TAU, 13)], [.05] * 13, "mustard", 8); out["head"], out["talk"] = w["head"], w["Mh"] @ V((.24, -.1, -.1)); out["hz"] = HZ(CH_)
        return dict(a=out, cam=mixc(CH_, ((5.0, .10, 1.55), (0, .10, 1.72), 60), ss(i, 16, 34)))
    return loop(n, build, CH_, **DUSK)

# i) 옆자리 톡톡: 같이 잘래?
CI_ = ((5.2, .02, 1.75), (-.25, .02, 1.74), 60)
def s_i(n=52):
    WKIT(); tent_in(); bedbig(); lp = lantern((-.75, .95, 1.60)); stripe(nets("dv", lambda p: quilt(p) + rbox(p, T3(.10, .0, .60), (.72, 1.30, .10), .09) - .045 * np.abs(vn(p / A_(.24, .13, .15) + 3) - .5) - .010 * vn(p / .05), (-.72, -1.42, .42), (.95, 1.42, .82), "blue", .022), BANDS + [(.90, 1.00, "red"), (1.05, 1.09, "cream"), (1.15, 1.25, "mustard"), (1.29, 1.33, "cream")], .72); fix()
    def build(p, i):
        out = dict(lamp=lp); f = math.sin(TAU * i / 26); pt_ = abs(math.sin(TAU * i / 13)); b = math.sin(i * .5); B_ = T3(-.45, -.56, .62) @ E(2 * b, 4, 8)
        q = bear(B_, W_(B_, .12, .10, .80 + .20 * pt_), (.36, -.20, .66), ((.62, .26, .12), -62, 12), ((.62, -.26, .12), -62, 12), (2 + 3 * b, 8 * b, 12 + 8 * f), 13, "happy" if (i // 13) % 2 == 0 else "dot", (.02, 0), 6 * b, 1.16, gl=(0, 0, -1), gr=(-1, 0, 0)); nets("pw", lambda p: rbox(p, B_ @ T3(.46, -.14, .56) @ E(8, 6, 8), (.10, .27, .20), .09) - .02 * vn(p / .08), (-.25, -1.15, .8), (.45, -.25, 1.55), "mustard", .019)
        w = person("s", pose(pel=(0, 0, .0), hip=(-4, 0, 0), chest=(2, 0, 4 * f), head=(0, 0, 26 * f - 4), hl=(.30, .18, .42), hr=(.30, -.10, .44), el=(0, 1, -.5), er=(0, -1, -.5), fl=(.62, .16, .0), fr=(.62, -.14, .0), kl=(.2, .2, 1), kr=(.2, -.2, 1), tl=(-60, 8), tr=(-60, 8)), dict(top="cream", bot="uni2", hat="hair", nape=-.08, cargo=False, face="none"), (), T3(-.42, .50, .74) @ E(0, 0, -6)); face(w, nm="f", **{**mixf("sad", "shock", .5 + .5 * f), "look": (.03 * f, .004), "mouth": "wob"}); out.update(head=w["head"], bear=q["head"])
        return dict(a=out, cam=mixc(CI_, ((4.9, .02, 1.75), (-.25, .02, 1.74), 60), i / n))
    return loop(n, build, CI_, **LAMP)
SHOTS = {k: (lambda f=f: shot(f)) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i).items()}
if __name__ == "__main__": main(SHOTS)
