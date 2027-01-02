"""MD173 비둘기 계획 3D(1940년대 연구실, 개략. 국기·표식·실제 장치 구조는 그리지 않는다. 다치는 장면 없음). 앞=+X(카메라 쪽), 화면 오른쪽=+Y.
  pigeon_kit() / pigeon(M, neck=(앞, 옆, 위), look=(숙임°, 기울임°, 돌림°), lid=(왼, 오른) 눈꺼풀, eye=(좌우°, 위아래°), jacket=조끼, flap=날개°, walk=φ)   키 약 .7m
샷: a 화면 너머에서 쪼는 조종사 / b 구름 위 글라이더 / c 쪼면 낟알 / d 세 마리 다수결 / e 시끄러워도 / f 심사하는 날 / g 짐 싸는 비둘기 / h 6년 뒤 / i 맡긴다·못 맡긴다
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_pigeon.py <샷,…> px3/MD173 [장 번호,…]"""
from assets_px_watch3 import *
import assets_px_watch3 as W3
Q_ = S.M; Q_["winb"] = (.35, .95, .25); Q_["pgray"] = (.30, .34, .50); Q_["plum"] = (.42, .10, .42)                                      # 2D 쪽 색표는 px_md173.py
lerp = lambda a, b, u: tuple(x + (y - x) * u for x, y in zip(a, b))
mixc = lambda a, b, u: (lerp(a[0], b[0], u), lerp(a[1], b[1], u), a[2] + (b[2] - a[2]) * u)
HZ = lambda cam: (lambda a, b: V((a.x + (b.x - a.x) * 9000, a.y + (b.y - a.y) * 9000, a.z)))(V(cam[0]), V(cam[1]))
# ---------------- 비둘기 ----------------
ER = .056                                                                                               # 눈알 반지름
def pigeon_kit():
    def bf(p, g=0.):
        d = ell(p, T3(-.02, 0, .255) @ E(0, -30, 0), (.235 + g, .150 + g, .160 + g)); d = smin(d, ell(p, T3(.085, 0, .315), (.140 + g, .142 + g, .150 + g)), .07); return smin(d, cone(p, A_(-.12, 0, .20), A_(-.27, 0, .105), .095 + g, .050 + g), .05)
    def body():
        nets("b", lambda p: bf(p) - .005 * vn(p / .035), (-.36, -.20, .02), (.28, .20, .52), "pgray", .011); nets("bb", lambda p: np.maximum(bf(p, .006), .20 - p[..., 2] + .35 * np.abs(p[..., 1]) - 1.1 * np.clip(-p[..., 0], 0, 1) * 0 - .0) if False else np.maximum(bf(p, .006), p[..., 2] - .20 + .25 * p[..., 0]), (-.30, -.20, .03), (.28, .20, .34), "snow", .011)
        for k in range(5): a = (k - 2) * 7; bx(f"t{k}", T3(-.22, 0, .125) @ E(0, -24, a) @ T3(-.15, 0, .004 * (k % 2)), (.15, .030, .008), ("pgray", "denim")[k % 2], .005)
        for k in range(5): a = (k - 2) * 7; bx(f"te{k}", T3(-.22, 0, .125) @ E(0, -24, a) @ T3(-.285, 0, .004 * (k % 2)), (.022, .031, .010), "denim", .005)
    group("pg_body", body)
    def wing():                                                                                        # 원점=어깨, 왼쪽(+Y) 날개. 접은 모양
        W_ = lambda p, g=0.: smin(ell(p, T3(-.12, .018, -.075) @ E(0, -26, 0), (.190 + g, .030 + g, .100 + g)), cone(p, A_(-.20, .012, -.11), A_(-.36, -.02, -.185), .045 + g, .018 + g), .04)
        nets("w", lambda p: W_(p) - .005 * np.abs(np.sin(p[..., 0] * 55 + p[..., 2] * 30)) , (-.42, -.06, -.26), (.10, .09, .05), "pgray", .009)
        for k, c in enumerate((-.13, -.215)): nets(f"wb{k}", lambda p, c=c: np.maximum(W_(p, .007), np.abs(p[..., 0] - c - .45 * (p[..., 2] + .09)) - .017), (-.36, -.06, -.26), (.05, .10, .05), "denim", .008)
        nets("wt", lambda p: np.maximum(W_(p, .007), p[..., 0] + .275), (-.42, -.06, -.26), (-.2, .09, .0), "denim", .009)
    group("pg_wing", wing)
    def jacket():                                                                                      # 몸을 감싼 조끼(양말처럼 부드러운 천)
        nets("j", lambda p: np.maximum(bf(p, .024) - .006 * np.sin(p[..., 0] * 95 + 40 * p[..., 2]) * .8 - .004 * vn(p / .03), np.maximum(-.235 - p[..., 0], (p[..., 2] - .415) + .55 * (p[..., 0] - .09))), (-.34, -.24, .02), (.30, .24, .54), "cream", .010)
        for c in (-.07, .05): nets(f"js{c}", lambda p, c=c: np.maximum(bf(p, .034), np.abs(p[..., 0] - c + .35 * (p[..., 2] - .25)) - .013), (-.34, -.25, .02), (.30, .25, .54), "red", .009)
        bx("jb", T3(.030, 0, .435) @ E(0, 20, 0), (.026, .030, .012), "mustard", .004)
    group("pg_jacket", jacket)
    def head():                                                                                        # 원점=머리 중심
        nets("h", lambda p: smin(ell(p, I4, (.130, .120, .122)), ell(p, T3(.055, 0, -.030), (.085, .080, .070)), .04) - .003 * vn(p / .025), (-.16, -.15, -.15), (.18, .15, .15), "pgray", .008)
        for s in (-1, 1): nets(f"ce{s}", lambda p, s=s: ell(p, T3(.140, s * .018, .004), (.030, .020, .018)), (.09, s * .018 - .03, -.03), (.19, s * .018 + .03, .04), "snow", .005)
        nets("bu", lambda p: np.maximum(smin(cone(p, A_(.12, 0, -.020), A_(.205, 0, -.034), .034, .019), cone(p, A_(.205, 0, -.034), A_(.232, 0, -.055), .018, .006), .01), -.034 - p[..., 2] - .25 * np.clip(p[..., 0] - .19, 0, 1) * 4 * .2), (.07, -.05, -.08), (.25, .05, .03), "mustard", .005)
    group("pg_head", head)
    group("pg_jaw", lambda: nets("bl", lambda p: np.maximum(cone(p, A_(0, 0, -.004), A_(.090, 0, -.010), .027, .008), p[..., 2] - .002), (-.04, -.04, -.04), (.11, .04, .02), "copper", .005))
    group("pg_ball", lambda: nets("e", lambda p: np.linalg.norm(p, axis=-1) - ER, (-.07,) * 3, (.07,) * 3, "white_", .006))
    def pup(r, n):
        def f(): cap = lambda p, a, g: np.maximum(np.linalg.norm(p, axis=-1) - ER - g, a - p[..., 0] / np.maximum(1e-6, np.linalg.norm(p, axis=-1))); nets("i", lambda p: np.maximum(np.linalg.norm(p, axis=-1) - ER - .003, (math.cos(r + .22) - p[..., 0] / np.maximum(1e-6, np.linalg.norm(p, axis=-1))) * ER), (.0, -.07, -.07), (.07, .07, .07), "lens", .004); nets("p", lambda p: np.maximum(np.linalg.norm(p, axis=-1) - ER - .006, (math.cos(r) - p[..., 0] / np.maximum(1e-6, np.linalg.norm(p, axis=-1))) * ER), (.0, -.07, -.07), (.07, .07, .07), "eye", .004); nets("g", lambda p: ell(p, T3(ER * .93, .016, .018), (.012, .011, .012)), (.02, -.01, -.01), (.08, .04, .04), "cream", .003)
        group(n, f)
    pup(.50, "pg_pup"); pup(.27, "pg_dot")
    group("pg_lid", lambda: nets("l", lambda p: np.maximum(np.linalg.norm(p, axis=-1) - ER - .010, -p[..., 2]), (-.075, -.075, -.01), (.075, .075, .075), "pgray", .006))
    def foot():
        rod("lg", (0, 0, .11), (0, 0, .018), .017, "muscle2", .015, 10)
        for k, a in enumerate((0, 32, -32, 180)): l = .075 if k < 3 else .045; c, s = math.cos(R(a)), math.sin(R(a)); nets(f"to{k}", lambda p, c=c, s=s, l=l: cone(p, A_(0, 0, .016), A_(c * l, s * l, .009), .016, .010), (-.07, -.07, -.01), (.10, .07, .05), "muscle2", .006)
    group("pg_foot", foot)
