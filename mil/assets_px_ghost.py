"""MD174 초소에서 귀신을 봤다고? 3D(특정 부대·실제 초소가 아닌 개략. 무기·철책·표지는 그리지 않는다). 앞=+X(카메라 쪽), 화면 오른쪽=+Y.
샷: a 돌아보면 숨는 흰 것 / b 숲속의 두 눈 / c 똑바로 보면 사라진다(cg=흰 것만 다른 층) / d 눈 속 세포 밭 / e 무작위 타일 벽 / f 사진 100장 / g 비명에 튀어 오름 / h 고라니 / i 그럼 저건? / j 둘 사이에 낀 나
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_ghost.py <샷,…> px3/MD174 [장 번호,…]"""
from assets_px_watch3 import *
from assets_px_pigwar import leaves_
from px_wild_mat import WM
import assets_px_land as LD
S.M.update({k: c for k, (c, _) in WM.items()})
SOL = dict(top="uni", bot="uni2", boot="boot", hat="hair", nape=-.14, face="none")
mix = lambda a, b, u: tuple(x + (y - x) * u for x, y in zip(a, b))
mixc = lambda a, b, u: (mix(a[0], b[0], u), mix(a[1], b[1], u), a[2] + (b[2] - a[2]) * u)
NIGHT_ = dict(sun=(.62, .85, .70), amb=.15, pow=3.5)                                                      # 오른쪽 앞 위의 달빛
MOON_ = V((-60, 11, 24))
# ---------------- 등장인물 ----------------
def cap_kit():
    def g(): nets("kp", lambda p: np.maximum(ell(p, T3(-.005, 0, .05), (.256, .258, .225)) - .004 * vn(p / .05), .07 - p[..., 2]), (-.29, -.29, .04), (.29, .29, .31), "uni2", .011); nets("kv", lambda p: np.maximum(np.abs(p[..., 2] - .088 + .9 * np.clip(p[..., 0] - .18, 0, 1)) - .012, ell(p, T3(.15, 0, .08), (.23, .19, .2))), (.0, -.22, -.1), (.42, .22, .14), "uni2", .009); rod("kb", (-.005, 0, .072), (-.005, 0, .100), .258, "khaki", .256, 36); rod("kt", (-.005, 0, .27), (-.005, 0, .285), .02, "khaki", None, 10)
    group("fcap", g)
def sol(nm, k, M, gear=("belt",), cap=True, **w):
    q = person(nm, k, {**SOL, **w}, gear, M)
    if cap: put("fcap", q["Mh"] @ SC_(q["U"]) @ T3(-.012, 0, .035) @ E(0, -15, 0))
    return q
def ghost_kit():
    """흰 천을 뒤집어쓴 듯한 둥근 것. 바닥 z 0, 키 1.3, 얼굴이 +X"""
    for w in range(6):
        ph = w * TAU / 6
        def f(p, ph=ph):
            x, y, z = p[..., 0], p[..., 1], p[..., 2]; a = np.arctan2(y, x); d = np.clip(1 - z / 1.0, 0, 1); r = .30 + .15 * d ** 1.4 + .045 * d * np.sin(7 * a + 1.3 * np.sin(z * 4 + ph)); b = np.where(z < .98, (np.hypot(x, y) - r) * .9, np.sqrt(x * x + y * y + (z - .98) ** 2) - .30)
            for s in (-1, 1): b = smin(b, cone(p, A_(.06, s * .24, .72), A_(.22, s * .50, .86 + .03 * math.sin(ph + s)), .115, .070), .09)
            return np.maximum(b, .07 + .05 * np.sin(6 * a + ph) - z) - .006 * vn(p / .07)
        def g(): nets("gb", f, (-.56, -.64, -.02), (.56, .64, 1.34), "snow", .017); [nets(f"ge{s}", lambda p, s=s: ell(p, T3(.262, s * .112, 1.03) @ E(0, 0, s * 20), (.045, .052, .082)), (.18, s * .112 - .08, .92), (.34, s * .112 + .08, 1.14), "eye", .009) for s in (-1, 1)]; nets("gm", lambda p: ell(p, T3(.305, 0, .86), (.04, .036, .050)), (.24, -.06, .79), (.36, .06, .93), "eye", .008)
        group(f"gh{w}", g)
def ghost(M, i, k=1.0): put(f"gh{(i // 2) % 6}", M @ T3(0, 0, .03 * math.sin(i * .5)) @ SC_(k)); return M @ V((.2, 0, 1.0 * k))
def gorani_kit():
    def body():
        nets("b", lambda p: smin(smin(ell(p, T3(.16, 0, .60), (.24, .175, .20)), ell(p, T3(-.20, 0, .61), (.26, .185, .205)), .12), cone(p, A_(.26, 0, .66), A_(.42, 0, .96), .125, .100), .10) - .016 * vn(p / A_(.05, .03, .03)), (-.55, -.26, .32), (.60, .26, 1.12), "gor", .015)
        nets("bl", lambda p: np.maximum(smin(ell(p, T3(.16, 0, .60), (.243, .178, .203)), ell(p, T3(-.20, 0, .61), (.263, .188, .208)), .12) - .016 * vn(p / A_(.05, .03, .03)) - .004, p[..., 2] - .50), (-.5, -.24, .34), (.48, .24, .53), "gorl", .014); nets("tl", lambda p: ell(p, T3(-.46, 0, .68) @ E(0, 40, 0), (.05, .035, .06)), (-.56, -.08, .58), (-.36, .08, .8), "gorl", .012)
        rn = random.Random(4); shag("sh", [((rn.uniform(-.38, .30), s * .17 * math.cos(a), .61 + .18 * math.sin(a)), (0, s * math.cos(a), math.sin(a))) for s in (-1, 1) for a in [rn.uniform(-.2, 1.5) for _ in range(44)]], "gor", .075, .012, 5)
    group("gob", body)
    def leg(): rod("l0", (0, 0, .02), (.01, 0, -.27), .060, "gor", .036, 10); rod("l1", (.01, 0, -.26), (0, 0, -.50), .036, "gor", .027, 9); rod("l2", (0, 0, -.49), (.012, 0, -.555), .032, "eye", .040, 9)
    group("gol", leg)
    def head():                                                                                          # 원점 = 목 위, 코가 +X
        nets("h", lambda p: smin(ell(p, T3(.05, 0, .07), (.185, .160, .150)), cone(p, A_(.12, 0, .04), A_(.30, 0, .0), .105, .070), .07) - .006 * vn(p / .04), (-.2, -.22, -.14), (.42, .22, .28), "gor", .011)
        nets("hm", lambda p: np.maximum(cone(p, A_(.16, 0, .035), A_(.305, 0, .0), .106, .074), .17 - p[..., 0] - .5 * np.abs(p[..., 1])), (.1, -.14, -.1), (.42, .14, .16), "gorl", .010); nets("hn", lambda p: ell(p, T3(.372, 0, .025), (.030, .048, .034)), (.32, -.07, -.02), (.42, .07, .08), "eye", .007)
        for s in (-1, 1): rod(f"tk{s}", (.315, s * .058, -.045), (.305, s * .064, -.140), .017, "snow", .004, 9)
    group("goh", head)
    def ear(): nets("e", lambda p: np.maximum(ell(p, T3(0, 0, .15), (.050, .088, .17)), .022 - p[..., 0] - .0 if False else ell(p, T3(0, 0, .15), (.050, .088, .17))), (-.07, -.11, -.04), (.07, .11, .34), "gor", .011); nets("ei", lambda p: ell(p, T3(.030, 0, .15), (.030, .058, .125)), (-.02, -.08, 0), (.08, .08, .3), "gorp", .010)
    group("goe", ear)
    def jaw(): nets("j", lambda p: np.maximum(cone(p, A_(.02, 0, 0), A_(.185, 0, -.005), .068, .048), p[..., 2] - .006), (-.06, -.09, -.09), (.26, .09, .02), "gorl", .009); nets("t", lambda p: ell(p, T3(.11, 0, .004), (.105, .042, .016)), (0, -.06, -.03), (.24, .06, .03), "red", .007)
    group("goj", jaw); group("gow", lambda: nets("w", lambda p: ell(p, I4, (.018, .058, .064)), (-.04, -.08, -.09), (.04, .08, .09), "white_", .008)); group("gop", lambda: nets("p", lambda p: ell(p, I4, (.016, .034, .038)), (-.03, -.05, -.05), (.03, .05, .05), "eye", .006)); group("goc", lambda: nets("c", lambda p: np.linalg.norm(p, axis=-1) - .011, (-.02,) * 3, (.02,) * 3, "cream", .004)); group("gom", lambda: nets("m", lambda p: ell(p, I4, (.10, .055, .05)), (-.12, -.07, -.07), (.12, .07, .07), "eye", .009))
def gorani(M, head=(0, 0, 0), jaw=0.0, wide=0.0, look=(0, 0), blink=0.0, ears=0.0, hk=1.35, legs=0.0):
    """head=(숙임, 기울임, 돌림)°, jaw=입 벌림°, wide=놀란 흰자 0~1, hk=머리 크기"""
    put("gob", M); [put("gol", M @ T3(x, s * .095, .555) @ E(0, 14 * math.sin(TAU * legs + k * 1.7) * bool(legs), 0)) for k, (x, s) in enumerate(((.24, 1), (.24, -1), (-.28, 1), (-.28, -1)))]
    H_ = M @ T3(.42, 0, 1.00) @ E(0, 0, head[2]) @ E(head[1], 0, 0) @ E(0, head[0], 0) @ SC_(hk); put("goh", H_); put("goj", H_ @ T3(.13, 0, -.040) @ E(0, jaw, 0)); jaw > 6 and put("gom", H_ @ T3(.19, 0, -.045) @ E(0, jaw * .5, 0) @ Matrix.Diagonal((1, 1, .35 + jaw / 45, 1)))
    for s in (-1, 1):
        put("goe", H_ @ T3(-.03, s * .115, .165) @ E(-s * (32 + ears), -8, s * 14)); R_ = H_ @ T3(.194, s * .080, .118) @ E(0, -16, s * 17)
        if blink > .6: bx(f"gbl{s}", R_ @ T3(.012, 0, -.004), (.010, .044, .007), "eye", .003); continue
        if wide > .05: put("gow", R_ @ SC_(.72 + .26 * wide))
        kk = 1.05 - .36 * wide; put("gop", R_ @ T3(.008 + .010 * wide, look[0], look[1]) @ SC_(kk)); put("goc", R_ @ T3(.024 + .010 * wide, look[0] + .010, look[1] + .016) @ SC_(1.1))
    return dict(head=H_ @ V((.1, 0, .08)), mouth=H_ @ V((.30, 0, -.06)), Mh=H_)