def pigeon(M, neck=(0, 0, 0), look=(0, 0, 0), lid=(-62, -62), eye=(0, 0), jacket=False, flap=(0, 0), walk=None, mouth=0.0, big=1.0, dot=False, brow=None, feet=True, lean=0.0, nm="p"):
    """lid: -62 활짝, 0 반쯤, 75 감음. eye: 눈동자(화면 오른쪽°, 위°). brow: 눈썹 기울기(+화남, -슬픔). dot: 놀란 작은 눈동자"""
    w = 0 if walk is None else math.sin(TAU * walk); B = M @ T3(0, .012 * w, .008 * abs(w)) @ E(4 * w, lean, 0); put("pg_body", B)
    if jacket: put("pg_jacket", B)
    for s in (1, -1):
        if not jacket: put("pg_wing", B @ T3(.10, s * .148, .375) @ E(s * flap[0 if s > 0 else 1], 0, 0) @ Matrix.Diagonal((1, s, 1, 1)))
        l, x = (0, 0) if walk is None else (max(0, math.sin(TAU * walk + (0 if s < 0 else math.pi))), .05 * math.cos(TAU * walk + (0 if s < 0 else math.pi)))
        if feet: put("pg_foot", M @ T3(.015 + x, s * .068, .035 * l) @ E(0, 24 * l, s * 10))
    hc = V((.155 + neck[0], neck[1], .600 + neck[2])); a, b = V((.085, 0, .345)), hc + V((-.025, 0, -.045)); c = (a + b) / 2 + V((-.02 - .25 * neck[0], 0, .03)); P_ = [B @ (a * (1 - u) ** 2 + c * 2 * u * (1 - u) + b * u * u) for u in (k / 10 for k in range(11))]; sc = M.to_3x3().col[0].length
    tube("nk1" + nm, P_[:6], [(.126 - .0030 * k) * sc for k in range(6)], "teal", 18); tube("nk2" + nm, P_[5:], [(.111 - .0028 * k) * sc for k in range(6)], "plum", 18)
    H = B @ Matrix.Translation(hc) @ E(look[1], look[0], look[2]) @ SC_(1.10); put("pg_head", H); put("pg_jaw", H @ T3(.120, 0, -.040) @ E(0, 34 * mouth, 0))
    for j, s in enumerate((1, -1)):
        C = H @ T3(.066, s * .072, .030) @ E(0, 0, s * 20) @ SC_(big); put("pg_ball", C); put("pg_dot" if dot else "pg_pup", C @ E(0, -eye[1], eye[0] - s * 9)); put("pg_lid", C @ E(0, lid[j], 0) @ E(0, 0, 0))
        if brow is not None: rod(f"br{nm}{s}", H @ V((.118, s * .030, .098 - .040 * brow)), H @ V((.085, s * .120, .098 + .040 * brow)), .012 * sc, "denim", .008 * sc, 8)
    return dict(head=H @ V((0, 0, 0)), beak=H @ V((.232, 0, -.05)), eyeL=H @ V((.12, .08, .03)), body=B @ V((0, 0, .25)), H=H, B=B)
def pk(x, w=.5):
    """쪼기 한 번(x 0~1): 빠르게 나가고 천천히 돌아온다"""
    x %= 1; return ease(x / (.28 * w * 2)) if x < .28 * w * 2 else 1 - ease((x - .28 * w * 2) / (1 - .28 * w * 2))

# ---------------- 표적 화면·소품 ----------------
def ring(nm, c, r, w, col, d=.05, n=40, ax="x"):
    """테(가운데 c, 반지름 r, 폭 w, 두께 d). 축=X"""
    c = V(c); vs, fs = [], []
    for k in range(n):
        a = TAU * k / n; u = V((0, math.cos(a), math.sin(a)))
        for rr, x in ((r, -d / 2), (r + w, -d / 2), (r + w, d / 2), (r, d / 2)): vs.append(c + u * rr + V((x, 0, 0)))
    for k in range(n):
        i, j = 4 * k, 4 * ((k + 1) % n)
        for q in range(4): fs.append((i + q, i + (q + 1) % 4, j + (q + 1) % 4, j + q))
    return mesh(nm, vs, fs, col)
def mark_kit():
    """모래밭에 그린 시험용 하얀 표시(고리 + 점). 사람·도시·배가 아닌 단순한 무늬"""
    def f(): ring("m", (0, 0, 0), .070, .030, "snow", .012, 28); rod("md", (-.006, 0, 0), (.006, 0, 0), .026, "red", None, 18)
    group("mark", f); group("grain", lambda: nets("g", lambda p: ell(p, I4, (.026, .016, .014)), (-.04,) * 3, (.04,) * 3, "mustard", .007))
def scope(M, r=.30, c="steel", back=True, nm="sc"):
    """둥근 화면: 테 + 뒤판(청록)"""
    o0 = set(bpy.data.objects); ring(nm + "r", (0, 0, 0), r, .045, c, .09); [rod(f"{nm}b{k}", (.045, (r + .022) * math.cos(a), (r + .022) * math.sin(a)), (.058, (r + .022) * math.cos(a), (r + .022) * math.sin(a)), .013, "mustard", None, 8) for k, a in enumerate(x * TAU / 8 for x in range(8))]; back and rod(nm + "p", (-.03, 0, 0), (-.01, 0, 0), r + .01, "ice", None, 40); bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - o0: o.matrix_world = M @ o.matrix_world