# ---------------- 숲·초소 ----------------
GH = lambda X, Y: .10 * (LD.fb(X * .9, Y * .9, 5) - .5) * 2 - .0
gz = lambda x, y: float(GH(np.array(float(x)), np.array(float(y))))
def bush(x, y, k, seed, c=("nlf", "nlf2")):
    rn = random.Random(seed); P = [(x + rn.uniform(-.35, .35) * k, y + rn.uniform(-.55, .55) * k, gz(x, y) + rn.uniform(.0, .55) * k, rn.uniform(.9, 1.5) * k) for _ in range(int(13 * k) + 3)]; [leaves_(f"bu{seed}{j}", P[j::2], c[j], seed + j) for j in (0, 1)]
def wood_(seed=3, n=13, x0=-4.5, tall=5.2, gap=None, x=(-14, 4.5)):
    """밤 숲: 울퉁불퉁한 땅·풀·뒤쪽 소나무 줄"""
    rn = random.Random(seed); LD.ground(GH, x, (-9, 9), (lambda X, Y: (LD.fb(X * 1.3, Y * 1.3, 8) > .56).astype(int), ["soil", "nlf"]), 260, 240, cx=1); LD.tufts("gr", [(a, b, gz(a, b)) for a, b in ((rn.uniform(-4, 3.2), rn.uniform(-3.4, 3.4)) for _ in range(300))], .17, "nlf", 7, seed); [LD.stone(rn.uniform(-3, 2), rn.uniform(-2.4, 2.4), .0, rn.uniform(.06, .14), 20 + k) for k in range(7)]
    for k in range(n):
        y = -6.5 + 13 * k / (n - 1) + rn.uniform(-.3, .3)
        if gap and gap[0] < y < gap[1]: continue
        LD.pine(x0 - 1.1 * (k % 3) + rn.uniform(-.4, .4), y, -.1, tall * rn.uniform(.75, 1.15), 60 + k, "nlf" if k % 2 else "nlf2")
def hut(M):
    """나무 막사 칸(개략): 널벽·지붕·걸린 등. 등 자리를 돌려준다"""
    b = lambda nm, x, y, z, h, c, r=(0, 0, 0), bv=.01: bx(nm, M @ T3(x, y, z) @ E(*r), h, c, bv); rn = random.Random(7)
    for s in (-1, 1):
        for x in (-.55, .55): b(f"hp{s}{x}", x, s * .62, 1.15, (.055, .055, 1.15), "wood")
        for k in range(6): b(f"hs{s}{k}", 0, s * .66, .16 + .24 * k, (.56, .022, .112), ("wood", "khaki")[rn.random() < .3])
        b(f"hr{s}", 0, s * .45, 2.50, (.84, .58, .035), "brickw", (-s * 26, 0, 0)); [b(f"hq{s}{k}", -.70 + .28 * k, s * .46, 2.545, (.012, .58, .012), "wood", (-s * 26, 0, 0), 0) for k in range(6)]
    for k in range(9): b(f"hb{k}", -.58, 0, .14 + .25 * k, (.022, .64, .118), ("wood", "khaki")[rn.random() < .3])
    b("hf", .58, 0, .50, (.03, .64, .06), "wood"); b("ht", .56, 0, 2.18, (.05, .68, .06), "wood"); [b(f"hv{k}", .58, -.50 + .2 * k, .24, (.022, .085, .24), ("wood", "khaki")[k % 3 == 1]) for k in range(6)]
    p = M @ V((.66, -.30, 1.96)); rod("lc", p + V((0, 0, .18)), p + V((0, 0, .09)), .008, "gun", None, 6); rod("l1", p + V((0, 0, .05)), p + V((0, 0, .10)), .07, "gun", .03, 12); rod("l2", p + V((0, 0, -.08)), p + V((0, 0, .05)), .052, "winl", None, 12); rod("l3", p + V((0, 0, -.11)), p + V((0, 0, -.08)), .066, "gun", None, 12); return p
def torchm(q, d): d = V(d).normalized(); torch(Matrix.Translation(q["hr"]) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4() @ T3(0, 0, -.06)); return q["hr"] + d * .23
def kits(): cap_kit(); ghost_kit(); gorani_kit()

# a) 돌아보면 숨고, 앞을 보면 다시 나온다
CA = ((5.9, -.30, 1.34), (0, .02, 1.33), 62)
def s_a(n=40):
    kits(); wood_(3, 13, -4.6); lp = hut(T3(-1.05, 1.12, 0) @ E(0, 0, -12)); bush(-1.05, -.72, 1.0, 11); bush(-1.5, -1.5, 1.2, 12); fix()
    def build(p, i):
        out = dict(lamp=lp, moon=MOON_); turn = ss(i, 10, 14) * (1 - ss(i, 23, 27)); dn = ss(i, 11, 14) * (1 - ss(i, 24, 29)); up2 = ss(i, 27, 33); fr_ = ss(i, 32, 34)
        M = T3(0, .36, .04 * math.sin(math.pi * ss(i, 32, 37))) @ E(0, 0, -6); sh = .6 * math.sin(i * 2.4) * (fr_ > .5)
        q = sol("s", pose(head=(1 - 6 * fr_, 3 * math.sin(i * .3) + sh, -58 * turn), chest=(3, 0, -14 * turn), hr=mix((.28, -.30, 1.06), (.30, -.46, 1.24), fr_), hl=mix((.10, .30, .90), (.16, .46, 1.22), fr_), er=(0, -1, -.4), el=(0, 1, -.4), gr=(1, 0, .1)), M)
        if i < 8: face(q, "tired", nm="f", look=(-.006 + .004 * math.sin(i), .0))
        elif i < 12: face(q, "sad", nm="f", look=(-.034 * ss(i, 7, 10), .0), mouth="wob")
        elif i < 32: face(q, nm="f", **{**mixf("sad", "sleepy", ss(i, 24, 29)), "mouth": "wob" if i < 24 else "smile"})
        else: face(q, "shock", nm="f", look=(-.030 * (i > 35), 0))
        out["tor"] = torchm(q, (1, -.25 - .6 * turn, -.35)); z = -1.02 * dn + .20 * up2; out["gh"] = ghost(T3(-.95 + .25 * up2, -.50 + .06 * math.sin(i * .35), .10 + z) @ E(6 * math.sin(i * .4), 0, 14), i, 1.06 + .10 * up2); out["head"] = q["head"]
        return dict(a=out, cam=mixc(CA, ((5.1, -.28, 1.30), (0, -.02, 1.36), 62), ss(i, 24, 38)))
    return loop(n, build, CA, **NIGHT_)

# b) 어깨너머: 수풀 사이 두 눈. 두건인지 귀인지 모를 그림자
CB = ((4.9, .25, 1.62), (-3.2, -.15, 1.06), 62)
def s_b(n=42):
    kits(); wood_(8, 15, -5.2, 5.6, (-1.3, 1.0)); [bush(x, y, k, 20 + j) for j, (x, y, k) in enumerate(((-3.2, -1.35, 1.35), (-3.2, 1.05, 1.3), (-2.7, -.15, .85), (-1.2, -1.7, 1.0), (-1.0, 1.9, 1.0)))]
    group("blob", lambda: nets("b", lambda p: smin(smin(cone(p, A_(0, 0, .1), A_(0, 0, .95), .46, .30), ell(p, T3(0, -.17, 1.27) @ E(18, 0, 0), (.10, .10, .20)), .10), ell(p, T3(0, .17, 1.27) @ E(-18, 0, 0), (.10, .10, .20)), .10) - .03 * vn(p / .09), (-.6, -.6, -.1), (.6, .6, 1.6), "sil", .03)); rn = random.Random(6); SH = [(rn.uniform(-.75, .75), rn.uniform(.0, .5), rn.uniform(0, 360)) for _ in range(26)]; fix()
    def build(p, i):
        out = dict(moon=V((-60, -9, 26))); tr = math.sin(i * 2.3); st = ss(i, 10, 16); M = T3(1.55, .62, .012 * tr * st) @ E(0, 0, 180 + 6)
        q = sol("s", pose(head=(3, 2 * tr * st, 6 - 6 * st), hl=(.10, .30, .92), hr=(.44, -.10, 1.12 + .012 * tr), er=(0, -1, -.4), gr=(1, 0, .1)), M, ("belt", "pack"), nape=-.19); out["tor"] = torchm(q, (-1, -.16 + .02 * tr, .02)); up = ss(i, 3, 10) - .22 * max(0, 1 - abs(i - 20) / 3); sw = .09 * math.sin(i * .42); z = -.35 + .42 * up; put("blob", T3(-3.55, -.15 + sw, z) @ E(5 * math.sin(i * .42), 0, 0)); bl = abs(i - 27) < 1.5; out["bl"] = V((float(bl), 0, 0)); out["hid"] = V((-3.55, -.15 + sw, z + .96))
        for s in (-1, 1): out[f"y{s > 0:d}"] = V((-3.25, -.15 + sw + s * .115, z + .97))
        for k, (y, v, a) in enumerate(SH):                                                               # 수풀에서 튀는 잎
            t2 = ((i + 2 * k) % 20) / 14; c = V((-2.3, -.15 + y * (1 + .5 * t2), .65 + v + 1.1 * t2 - 1.9 * t2 * t2)); c.z > .2 and mesh(f"lf{k}", [c + E(a, a * 2 + 300 * t2, a) @ V(v_) for v_ in ((-.07, 0, 0), (0, .035, .01), (.07, 0, 0), (0, -.035, .01))], [(0, 1, 2, 3)], ("nlf", "nlf2")[k % 2])
        return dict(a=out, cam=mixc(CB, ((4.3, .16, 1.60), (-3.2, -.15, 1.03), 72), ss(i, 4, 41)))
    return loop(n, build, CB, **{**NIGHT_, "sun": (.55, -.80, .75)})

# c) 똑바로 보면 사라지고 비껴 보면 나타난다. cg=흰 것만 따로(2D에서 겹친다)
CC = ((4.7, .05, 1.10), (-.1, .03, 1.28), 60)
LOOK = [(0, 0), (4, 1), (15, 1), (19, 0), (28, 0), (32, 1), (40, 1), (43, 0), (50, 0)]                  # 1=똑바로 봄
def gaze(i):
    for (a, u), (b, v) in zip(LOOK, LOOK[1:]):
        if a <= i <= b: return u + (v - u) * ease((i - a) / (b - a))
    return 0