def glider():
    """글라이더(개략): +X가 코. 코는 유리 테만, 표식 없음"""
    prof = [(-2.6, .10), (-2.0, .22), (-1.0, .36), (0, .44), (.55, .45)]; n = 24; vs = [V((x, r * math.cos(TAU * k / n), r * math.sin(TAU * k / n))) for x, r in prof for k in range(n)]; mesh("gf", vs, [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(4) for k in range(n)] + [tuple(range(n))[::-1]], "cream", True)
    for x, r in ((-1.0, .365), (-.25, .43), (.55, .46)): ring(f"gr{x}", (x, 0, 0), r - .01, .035, "khaki" if x < .5 else "mustard", .06)
    for s in (-1, 1):
        mesh(f"gw{s}", [V(q) for q in ((.15, s * .35, .12), (-.75, s * .35, .08), (-.72, s * 2.55, .30), (-.18, s * 2.55, .32), (.15, s * .35, .03), (-.75, s * .35, .03), (-.72, s * 2.55, .27), (-.18, s * 2.55, .27))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 3, 7, 4), (1, 5, 6, 2), (3, 2, 6, 7), (0, 4, 5, 1)], "canopy"); bx(f"gs{s}", T3(-.30, s * 1.5, .205) @ E(s * 5, 0, 0), (.36, .09, .045), "red", .01)
        mesh(f"gt{s}", [V(q) for q in ((-2.05, s * .12, .10), (-2.55, s * .12, .10), (-2.62, s * .92, .14), (-2.30, s * .92, .14), (-2.3, s * .5, .06))], [(0, 1, 2, 3), (0, 4, 3), (1, 4, 2), (0, 1, 4)], "canopy")
    mesh("gv", [V(q) for q in ((-2.0, .03, .2), (-2.62, .03, .12), (-2.72, .02, .95), (-2.40, .02, .95), (-2.0, -.03, .2), (-2.62, -.03, .12), (-2.72, -.02, .95), (-2.40, -.02, .95))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 3, 7, 4), (1, 5, 6, 2), (3, 2, 6, 7)], "red")
    for k in range(6):                                                                                  # 코의 유리 살
        a = TAU * k / 6 + .52; rod(f"gn{k}", (.56, .46 * math.cos(a), .46 * math.sin(a)), (1.18, .25 * math.cos(a), .25 * math.sin(a)), .018, "steel", None, 6)
    ring("gq", (1.18, 0, 0), .235, .035, "mustard", .05); ring("gq2", (.88, 0, 0), .345, .022, "steel", .03); bx("gfl", T3(.80, 0, -.30), (.26, .20, .025), "wood", .006); rod("gbk", (.44, 0, 0), (.47, 0, 0), .445, "teal", None, 28)
def lab(wins=((-1.25, .55), (1.25, .55)), shelf=True):
    """연구실(옛 제분소 위층): 마루·벽·창 + 곡식 자루와 선반"""
    room(wins, sun=True)
    if shelf:
        for z in (1.45, 2.05): bx(f"sf{z}", T3(WX + .22, 0, z), (.20, .58, .025), "wood", .006)
        rn = random.Random(6)
        for k in range(9): y = -.48 + .12 * k; h = rn.uniform(.10, .19); bx(f"bk{k}", T3(WX + .22, y, 1.475 + h), (.13, .045, h), ("red", "mustard", "denim", "cream", "teal")[k % 5], .006)
        for k in range(4): rod(f"jr{k}", (WX + .24, -.42 + .28 * k, 2.075), (WX + .24, -.42 + .28 * k, 2.29), .085, ("glass", "mustard", "glass", "bone")[k], None, 16); rod(f"jl{k}", (WX + .24, -.42 + .28 * k, 2.29), (WX + .24, -.42 + .28 * k, 2.33), .09, "red", None, 16)
def sack(x, y, k=1.0, nm="sk", z=0): nets(nm, lambda p: smin(ell(p, T3(x, y, z + .30 * k), (.27 * k, .25 * k, .33 * k)), cone(p, A_(x, y, z + .55 * k), A_(x, y, z + .72 * k), .09 * k, .13 * k), .06) - .020 * vn(p / .07), (x - .35 * k, y - .35 * k, z), (x + .35 * k, y + .35 * k, z + .9 * k), "khaki", .020); rod(nm + "t", (x, y, z + .57 * k), (x, y, z + .61 * k), .105 * k, "red", None, 14)
LAB = dict(top="cream", bot="denim", boot="boot", hat="hair", nape=-.1, cargo=False, face="none")
SUIT = lambda c, h="hair": dict(top=c, bot="denim", boot="boot", hat=h, nape=-.1, cargo=False, face="none")
def glasses(q, nm="gl"):
    for s in (-1, 1):
        P_ = [q["Mh"] @ (V((.262 - .02 * abs(math.cos(a)), s * .088 + .070 * math.cos(a), -.035 + .070 * math.sin(a))) * q["U"]) for a in (TAU * k / 20 for k in range(21))]; tube(f"{nm}{s}", P_, [.011] * 21, "gun", 6)
    rod(nm + "b", q["Mh"] @ (V((.262, -.02, -.03)) * q["U"]), q["Mh"] @ (V((.262, .02, -.03)) * q["U"]), .010, "gun")

# a) 화면 너머: 비둘기가 보는 이 쪽으로 콕콕 쫀다
CA = ((4.35, .0, 1.06), (0, 0, 1.04), 62); ZA, XA = .96, .86
def s_a(n=42):
    pigeon_kit(); mark_kit(); ring("fr", (XA, 0, ZA), .56, .085, "mustard", .12, 56); ring("fr2", (XA + .05, 0, ZA), .645, .035, "gun", .10, 56); [rod(f"fb{k}", (XA + .06, .603 * math.cos(a), ZA + .603 * math.sin(a)), (XA + .085, .603 * math.cos(a), ZA + .603 * math.sin(a)), .024, "steel", None, 10) for k, a in enumerate((x + .5) * TAU / 12 for x in range(12))]
    for k, x in enumerate((.55, -.15, -.85, -1.55)): ring(f"hp{k}", (x, 0, .98), 1.02 - .10 * k, .07, "steel", .08, 48)
    for k, a in enumerate((-8, 28, 62, 90, 118, 152, 188)): rod(f"lg{k}", (.55, 1.05 * math.cos(R(a)), .98 + 1.05 * math.sin(R(a))), (-1.55, .75 * math.cos(R(a)), .98 + .75 * math.sin(R(a))), .034, "khaki", None, 8)
    for k in range(7):                                                                                  # 아래쪽 막힌 판
        a0, a1 = R(188 + 23.5 * k), R(188 + 23.5 * (k + 1)); f = lambda x, r, a: V((x, r * math.cos(a), .98 + r * math.sin(a))); mesh(f"pn{k}", [f(.55, 1.06, a0), f(.55, 1.06, a1), f(-1.55, .76, a1), f(-1.55, .76, a0)], [(0, 1, 2, 3)], ("uni", "uni2")[k % 2])
    bx("ds", T3(.30, 0, .18), (.50, .74, .05), "wood", .01); bx("dk", T3(.80, 0, .17), (.05, .80, .16), "gun", .02); [(rod(f"dl{k}", (.84, -.60 + .30 * k, .18), (.875, -.60 + .30 * k, .18), .085, "steel", None, 18), rod(f"dm{k}", (.87, -.60 + .30 * k, .18), (.882, -.60 + .30 * k, .18), .068, "cream", None, 18)) for k in range(5)]
    bx("dn", T3(.86, 0, -.22), (.05, 1.3, .30), "uni2", .02); [rod(f"dv{k}", (.91, -.9 + .2 * k, -.02), (.925, -.9 + .2 * k, -.02), .020, "steel", None, 8) for k in range(10)]; fix()
    def build(p, i):
        my, mz = .20 * math.sin(i * .21 + .4), ZA - .02 + .11 * math.sin(i * .33); x = i / 5.25; u = pk(x + .12); M = T3(-.42, 0, -.13) @ E(4 * math.sin(i * .21), 0, 0) @ SC_(1.85); bl = 1 if i % 17 in (9, 10) else 0
        q = pigeon(M, neck=(.02 + .25 * u, my * .42 * (.4 + .6 * u), -.01 + (mz - ZA) * .5 * u), look=(-4 + 10 * u, 9 * math.sin(i * .17) * (1 - u), my * 45 * (1 - u * .5)), lid=(60 * bl - 62 * (1 - bl),) * 2, eye=(my * 40, (mz - ZA) * 50), jacket=True, mouth=.25 * (1 - u), big=1.08)
        put("mark", T3(XA, my, mz) @ SC_(1.25 + .22 * max(0, 1 - abs((x + .12) % 1 - .28) * 9))); [bx(f"nd{k}", T3(.89, -.60 + .30 * k, .18) @ E(60 * math.sin(i * .3 + k * 1.4) + 20 * u, 0, 0) @ T3(0, 0, .025), (.004, .007, .035), "red", 0) for k in range(5)]; cu = ss(i, 0, 40); return dict(a=dict(mk=V((XA, my, mz)), c=V((XA, 0, ZA)), e=V((XA, .56, ZA)), head=q["head"]), cam=((4.5 - .30 * cu, .22 * math.sin(i * .1), 1.06), (0, 0, 1.05), 62))
    return loop(n, build, CA, sun=(.80, .85, .75), amb=.20, pow=3.2, a=dict(hz=HZ(((4, 0, 1.2), (0, 0, .9)))))

# b) 구름 위 글라이더, 유리 코에 비둘기 얼굴
CB, CB1 = ((9.5, -4.6, 1.3), (-.2, 0, .55), 58), ((5.4, -1.9, .85), (.45, .0, .30), 62)
def s_b(n=42):
    pigeon_kit(); group("gl", glider); fix()
    def build(p, i):
        r = 9 * math.sin(i * .16); G_ = T3(0, .25 * math.sin(i * .16 - .6), .10 * math.sin(i * .22)) @ E(r, 1.5 * math.sin(i * .2), 0); put("gl", G_); u = pk(i / 5 + .2); bl = i % 15 in (6, 7)
        q = pigeon(G_ @ T3(.66, 0, -.31) @ SC_(.80), neck=(.02 + .14 * u, 0, -.06), look=(6 * u, -r * .8, -18 - 8 * math.sin(i * .2)), lid=(60 if bl else -62,) * 2, eye=(-12, 0), jacket=True, feet=False, big=1.1); cu = ss(i, 3, 38); return dict(a=dict(head=q["head"], tail=G_ @ V((-2.5, 0, .2)), wl=G_ @ V((-.5, 2.5, .3)), wr=G_ @ V((-.5, -2.5, .3))), cam=mixc(CB, CB1, cu))
    return loop(n, build, CB, sun=(.95, .20, .60), amb=.20, pow=3.3, a=dict(hz=HZ(CB)))

# c) 표적을 쪼면 낟알이 또르르. 쪼는 자리에 따라 머리 위 모형이 기운다
CC, CC1 = ((5.9, -.40, 2.60), (0, .05, 1.24), 61), ((5.5, .50, 1.95), (0, .05, 1.38), 61)
def s_c(n=52):
    lab(); pigeon_kit(); mark_kit(); group("gl", glider); bx("tb", T3(.35, 0, .70), (.48, 1.25, .045), "wood", .012); [rod(f"tl{x}{s}", (.35 + x * .4, s * 1.1, 0), (.35 + x * .4, s * 1.1, .66), .045, "wood", None, 8) for x in (-1, 1) for s in (-1, 1)]; TY = .47; bx("tr", T3(.50, TY, .765), (.19, .19, .012), "steel", .01); [bx(f"tr{k}", T3(.50 + dx, TY + dy, .785), (.012 if dx else .20, .012 if dy else .20, .030), "steel", .004) for k, (dx, dy) in enumerate(((.19, 0), (-.19, 0), (0, .19), (0, -.19)))]
    SM = T3(.22, .20, 1.22) @ E(0, 0, -52); scope(SM, .31, "mustard"); rod("sp", (.22, .20, .74), (.22, .20, .90), .05, "steel", None, 10); rod("fu", (.50, TY, 1.52), (.50, TY, 1.74), .05, "copper", .16, 18); rod("fp", (.50, TY, 1.36), (.50, TY, 1.53), .038, "copper", .05, 12); rod("fs", (.32, TY + .18, .74), (.32, TY + .18, 1.62), .020, "steel", None, 8); rod("fs2", (.32, TY + .18, 1.60), (.50, TY, 1.60), .018, "steel", None, 8); bx("cb", T3(-.85, .36, .22), (.36, .42, .22), "wood", .012); sack(-1.1, -1.45, 1.2); sack(-1.35, 1.75, 1.05, "sk2"); bx("cr", T3(.45, -.62, .80), (.20, .24, .06), "khaki", .01); rn = random.Random(5); JIT = [(rn.uniform(-.13, .13), rn.uniform(-.13, .13), rn.uniform(0, 180)) for _ in range(40)]; gobo((.85, -.75, .8), (.1, 0, 1.1), .75); fix()
    def build(p, i):
        T_ = 5.2; x = i / T_; u = pk(x); hit = int(x + .72); my, mz = .13 * math.sin(i * .17 - .4), .07 * math.sin(i * .29)
        M = T3(.50, -.64, .86) @ E(0, 0, 104) @ SC_(.98); q = pigeon(M, neck=(.02 + .27 * u, 0, -.11 * u + mz * u), look=(2 + 8 * u, 0, -42 * (1 - u)), lid=(-62, -62) if i % 19 not in (8, 9) else (60, 60), eye=(0, 0), jacket=True, feet=False, mouth=.3 * (1 - u), big=1.05); put("mark", SM @ T3(.012, my, mz) @ SC_(1.20 + .30 * max(0, 1 - abs(x % 1 - .28) * 8)))
        for k in range(hit):                                                                             # 쫄 때마다 낟알 셋
            t0 = (k + .28) * T_
            for j in range(3): a, b, c = JIT[(k * 3 + j) % 40]; v = (i - t0 - j * .7) / 5; 0 <= v and put("grain", T3(.50 + a * min(1, v), TY + b * min(1, v), 1.34 - (.55 - .004 * k) * min(1, v) ** 2 + .05 * math.sin(math.pi * max(0, min(1, (v - 1) * 1.6))) * (v < 1.63)) @ E(c, 0, c * 2) @ SC_(1.25))
        r = -my * 190; put("gl", T3(-.35, -.58, 1.80 + .02 * math.sin(i * .2)) @ E(r, 0, 18) @ SC_(.27)); rod("wr", (-.35, -.58, 1.85), (-.35, -.58, 4.2), .008, "gun", None, 6)
        s = person("s", pose(head=(6, 0, -22 + 5 * math.sin(i * .2)), chest=(8, 0, 0), hl=(.34, .18, 1.06), hr=(.30, -.16, 1.00), el=(-.2, 1, -.4), er=(-.2, -1, -.4)), LAB, (), T3(-.85, .36, .46)); face(s, nm="f", **{**mixf("smug", "shock", .30), "mouth": "smile"}); glasses(s)
        return dict(a=dict(mk=SM @ V((0, my, mz)), beak=q["beak"], tray=V((.50, TY, .8)), gl=V((-.35, -.58, 1.85)), head=s["head"]), cam=mixc(CC, CC1, ss(i, 20, 46)))
    return loop(n, build, CC, sun=(.85, -.75, .8), amb=.27, pow=3.2)