def s_c(n=46, only=None):
    kits(); wood_(5, 13, -4.4, 5.0); bush(-1.3, -1.35, 1.1, 31); bush(-1.5, 1.45, 1.2, 32); fix()
    def build(p, i):
        out = dict(moon=V((-60, -4, 28))); g = gaze(i); G_ = T3(-.20, .50, .10) @ E(4 * math.sin(i * .4), 0, -34)
        if only: out["gh"] = ghost(G_, i, 1.06); return dict(a=out)
        q = sol("s", pose(head=(0, -3 + 5 * math.sin(i * .3), 46 * g - 16 * (1 - g)), hip=(3 * g, 0, 0), chest=(4 * g, 0, 16 * g), hr=(.20, -.34, 1.0), hl=(.28, .30, 1.10 + .1 * g), er=(0, -1, -.4), el=(0, 1, -.4)), T3(.25, -.42, 0) @ E(0, 0, 14)); sd = .034 * (1 - g); face(q, nm="f", **(mixf("sad", "glare", g) if i > 3 else mixf("sad", "sad", 0)), look=(sd, .0)); out["head"] = q["head"]; return dict(a=out)
    return loop(n, build, CC, **NIGHT_)

# d) 눈 속: 가운데만 어둠 담당이 없다
CD = ((4.4, .0, 3.7), (.0, .0, .84), 58)
def s_d(n=50):
    ghost_kit(); vs, fs = [], []; NR, NA = 16, 48
    bz = lambda r: .085 * r * r
    for a in range(NR + 1):
        for b in range(NA): r = 5.0 * a / NR; t = TAU * b / NA; vs.append((r * math.cos(t), r * math.sin(t), bz(r) - .02))
    for a in range(NR): fs += [(a * NA + b, (a + 1) * NA + b, (a + 1) * NA + (b + 1) % NA, a * NA + (b + 1) % NA) for b in range(NA)]
    mesh("dish", vs, fs, "flo", True)
    for j in range(9): a0 = j * 2.4; tube(f"vn{j}", [((2.9 + .35 * k) * math.cos(a0 + .10 * k * (-1) ** j), (2.9 + .35 * k) * math.sin(a0 + .10 * k * (-1) ** j), bz(2.9 + .35 * k) + .01) for k in range(7)], [.028 + .010 * k for k in range(7)], "red", 7)
    def rodk(c, on):
        rod("r", (0, 0, 0), (0, 0, .42), .082, c, None, 14); nets("rt", lambda p: np.linalg.norm(p - A_(0, 0, .42), axis=-1) - .082, (-.1, -.1, .32), (.1, .1, .52), c, .016); rod("rb", (0, 0, .14), (0, 0, .165), .088, "n1" if not on else "n4", None, 14)
        for s in (-1, 1): (nets(f"e{s}", lambda p, s=s: np.linalg.norm(p - A_(.074, s * .034, .41), axis=-1) - .019, (.03, s * .034 - .03, .37), (.11, s * .034 + .03, .45), "eye", .008) if on else bx(f"e{s}", T3(.080, s * .034, .40), (.006, .020, .006), "eye", 0))
    group("r0", lambda: rodk("rod0", 0)); group("r1", lambda: rodk("rod1", 1))
    def cn(): nets("c", lambda p: cone(p, A_(0, 0, .05), A_(0, 0, .26), .125, .075), (-.15, -.15, -.1), (.15, .15, .36), "con0", .018); [bx(f"e{s}", T3(.112, s * .042, .17) @ E(0, 0, 0), (.006, .024, .007), "eye", 0) for s in (-1, 1)]; bx("m", T3(.118, 0, .11), (.005, .012, .006), "eye", 0)
    group("cn", cn); fix(); RD = []; CN = []
    for k in range(430):
        r = 3.25 * math.sqrt((k + .5) / 430); t = k * 2.39996; RD.append((r * math.cos(t), r * math.sin(t))) if r > .74 else None
    CN = [(0, 0)] + [(.29 * math.cos(TAU * k / 6), .29 * math.sin(TAU * k / 6)) for k in range(6)] + [(.55 * math.cos(TAU * (k + .5) / 11), .55 * math.sin(TAU * (k + .5) / 11)) for k in range(11)]
    def build(p, i):
        out = {}; u = ss(i, 20, 29); y = 1.10 * u; x = .30 * u; fl = .03 * math.sin(i * .5); bm = ss(i, 3, 8); out["spot"] = V((x, y, .5)); out["ctr"] = V((0, 0, .3)); gm = T3(x + .05, y, .74 + fl) @ E(0, -22, 0) @ SC_(.43 * (.4 + .6 * bm)); put(f"gh{(i // 2) % 6}", gm); out["gh"] = gm @ V((.2, 0, .9))
        for k in range(14):                                                                              # 비치는 빛 줄기
            a = TAU * k / 14 + i * .05; rod(f"bm{k}", (x + .05 + .14 * math.cos(a), y + .14 * math.sin(a), .78), (x + .42 * math.cos(a), y + .42 * math.sin(a), .05 + bz(math.hypot(x, y))), .010, "rod1", .014, 5) if bm > .5 else None
        for j, (a, b) in enumerate(RD):
            d = math.hypot(a - x, b - y); on = bm > .5 and d < .74; h = .16 * abs(math.sin(i * .9 + j)) if on else .012 * math.sin(i * .35 + j); rr = math.hypot(a, b); put("r1" if on else "r0", T3(a, b, bz(rr) + h) @ E(0, 10, 0) @ SC_(1.12 if on else 1))
        for j, (a, b) in enumerate(CN): put("cn", T3(a, b, bz(math.hypot(a, b))) @ E(3 * math.sin(i * .3 + j), 12, 0) @ Matrix.Diagonal((1, 1, 1 + .03 * math.sin(i * .4 + j), 1)))
        return dict(a=out, cam=mixc(mixc(((3.1, 0, 2.7), (0, 0, .88), 58), CD, ss(i, 0, 9)), ((4.1, .85, 3.4), (.1, .84, .88), 60), ss(i, 20, 36)))
    return loop(n, build, CD, sun=(.45, .80, 1.0), amb=.20, pow=3.0)