# d) 세 마리: 가운데가 나비에 한눈팔아도 둘이 쪼면 간다
CD, CD1 = ((5.5, .60, 2.05), (0, .10, 1.28), 60), ((6.1, -.25, 1.42), (0, .10, 1.31), 62); YD = (-.58, 0, .58); ZD = 1.12
def s_d(n=52):
    lab(((0, .80),), shelf=False); pigeon_kit(); mark_kit(); bx("tb", T3(.1, 0, .62), (.62, 1.25, .05), "wood", .012); bx("tc", T3(.72, 0, .42), (.03, 1.25, .18), "khaki", .01)
    for k, y in enumerate(YD): ring(f"s{k}", (.60, y, ZD), .225, .042, "mustard", .07, 40); rod(f"sp{k}", (.60, y, .66), (.60, y, .86), .040, "steel", None, 10); bx(f"sd{k}", T3(.02, y + .29, .84), (.34, .018, .18), "steel", .006) if k < 2 else None; rod(f"lp{k}", (.60, y, ZD + .255), (.60, y, ZD + .30), .060, "gun", .050, 16)
    def wingb():                                                                                       # 나비 날개: 큰 윗날개 + 작은 아랫날개 + 무늬
        mesh("bf", [(0, 0, 0), (.035, .035, 0), (.085, .075, 0), (.085, .115, 0), (.045, .125, 0), (.005, .085, 0), (-.010, .012, 0)], [tuple(range(7))], "mustard"); mesh("bf3", [(-.004, .010, 0), (-.005, .070, 0), (-.040, .090, 0), (-.075, .065, 0), (-.060, .025, 0)], [tuple(range(5))], "copper")
        mesh("bf2", [(.050, .070, .004), (.072, .085, .004), (.066, .106, .004), (.044, .096, .004)], [(0, 1, 2, 3)], "red"); mesh("bf4", [(.050, .070, -.004), (.072, .085, -.004), (.066, .106, -.004), (.044, .096, -.004)], [(3, 2, 1, 0)], "red")
    group("bw", wingb); gobo((.80, -.70, .85), (.1, 0, 1.1), .85); fix()
    def build(p, i):
        out = {}; B_ = V((.72 + .05 * math.sin(i * .5), .06 + .24 * math.sin(i * .23), 1.62 + .07 * math.sin(i * .7))) if i < 36 else V((.72 + .05 * (i - 36), .27 + .11 * (i - 36), 1.65 + .06 * (i - 36))); f = 18 + 38 * math.sin(i * 2.1)
        for s in (-1, 1): put("bw", Matrix.Translation(B_) @ E(0, -58, 18) @ E(s * f, 0, 0) @ Matrix.Diagonal((1.35, s * 1.35, 1.35, 1)))
        BQ = Matrix.Translation(B_) @ E(0, -58, 18); rod("bb", BQ @ V((.055, 0, 0)), BQ @ V((-.065, 0, 0)), .013, "gun", None, 6); wake = i >= 38
        for k, y in enumerate(YD):
            x = i / 5 + .37 * k; u = pk(x) if k != 1 or i >= 41 else 0; my, mz = .06 * math.sin(i * .2), .04 * math.sin(i * .31); M = T3(-.02, y, .69) @ SC_(.86)
            if k == 1 and not wake: d = B_ - V((.1, y, 1.28)); yw, pt = math.degrees(math.atan2(d.y, max(.3, d.x))), math.degrees(math.atan2(d.z, .62)); q = pigeon(M, neck=(.07, .02, -.10), look=(-pt * .32, 8 * math.sin(i * .3), yw * .7), lid=(-70, -70), eye=(yw * .5, pt * .5), jacket=True, mouth=.55, feet=False, big=1.18, nm=str(k))
            elif k == 1 and i < 41: q = pigeon(M, neck=(.05, 0, -.05), look=(-4, 0, 0), lid=(-80, -80), jacket=True, mouth=1, feet=False, big=1.25, dot=True, nm=str(k))
            else: q = pigeon(M, neck=(.02 + .30 * u, my * .5 * u, -.10 * u), look=(8 * u, 0, 0), lid=(-50, -50) if (i + k * 5) % 16 not in (3, 4) else (60, 60), brow=.35, jacket=True, feet=False, big=1.06, nm=str(k))
            put("mark", T3(.60, y + my, ZD - .03 + mz) @ SC_(.72)); on = k != 1 or i >= 43; nets(f"ln{k}", lambda p, y=y: ell(p, T3(.60, y, ZD + .345), (.058, .058, .068)), (.5, y - .1, ZD + .25), (.7, y + .1, ZD + .45), "winb" if on else "asph", .009); out[f"l{k}"] = V((.6, y, ZD + .35)); out[f"h{k}"] = q["head"]
        out["bf"] = B_; return dict(a=out, cam=mixc(CD, CD1, ss(i, 14, 40)))
    return loop(n, build, CD, sun=(.80, -.70, .85), amb=.27, pow=3.2)

# e) 북 치고 나팔 불고 흔들어도 콕콕
CE, CE1 = ((5.9, .75, .80), (-.1, .0, 1.28), 62), ((5.4, -.55, .95), (-.1, 0, 1.26), 62)
def s_e(n=42):
    lab(((1.45, .45),), shelf=False); pigeon_kit(); mark_kit(); sack(-1.5, -1.6, 1.3)
    def horn(): rod("h0", (0, 0, 0), (.42, 0, .0), .035, "mustard", .075, 16); rod("h1", (.42, 0, 0), (.64, 0, 0), .075, "mustard", .25, 24); ring("h2", (.64, 0, 0), .225, .035, "copper", .03, 28); nets("h3", lambda p: ell(p, T3(-.08, 0, 0), (.11, .085, .085)), (-.22, -.1, -.1), (.05, .1, .1), "red", .012)
    group("horn", horn)
    def drum(): rod("d0", (0, 0, 0), (0, 0, .34), .30, "red", None, 28); rod("d1", (0, 0, .33), (0, 0, .36), .32, "mustard", None, 28); rod("d2", (0, 0, -.02), (0, 0, .02), .32, "mustard", None, 28); rod("d3", (0, 0, .355), (0, 0, .372), .285, "cream", None, 28); [rod(f"d4{k}", (.305 * math.cos(a), .305 * math.sin(a), .03), (.305 * math.cos(a + .26), .305 * math.sin(a + .26), .33), .010, "cream", None, 5) for k, a in enumerate(x * TAU / 12 for x in range(12))]
    group("drum", drum); group("tab", lambda: (bx("t", T3(0, 0, 0), (.36, .50, .035), "wood", .01), [rod(f"c{x}{s}", (x * .26, s * .36, -.30), (x * .26, s * .36, -.03), .034, "steel", None, 10) for x in (-1, 1) for s in (-1, 1)], [rod(f"k{x}{s}{j}", (x * .26, s * .36, -.27 + .05 * j), (x * .26, s * .36, -.25 + .05 * j), .060, "gun", None, 12) for x in (-1, 1) for s in (-1, 1) for j in range(5)])); bx("bs", T3(.35, 0, .11), (.42, .56, .11), "khaki", .02); gobo((.80, .75, .75), (.1, 0, 1.1), .85); fix()
    def build(p, i):
        sh = lambda a: .016 * math.sin(i * 2.9 + a); T_ = T3(.35 + sh(1), sh(0), .56 + .012 * math.sin(i * 3.7)) @ E(2.2 * math.sin(i * 2.6), 0, 0); put("tab", T_); u = pk(i / 4.6); hk = max(0, math.sin(i * 1.35))
        q = pigeon(T_ @ T3(.05, -.20, .03) @ E(0, 0, 48) @ SC_(1.0), neck=(.03 + .20 * u, 0, -.10 * u), look=(8 * u, 0, -14 * (1 - u)), lid=(-12, -12), eye=(0, 2), jacket=True, brow=.25, big=1.05); W_ = T_ @ T3(.40, .33, .55) @ E(0, 0, -38); rod("rs", T_ @ V((.36, .34, .0)), W_ @ V((-.0, 0, -.22)), .025, "steel", None, 8); ring_ = ring("rw", (0, 0, 0), .20, .035, "mustard", .05, 36); ring_.matrix_world = W_; rod("rp", W_ @ V((-.02, 0, 0)), W_ @ V((-.01, 0, 0)), .205, "ice", None, 30); put("mark", W_ @ SC_(.80))
        HN = T3(-.45, -.98, 1.50) @ E(0, 8, 42 + 4 * hk) @ SC_(1 + .10 * hk); put("horn", HN); put("drum", T3(.05, .80, .60 + .01 * hk) @ E(8, 0, 0)); rod("ds", (.05, .80, .2), (.05, .80, .60), .05, "steel", None, 10); rod("df", (-.15, .80, .0), (.25, .80, .22), .03, "steel", None, 8)
        for s in (-1, 1): h = abs(math.sin(i * 1.5 + (s > 0) * 1.57)); a = V((.05 + .05 * s, .80 + .10 * s, 1.00 + .28 * h)); rod(f"st{s}", a, a + V((-.25, .18 * s, .30)), .016, "khaki", None, 8); nets(f"sb{s}", lambda p, a=a: np.linalg.norm(p - A_(*a), axis=-1) - .050, a - V((.06,) * 3), a + V((.06,) * 3), "cream", .012)
        J = T3(-.95, .0, .06 + .02 * math.sin(i * 1.9)); k = pose(head=(4, 9 * math.sin(i * .9), 4 * math.sin(i * .6)), chest=(6, 0, 0), hl=(.10, .44, 1.62), hr=(.10, -.44, 1.62), el=(.1, 1, .1), er=(.1, -1, .1), gl=(0, -.8, .5), gr=(0, .8, .5)); s = person("s", k, LAB, (), J); face(s, nm="f", **(FACES["shock"] if i % 22 < 13 else {**FACES["glare"], "eL": None, "eR": None})); return dict(a=dict(head=s["head"], pg=q["head"], horn=HN @ V((.66, 0, 0)), drum=V((.05, .80, 1.0)), mk=W_.translation), cam=mixc(CE, CE1, ss(i, 4, 38)))
    return loop(n, build, CE, sun=(.80, .75, .75), amb=.24, pow=3.3)

# f) 심사하는 날: 비둘기 어깨너머로 심사위원 셋. 잘했는데 웃음이 샌다
CF, CF1 = ((5.9, .70, 2.05), (-.30, .02, 1.20), 60), ((5.3, .10, 1.80), (-.3, .02, 1.22), 59)
def s_f(n=52):
    room(((-1.35, .50), (1.35, .50)), sun=True); pigeon_kit(); mark_kit(); bx("fl0", T3(WX + .12, 0, 2.05), (.02, .62, .42), "teal", .01); bx("fl1", T3(WX + .10, 0, 2.05), (.02, .68, .48), "wood", .01); [bx(f"cx{k}", T3(WX + .145, -.34 + .17 * k, 1.90 + .045 * k + .05 * (k % 2)), (.004, .045, .012), "cream", 0) for k in range(5)]
    bx("ct", T3(-.55, 0, .78), (.34, 1.62, .045), "wood", .012); bx("cf", T3(-.24, 0, .42), (.03, 1.58, .33), "khaki", .01); [bx(f"cg{k}", T3(-.20, -1.28 + .64 * k, .42), (.012, .27, .25), "wood", .01) for k in range(5)]; [bx(f"pp{k}", T3(-.40, y, .83) @ E(0, 0, r), (.11, .15, .006), "paper", 0) for k, (y, r) in enumerate(((-.95, 8), (.05, -6), (1.02, 10)))]; [rod(f"cu{k}", (-.34, y, .82), (-.34, y, .92), .045, "teal", .055, 14) for k, y in enumerate((-.60, .42))]
    bx("st", T3(1.75, .0, .46), (.34, .56, .05), "wood", .015); rod("sl", (1.75, 0, 0), (1.75, 0, .44), .09, "steel", None, 12); gobo((.85, -.75, .8), (-.3, 0, 1.2), .95); fix(); OUT = 30
    def build(p, i):
        out = {}; la = ss(i, 20, 27); u = pk(i / 5) if i < OUT - 1 else 0; tn = ss(i, OUT, OUT + 5); K_ = T3(1.78, -.16, .51) @ E(0, 0, 180 - 18) @ SC_(.98); W_ = T3(1.38, .12, .94) @ E(0, 0, 0)
        r = ring("rw", (0, 0, 0), .20, .035, "mustard", .05, 36); r.matrix_world = W_; rod("rs", (1.38, .12, .5), (1.38, .12, .71), .025, "steel", None, 8); rod("rp", W_ @ V((-.02, 0, 0)), W_ @ V((-.01, 0, 0)), .205, "ice", None, 30); put("mark", W_ @ T3(.01, .05 * math.sin(i * .3) * (1 - tn), 0) @ SC_(.85))
        q = pigeon(K_, neck=(.02 + .18 * u, 0, -.08 * u + .04 * tn), look=(8 * u - 6 * tn, 12 * tn, -148 * tn), lid=(-62 + 50 * (tn > .9) * 1, -62 + 50 * (tn > .9)), eye=(0, 4 * tn), jacket=True, big=1.12); out["pg"] = q["head"]
        for k, (y, c, h) in enumerate(((-.80, "denim", "hair"), (.03, "khaki", "hair"), (.86, "uni2", "hair"))):
            sk = math.sin(i * 2.3 + k * 2) * la; ps = (k == 1); hm = .0 if ps else la; M = T3(-1.05, y, .02 + .014 * sk); P = pose(head=(4 - 10 * la * ps + 8 * la * (not ps), 5 * sk, (10, 0, -10)[k]), chest=(6 + 4 * sk, 0, 0), hl=(.36, .20, .90), hr=(.36, -.20, .90), el=(-.1, 1, -.4), er=(-.1, -1, -.4)); s = person(f"c{k}", P, SUIT(c, h), (), M)
            f = {**mixf("glare" if k == 1 else "sleepy", "smug", la)}; f["mouth"] = ("frown", "wob", "o")[k] if la < .3 else ("smile", "O", "wob")[k];
            if la > .6 and k != 1: f["eL"] = f["eR"] = None
            face(s, nm=f"f{k}", **f); k == 2 and glasses(s); out[f"h{k}"] = s["head"]
            if hm > .2 and k != 1: nets(f"hd{k}", lambda p, m=s["Mh"] @ V((.34, 0, -.22)): smin(ell(p, Matrix.Translation(m), (.07, .12, .085)), ell(p, Matrix.Translation(m + V((-.01, -.02, .07))), (.05, .09, .05)), .04), s["Mh"] @ V((.34, 0, -.22)) - V((.15, .2, .2)), s["Mh"] @ V((.34, 0, -.22)) + V((.15, .2, .2)), "skind", .014); rod(f"ar{k}", s["Mh"] @ V((.33, 0, -.26)), s["chest"] + V((.16, .22, -.16)), .075, c, .095, 12)
        return dict(a=out, cam=mixc(CF, CF1, ss(i, 8, 44)))
    return loop(n, build, CF, sun=(.85, -.75, .8), amb=.27, pow=3.2)