# e) 무작위 타일 벽: 여기 얼굴이 있나?
CE = ((5.4, .0, 1.62), (0, .0, 1.56), 62); TS = .088
def s_e(n=46):
    cap_kit(); [group(f"n{k}", lambda k=k: (bx("t", I4, (.05, TS * .47, TS * .47), f"n{k}", .010))) for k in range(5)]; rs = np.random.RandomState(174); NY, NZ = 34, 46; g = rs.rand(NZ // 4 + 3, NY // 4 + 3); yy, zz = np.meshgrid(np.arange(NY) / 4, np.arange(NZ) / 4)
    i0, j0 = zz.astype(int), yy.astype(int); u, v = zz - i0, yy - j0; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v); sm = (g[i0, j0] * (1 - v) + g[i0, j0 + 1] * v) * (1 - u) + (g[i0 + 1, j0] * (1 - v) + g[i0 + 1, j0 + 1] * v) * u; q_ = .72 * sm + .28 * rs.rand(NZ, NY); rk = q_.ravel().argsort().argsort().reshape(q_.shape) / q_.size; lv = (rk * 5).astype(int)
    bx("bk", T3(-.16, 0, 1.6), (.03, 2.2, 2.6), "n0", 0); bx("fl", T3(1.5, 0, -.02), (2, 3, .02), "asph", 0); fix()
    def build(p, i):
        for a in range(NZ):
            for b in range(NY): k = lv[a, b]; ap = ss(i - .10 * abs(a - 26) - .10 * abs(b - 17), 0, 4); put(f"n{k}", T3(-.20 + .18 * ap + .020 * k + .022 * math.sin(i * .45 + a * .45 + b * .30), (b - NY / 2 + .5) * TS, .02 + a * TS))
        w = math.sin(i * .5); q = sol("s", pose(head=(-9 + 2 * w, 9 * ss(i, 14, 20) * (1 - 2 * ss(i, 28, 34)), 5 * w), hr=mix((.10, -.28, .9), (.30, -.14, 1.50), ss(i, 20, 26)), er=(0, -1, -.3)), T3(1.35, .0, -.62) @ E(0, 0, 180), cut=("legs", "boot0", "boot1")) if False else person("s", pose(head=(-9 + 2 * w, 9 * ss(i, 14, 20) * (1 - 2 * ss(i, 28, 34)), 5 * w)), {**SOL}, (), T3(1.5, -.03, -.66) @ E(0, 0, 180), cut=("legs", "boot0", "boot1")); put("fcap", q["Mh"] @ SC_(q["U"]) @ T3(-.012, 0, .035) @ E(0, -15, 0))
        return dict(a=dict(head=q["head"]), cam=mixc(CE, ((4.9, .10, 1.60), (0, .02, 1.56), 62), i / n))
    return loop(n, build, CE, sun=(.75, .70, .80), amb=.20, pow=3.0)