# g) 천을 덮은 글라이더, 보따리를 메고 노을로 걸어 나가는 비둘기
CG, CG1 = ((7.0, -.75, .85), (0, .12, 1.18), 62), ((5.6, -.35, .80), (0, .10, 1.10), 62)
def s_g(n=42):
    pigeon_kit(); rn = random.Random(4); [bx(f"fl{i}", T3(-3.2 + i * .42, 0, -.03 + rn.uniform(-.004, .004)), (.205, 4.5, .03), ("wood", "khaki")[i % 5 == 2], .008) for i in range(22)]
    for s in (-1, 1): bx(f"dw{s}", T3(-3.0, s * 3.05, 2.2), (.10, 1.75, 2.2), "rust", .01); [bx(f"dv{s}{k}", T3(-2.88, s * (1.45 + .42 * k), 2.2), (.03, .03, 2.2), "wood", .006) for k in range(7)]; bx(f"dp{s}", T3(-2.85, s * 1.30, 2.0), (.12, .11, 2.0), "wood", .02)
    bx("dt", T3(-2.85, 0, 4.0), (.14, 1.5, .14), "wood", .02); bx("du", T3(-3.0, 0, 4.9), (.10, 4, .9), "rust", .01)
    group("gl", glider); GM = T3(-1.75, 1.22, .92) @ E(0, 0, -24) @ SC_(.90); put("gl", GM); [o.__setitem__("keep_", 1) for o in bpy.data.objects if o.name.startswith("gl")]
    [rod(f"gs{k}", GM @ V((x, y, -.40)), (GM @ V((x, y * 2.2, 0))) * 1 - V((0, 0, .90)), .035, "wood", None, 8) for k, (x, y) in enumerate(((.3, .2), (.3, -.2), (-1.4, .15), (-1.4, -.15)))]
    [bx(f"bxs{k}", T3(x, y, z) @ E(0, 0, r), (.30, .34, .26), c, .012) for k, (x, y, z, r, c) in enumerate(((-1.5, -1.05, .26, 12, "khaki"), (-1.55, -1.10, .78, -8, "wood"), (-.9, -1.55, .26, -20, "wood")))]; sack(-.5, -1.02, .8)
    def bag(): nets("b", lambda p: np.linalg.norm(p / A_(1, 1, .92), axis=-1) - .125 - .010 * vn(p / .03), (-.16,) * 3, (.16,) * 3, "red", .012); [nets(f"bt{k}", lambda p, k=k: ell(p, T3(.0, .035 * (k * 2 - 1), .135) @ E(30 * (1 - 2 * k), 0, 0), (.035, .022, .055)), (-.1, -.1, .06), (.1, .1, .22), "red", .010) for k in (0, 1)]; [nets(f"bd{k}", lambda p, a=a, z=z: ell(p, T3(.118 * math.cos(a), .118 * math.sin(a), z), (.020, .020, .020)), (-.16,) * 3, (.16,) * 3, "cream", .007) for k, (a, z) in enumerate(((.3, .02), (1.5, -.04), (2.8, .03), (4.0, -.02), (5.2, .04)))]
    group("bag", bag); fix()
    def build(p, i):
        st = ss(i, 24, 28); x = .95 - 1.15 * min(1, i / 26); tn = ss(i, 27, 32); M = T3(x, .0, 0) @ E(0, 0, 180 + 6 * math.sin(i * .5) * (1 - st)) @ SC_(1.55); w = None if i >= 27 else i / 8
        q = pigeon(M, neck=(.03 * math.sin(i * 1.57) * (1 - st), 0, -.03 + .03 * tn), look=(8 - 6 * tn, 6 * tn, 152 * tn), lid=(-20, -20), eye=(0, -6), brow=-.9, walk=w); a, b = q["B"] @ V((.10, .16, .36)), q["B"] @ V((-.26, .36, .56)); rod("sk", a + (a - b) * .25, b, .016, "wood", None, 8); put("bag", Matrix.Translation(b + V((0, 0, -.10))) @ E(8 * math.sin(i * .8), 0, 0)); return dict(a=dict(head=q["head"], cv=GM @ V((1.18, 0, 0)), sun=V((-60, -3.2, 9))), cam=mixc(CG, CG1, ss(i, 2, 36)))
    return loop(n, build, CG, sun=(.45, .85, .42), amb=.28, pow=3.8, a=dict(hz=HZ(CG1)))

# h) 6년 뒤: 벽에 금이 여섯. 졸던 비둘기가 표적을 보자마자 콕
CH, CH1 = ((3.9, -1.15, 1.75), (-.25, .10, 1.24), 62), ((3.5, .65, 1.35), (-.15, .16, 1.18), 62)
def s_h(n=46):
    rn = random.Random(4); [bx(f"wl{k}", T3(-1.25, -2.4 + .30 * k, 1.9), (.03, .145, 1.9), ("wood", "khaki")[k % 4 == 1], .006) for k in range(17)]; bx("sh", T3(-.45, 0, .66), (.75, 2.2, .04), "wood", .012); [bx(f"sf{k}", T3(.24, -2.2 + .40 * k, .10), (.03, .195, .52), ("khaki", "wood")[k % 2], .008) for k in range(12)]; pigeon_kit(); mark_kit()
    for k, y in enumerate((-1.15, 1.25)): bx(f"nb{k}", T3(-.80, y, 1.05), (.40, .02, .36), "wood", .008); bx(f"nc{k}", T3(-.80, y + (.62 if y > 0 else -.62), 1.05), (.40, .02, .36), "wood", .008); bx(f"nt{k}", T3(-.80, y + (.31 if y > 0 else -.31), 1.42), (.44, .36, .025), "khaki", .008)
    vs, fs = [], []
    for k in range(260): a = rn.uniform(0, TAU); r = rn.uniform(.16, .40); x, y, z = -.20 + r * .9 * math.cos(a), r * 1.15 * math.sin(a), .71 + rn.uniform(0, .10) * (r > .25); b = a + rn.uniform(.9, 2.0); l = rn.uniform(.08, .2); i = len(vs); d = V((math.cos(b), math.sin(b), rn.uniform(-.2, .25))) * l; s_ = V((-math.sin(b), math.cos(b), 0)) * .008; c = V((x, y, z)); vs += [c - s_, c + s_, c + d]; fs.append((i, i + 1, i + 2))
    mesh("ns", vs, fs, "mustard"); nets("ns2", lambda p: np.maximum(ell(p, T3(-.20, 0, .72), (.38, .46, .09)) - .02 * vn(p / .03), -ell(p, T3(-.2, 0, .80), (.27, .33, .09))), (-.65, -.55, .66), (.25, .55, .86), "khaki", .016)
    gobo((.85, -.80, .70), (-.2, .1, 1.1), .70); fix()
    def build(p, i):
        out = {}; u0 = ss(i, 20, 24); sl = 1 - ss(i, 15, 18); n_ = min(6, 1 + int(i / 2.4)); hit = i >= 24; u = pk((i - 24) / 5.2) if hit else 0
        for k in range(n_): y = -.62 + .125 * k if k < 4 else 0; (bx(f"ty{k}", T3(-1.21, y, 1.60), (.008, .016, .13), "cream", 0) if k < 4 else bx("ty4", T3(-1.205, -.43, 1.60) @ E(62, 0, 0), (.008, .016, .25), "cream", 0) if k == 4 else bx("ty5", T3(-1.21, -.06, 1.60), (.008, .016, .13), "red", 0))
        out["ty"] = V((-1.2, -.35, 1.60)); M = T3(-.22, -.02, .70 - .05) @ SC_(1.05); by = .62 - .0 * u0; W_ = T3(.12, .56 + 1.0 * (1 - ss(i, 11, 17)), 1.22) @ E(0, 0, -52)
        bx("bd", W_ @ T3(-.012, 0, 0), (.010, .25, .25), "teal", .01); bx("bd2", W_ @ T3(-.020, 0, 0), (.010, .28, .28), "wood", .01); put("mark", W_ @ T3(.008, 0, 0) @ SC_(1.7)); hb = W_ @ V((.02, .26, -.24)); nets("hn", lambda p: smin(ell(p, Matrix.Translation(hb), (.085, .10, .10)), ell(p, Matrix.Translation(hb + V((0, -.03, .09))), (.045, .05, .06)), .04), hb - V((.2,) * 3), hb + V((.2,) * 3), "skind", .013); rod("am", hb + V((.02, .04, -.05)), hb + V((.25, .75, -.55)), .10, "cream", .13, 14)
        nod = 10 * max(0, math.sin(i * .55)) * sl; yw = 52 * ss(i, 15, 19); q = pigeon(M, neck=(.0 + .20 * u - .02 * sl, .38 * u + .0, -.07 * sl - .05 * u + .05 * (1 - sl) * (1 - u)), look=(14 * sl + nod + 4 * u, 0, yw), lid=(66, 66) if sl > .5 else (-75, -75), eye=(4, 0), dot=17 <= i < 23, mouth=.8 * (17 <= i < 22), big=1.0 + .18 * (17 <= i < 23), walk=None, feet=False, flap=(22 * max(0, 1 - abs(i - 18) / 3),) * 2); out["head"] = q["head"]; out["mk"] = W_ @ V((0, 0, 0)); sl > .5 and zzz("z", q["head"] + V((.05, .12, .12)), i / 14, .8); return dict(a=out, cam=mixc(CH, CH1, ss(i, 12, 26)))
    return loop(n, build, CH, sun=(.85, -.80, .70), amb=.17, pow=3.3)

# i) 가운데 비둘기, 왼쪽은 맡긴다, 오른쪽은 못 맡긴다. 끝에는 화면으로 콕
CI, CI1 = ((7.0, .25, 1.55), (-.1, 0, 1.24), 64), ((6.4, -.15, 1.45), (-.1, 0, 1.24), 64)
def s_i(n=62):
    lab(((-1.55, .45), (1.55, .45))); pigeon_kit(); bx("c0", T3(.55, 0, .30), (.34, .36, .30), "wood", .012); [bx(f"c1{z}", T3(.895, 0, z), (.010, .36, .05), "khaki", .005) for z in (.07, .22, .37, .52)]; sack(-1.3, -1.9, 1.1); gobo((.85, -.75, .8), (.0, 0, 1.2), 1.0); fix()
    def capk(): nets("cp", lambda p: np.maximum(ell(p, T3(-.01, 0, .01), (.150, .142, .140)), np.maximum(-ell(p, T3(-.01, 0, .0), (.128, .124, .120)), .015 + .25 * p[..., 0] - p[..., 2])), (-.2, -.2, -.1), (.2, .2, .2), "rust", .010); ring("cg", (.135, .050, .090), .032, .016, "steel", .03, 18); ring("ch", (.135, -.050, .090), .032, .016, "steel", .03, 18)
    group("cap", capk)
    def build(p, i):
        out = {}; f = math.sin(TAU * i / 26); tp = ss(i, n - 11, n - 4); a1, a2 = max(0, -f) * (1 - tp), max(0, f) * (1 - tp); w = math.sin(i * .6)
        q = pigeon(T3(.55, 0, .60) @ SC_(1.15), neck=(.02 + .50 * tp, 0, .02 - .02 * tp), look=(4 * tp, 10 * f * (1 - tp), 46 * f * (1 - tp)), lid=(60, 60) if i % 21 in (10, 11) else (-62, -62), eye=(14 * f * (1 - tp), 0), big=1.1, flap=(6, 6), mouth=.6 * max(0, math.sin(i * .9)) * (1 - tp)); out["head"] = q["head"]; put("cap", q["H"] @ SC_(1.0) @ T3(-.012, 0, .035) @ E(0, -10, 0))
        L_ = T3(-.25, -.70, .02 * a1 * abs(w)) @ E(0, 0, 22); s = person("l", pose(head=(-4 * a1, 5 * w * a1, 10), hl=(.44, -.05, 1.00 + .06 * a1 * w), el=(.1, 1, -.3), gl=(1, 0, .4), hr=(.12, -.34, 1.02 + .55 * a1), er=(0, -1, .0), gr=(0, 0, 1)), LAB, (), L_); face(s, nm="fl", **{**mixf("smug", "smug", 0), "eL": (1.12, .18, .05, .02, 0, .025), "eR": (1.12, .18, .05, .02, 0, .025)}); glasses(s); out["l"] = s["head"]
        R_2 = T3(-.25, .70, 0) @ E(0, 0, -22); x = .5 + .5 * a2; s = person("r", pose(head=(2, 0, -8 + 20 * math.sin(i * 1.1) * a2), hl=(.34, .06 - .30 * x, 1.10 + .36 * x), hr=(.38, -.06 + .30 * x, 1.10 + .36 * x), el=(.1, 1, -.5), er=(.1, -1, -.5), gl=(0, -.7, .7), gr=(0, .7, .7), chest=(-4 * a2, 0, 0)), SUIT("uni2"), (), R_2); face(s, nm="fr", **mixf("sad", "glare", a2)); out["r"] = s["head"]; return dict(a=out, cam=mixc(CI, CI1, i / n))
    return loop(n, build, CI, sun=(.85, -.75, .8), amb=.28, pow=3.1)
def s_t():
    """부품 시험: 앞·옆·조끼"""
    S.terrain(); pigeon_kit(); mark_kit(); KW = dict(a=dict(hz=HZ(((4, 0, 1), (0, 0, .6))))); pigeon(T3(0, -.62, 0), nm="1"); pigeon(T3(0, .15, 0) @ E(0, 0, 75), jacket=True, nm="2"); pigeon(T3(.2, .62, 0) @ E(0, 0, -15), jacket=True, lid=(0, 0), brow=-.8, nm="3", neck=(0, 0, 0)); pigeon(T3(0, -.25, .75), lid=(-80, -80), dot=True, mouth=1, big=1.2, nm="4"); pigeon(T3(0, .45, .75) @ E(0, 0, 180), nm="5"); return dict(cam=((4.6, 0, 1.2), (0, 0, .75), 62), **KW)
SHOTS = {k: (lambda f=f: shot(f)) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i).items()}; SHOTS["t"] = s_t
if __name__ == "__main__": main(SHOTS)