# f) 무작위 사진 100장, 그중 34장이 얼굴로 보인다
CF = ((6.9, .35, 1.66), (0, .10, 1.78), 62); PS = .176
def s_f(n=54):
    ghost_kit(); rs = np.random.RandomState(9)
    def card_(v, fc):
        bx("c", I4, (.012, PS * .45, PS * .45), "mustard" if fc else "n4", .006); r = np.random.RandomState(v)
        if not fc: [bx(f"d{a}{b}", T3(.014, (a - 3.5) * PS * .105, (b - 3.5) * PS * .105), (.004, PS * .052, PS * .052), f"n{r.randint(0, 4)}", 0) for a in range(8) for b in range(8) if r.rand() < .74]
        else:
            [bx(f"e{s}", T3(.016, s * PS * .17, PS * .12), (.006, PS * .06, PS * .09), "eye", .004) for s in (-1, 1)]; bx("m", T3(.016, 0, -PS * .17), (.006, PS * .15, PS * .05), "eye", .004)
    [group(f"c{v}", lambda v=v: card_(v, 0)) for v in range(6)]; group("cf", lambda: card_(0, 1)); pick = list(rs.permutation(100)[:34]); od = {int(k): j for j, k in enumerate(pick)}
    for k in range(12): bx(f"wl{k}", T3(-.10, -2.75 + .5 * k, 1.8), (.04, .245, 2.6), ("rod0", "n1")[k % 2], .01)
    bx("fl", T3(1.5, 0, -.5), (2.4, 4, .02), "asph", 0); bx("fr", T3(-.03, 0, 1.66), (.03, .94, .94), "wood", .02); [bx(f"fe{s}{a}", T3(.02, *((s * .94, 1.66) if a else (0, 1.66 + s * .94))), (.05, .05 if a else .99, .99 if a else .05), "khaki", .012) for s in (-1, 1) for a in (0, 1)]; fix()
    def build(p, i):
        out = {}; cnt = 0
        for k in range(100):
            y, z = (k % 10 - 4.5) * PS, 1.66 + (4.5 - k // 10) * PS; j = od.get(k); t0 = 13 + .78 * (j or 0); u = ss(i, t0, t0 + 4) if j is not None else 0; cnt += u > .5; bo = .10 * math.sin(math.pi * u); put("cf" if u > .5 else f"c{k % 6}", T3(.05 + bo, y, z) @ E(0, 0, 180 * u + (180 if u > .5 else 0)) @ E(1.2 * math.sin(i * .4 + k), 0, 0) @ SC_(1 + .5 * bo))
        out["n"] = V((cnt, 0, 0)); G_ = T3(.85, 1.04 + .04 * math.sin(i * .3), .02 + .03 * math.sin(i * .5)) @ E(5 * math.sin(i * .45), 0, -34); g = ghost(G_, i, .88); out["gh"] = g; h = G_ @ V((.20, -.46, .76)); tip = V((.35, .15 + .35 * math.sin(i * .33), 1.05 + .28 * math.sin(i * .5))); rod("pt", h, tip, .016, "wood", .010, 7); nets("ptb", lambda p_: np.linalg.norm(p_ - A_(*tip), axis=-1) - .03, tip - V((.05,) * 3), tip + V((.05,) * 3), "red", .008)
        return dict(a=out, cam=mixc(CF, ((6.5, -.20, 1.62), (0, .10, 1.78), 62), i / n))
    return loop(n, build, CF, sun=(.70, .80, .75), amb=.20, pow=3.0)

# g) 끼아아악: 아래에서 올려다본다
CG = ((3.9, -.15, .62), (0, .0, 1.35), 58)
def s_g(n=30):
    kits(); wood_(12, 13, -4.4, 5.6); lp = hut(T3(-1.25, .95, 0) @ E(0, 0, -14)); bush(-.8, -1.15, 1.3, 41); bush(-1.3, -.55, 1.1, 42); fix(); rn = random.Random(5); LF = [(rn.uniform(-1, 1), rn.uniform(.6, 2.2), rn.uniform(0, 360), rn.uniform(.6, 1.2)) for _ in range(30)]
    def build(p, i):
        out = dict(lamp=lp, moon=V((-60, -8, 46))); t = max(0, i - 4) / 12; j = max(0, 1.25 * t - 1.35 * t * t) if i > 4 else 0; sh = math.sin(i * 2.6) * (i > 4); u = ss(i, 4, 6)
        M = T3(0, .12 + .012 * sh, j) @ E(1.5 * sh, 0, 4); q = sol("s", pose(head=(2 - 12 * u, 2 * sh, -6), hl=mix((.10, .30, .90), (.10, .56, 1.62), u), hr=mix((.20, -.30, .95), (.10, -.56, 1.62), u), el=(0, 1, -.2), er=(0, -1, -.2), gl=(0, .3, 1), gr=(0, -.3, 1), fl=(.05, .11 + .16 * u, .09 + .12 * u), fr=(.05, -.11 - .16 * u, .09 + .12 * u)), M, cap=False)
        face(q, nm="f", **(FACES["sleepy"] if i < 4 else {**FACES["shock"], "eL": (1.34, 0, 0, .004 * sh, 0, .013), "eR": (1.34, 0, 0, .004 * sh, 0, .013)})); tc = max(0, i - 4) / 12; hz_ = 1.55 * tc - 1.25 * tc * tc; put("fcap", q["Mh"] @ SC_(q["U"]) @ T3(-.012, 0, .035) @ E(0, -15, 0) if i < 5 else T3(-.02 - .1 * tc, .12 + .34 * tc, 1.66 + max(-.9, hz_)) @ E(200 * tc, 50 * tc, 90 * tc) @ SC_(1.34)); out["head"] = q["head"]; out["src"] = V((-.9, -1.0, .9))
        for k, (y, v, a, s) in enumerate(LF):
            t2 = (i - 4) / 14
            if 0 < t2: c = V((-.5 + .8 * t2, -1.05 + y * .5 + y * t2 * 1.1, .6 + v * 1.5 * t2 - 1.6 * t2 * t2)); c.z > 0 and mesh(f"lf{k}", [c + E(a, a * 2 + 300 * t2, a) @ V(v_) * s for v_ in ((-.07, 0, 0), (0, .035, .01), (.07, 0, 0), (0, -.035, .01))], [(0, 1, 2, 3)], ("nlf", "nlf2")[k % 2])
        return dict(a=out, cam=mixc(CG, ((3.5, -.12, .70), (0, .05, 1.52), 58), ss(i, 4, 10)))
    return loop(n, build, CG, **NIGHT_)

# h) 수풀에서 고라니
CH = ((3.3, -.25, 1.02), (0, .0, .98), 60)
def s_h(n=46):
    kits(); wood_(15, 13, -4.2, 5.0); [bush(x, y, k, 50 + j) for j, (x, y, k) in enumerate(((-.5, -.95, 1.3), (-.5, .95, 1.3), (-1.3, 0, 1.4), (.35, -.72, .75), (.35, .75, .75)))]; fix()
    def build(p, i):
        out = dict(moon=V((-60, 9, 24))); a = hop(i, 0, 5, 1.5); scr = ss(i, 1, 4) * (1 - ss(i, 19, 23)); v = math.sin(i * 2.7) * scr; tilt = ss(i, 26, 31) * (1 - ss(i, 39, 43)); bl = max(0, 1 - abs(i - 25) / 1.5) + max(0, 1 - abs(i - 37) / 1.5)
        q = gorani(T3(-.55 + .25 * a, .02, -.30 + .28 * a) @ E(.8 * v, -5 * scr, 0) @ SC_(.92), (-16 * scr + 1.5 * v + 3, 17 * tilt, 2 * v), (36 + 4 * v) * scr, scr, (0, 0), bl, 6 * v - 14 * scr, 1.5); out["head"], out["mouth"] = q["head"], q["mouth"]
        return dict(a=out, cam=mixc(CH, ((2.85, -.10, 1.08), (0, .0, 1.03), 60), ss(i, 18, 40)))
    return loop(n, build, CH, **NIGHT_)

# i) 휴… 그런데 뒤에 저건?
CI = ((5.3, .08, 1.45), (0, .10, 1.28), 62)
def s_i(n=44):
    kits(); wood_(9, 13, -5.2, 5.4); [bush(x, y, k, 60 + j) for j, (x, y, k) in enumerate(((-2.1, -1.5, 1.0), (-2.0, 1.55, 1.1), (-2.2, .1, .75)))]; fix()
    def build(p, i):
        out = dict(moon=MOON_); ex = ss(i, 2, 8) * (1 - ss(i, 9, 14)); fz = ss(i, 24, 28); gy = -1.9 + 1.96 * ss(i, 12, 34) ; lk = max(-.034, min(.034, (gy) * .03)); sh = math.sin(i * 2.5) * (i > 30)
        q = sol("s", pose(head=(6 * ex - 4, -3, (-30 * (1 - ss(i, 9, 14))) * (i < 24)), chest=(4 * ex, 0, 0), hl=mix((.14, .24, 1.06), (.10, .42, 1.16), fz), hr=mix((.10, -.30, .92), (.34, -.34, 1.12), 1 - fz), el=(0, 1, -.3), er=(0, -1, -.3)), T3(.05, .42, .004 * sh) @ E(.7 * sh, 0, -5))
        face(q, nm="f", **({**FACES["smug"], "eL": None, "eR": None, "mouth": "o"} if i < 10 else {**FACES["smug"], "look": (-.02, 0)} if i < 20 else {**mixf("sad", "shock", ss(i, 24, 28)), "look": (-.034, .006)}))
        g = gorani(T3(-.10, -.44, 0) @ E(.7 * sh, 0, 8) @ SC_(1.0), (2 - 5 * ex, -4, 24 * (1 - ss(i, 9, 14)) * (i < 24)), 7 * ex, ss(i, 24, 28), (.016 * ss(i, 20, 24), .0), 1 if i < 9 else 0, 0 - 12 * fz, 1.35); out["ghx"] = ghost(T3(-2.0, gy, .86 + .035 * math.sin(i * .5)) @ E(5 * math.sin(i * .4), 0, -2), i, 1.05); out["head"], out["gor"] = q["head"], g["head"]
        return dict(a=out, cam=mixc(CI, ((5.05, .10, 1.42), (0, .12, 1.58), 62), ss(i, 13, 22)))
    return loop(n, build, CI, **NIGHT_)

# j) 둘 사이에 낀 나
CJ = ((5.5, .08, 1.62), (0, .10, 1.42), 56)
def s_j(n=52):
    kits(); wood_(21, 13, -4.6, 5.4); bush(-1.6, -1.3, 1.1, 70); bush(-1.6, 1.3, 1.1, 71); [LD.log((-.35, s * .98, 0), (-.40, s * 1.02, 3.6), .17, 80 + s, "wood") for s in (-1, 1)]; fix()
    def build(p, i):
        out = dict(moon=V((-60, 2.2, 27))); f = math.sin(TAU * i / 26); a, b = ss(i, 1, 6), ss(i, 4, 9); sh = math.sin(i * 2.4)
        q = sol("s", pose(head=(-2, 0, 34 * f), chest=(2, 0, 6 * f), hl=(.30, .13, 1.12 + .008 * sh), hr=(.30, -.13, 1.12 + .008 * sh), el=(0, 1, -.6), er=(0, -1, -.6), gl=(0, -1, .3), gr=(0, 1, .3)), T3(.25, 0, 0)); face(q, nm="f", **{**mixf("shock", "sad", .5 + .5 * math.cos(TAU * i / 26)), "look": (.032 * f, 0), "mouth": "wob"})
        out["gh"] = ghost(T3(-.55, -1.15 + .50 * a, .14 + .05 * math.sin(i * .5)) @ E(10 + 4 * math.sin(i * .4), 0, 26), i, 1.12); g = gorani(T3(-.70, 1.12 - .32 * b, .02) @ E(0, 0, -24) @ SC_(1.06), (2 + 2 * math.sin(i * .5), -9, 0), 0, 0, (0, 0), max(0, 1 - abs(i % 21 - 12) / 1.5), 4 * sh, 1.45); out["gor"] = g["head"]; out["head"] = q["head"]
        return dict(a=out, cam=mixc(CJ, ((5.1, .08, 1.58), (0, .10, 1.42), 56), i / n))
    return loop(n, build, CJ, **NIGHT_)
SHOTS = {k: (lambda f=f: shot(f)) for k, f in dict(a=s_a, b=s_b, c=s_c, cg=lambda: s_c(only=1), d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i, j=s_j).items()}
if __name__ == "__main__": main(SHOTS)
