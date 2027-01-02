"""MD164 여름 군번 vs 겨울 군번 3D(특정 부대가 아닌 개략): 반은 한여름·반은 한겨울인 연병장, 줄다리기, 온도계, 18칸 달력 길, 정문.
앞=+X(카메라 쪽), 화면 왼쪽(-Y)=여름, 오른쪽(+Y)=겨울.
샷: a 줄다리기 / b 여름 차렷 / c 겨울 단추 / d 모기 / e 눈 쓸기 / f 온도계 / g 18칸 달력 / h 정문을 나서는 둘 / i 줄이 끊어짐
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_enlist.py <샷,…> px3/MD164 [장 번호,…]"""
from assets_px_birds import *
import assets_px_land as LD, assets_px_salute as SA
from assets_px_doll import reach
HZ = lambda cam: (lambda a, b: V((a.x + (b.x - a.x) * 9000, a.y + (b.y - a.y) * 9000, a.z)))(V(cam[0]), V(cam[1]))
ss = lambda x, a, b: ease((x - a) / (b - a)); TAU = 2 * math.pi
SU = dict(top="khaki", bot="uni2", boot="boot", hat="cap", hatc="uni2", nape=-.17)                       # 여름: 얇은 윗옷
WI = dict(top="uni", bot="uni2", boot="boot", hat="beanie", hatc="teal", hand="glove", nape=-.17, scarf="cream")
def fix():
    for o in list(bpy.data.objects): o["keep_"] = 1
def man(nm, k, M, winter=False, **w):
    return person(nm, k, {**(WI if winter else SU), **w}, ("belt", "scarf") if winter else ("belt",), M, puff=.20 if winter else 0)
def half(s, x0=-15, x1=8, w=12, seed=3, path=None):
    """연병장 반쪽. s=-1 여름(흙·풀), 1 겨울(눈)"""
    def h(X, Y): return (LD.fb(X * .5, Y * .5, seed) - .5) * .12 + (LD.fb(X * 3, Y * 3, seed + 3, 2) - .5) * .04 + (.07 if s > 0 else 0) * np.clip(np.abs(Y) / .25, 0, 1)
    LD.ground(h, (x0, x1), (0, w) if s > 0 else (-w, 0), "snow" if s > 0 else "soil", 240, 170, f"gd{s}")
    rn = random.Random(seed)
    if s < 0:
        LD.tufts("tfa", [(rn.uniform(-9, 3.2), -abs(rn.uniform(.1, 7)), 0) for _ in range(190)], .15, "uni", 8, seed); LD.tufts("tfb", [(rn.uniform(-9, 3.0), -abs(rn.uniform(.2, 7)), 0) for _ in range(90)], .20, "canopy2", 7, seed + 1)
        for i, (x, y, q) in enumerate(((-9.5, -1.5, 4.0), (-10.5, -3.9, 5.0), (-9.0, -6.4, 4.4))): SA.tree(x, y, q, 30 + i)
    else:
        for i, (x, y, q) in enumerate(((-9.2, 1.5, 4.3), (-10.4, 3.6, 5.2), (-9.0, 6.2, 4.4), (-11.5, 5.4, 5.6))): LD.pine(x, y, .0, q, 50 + i, "grass", True)
        for i in range(12): LD.stone(rn.uniform(-6, 2.6), rn.uniform(.5, 5), .05, rn.uniform(.05, .13), 300 + i, "snow")
def fence(y0, y1, x=-6.5, c="wood", snow=False):
    n = int(abs(y1 - y0) / .9)
    for i in range(n + 1):
        y = y0 + (y1 - y0) * i / n; rod(f"fp{y:.2f}", (x, y, 0), (x, y, 1.05), .055, c, None, 7); snow and nets(f"fc{y:.2f}", lambda p, y=y: ell(p, T3(x, y, 1.06), (.09, .09, .06)), (x - .1, y - .1, .98), (x + .1, y + .1, 1.14), "snow", .025)
    for q in (.42, .82): rod(f"fr{y0}{q}", (x + .05, y0, q), (x + .05, y1, q), .035, c, None, 6)
def snowman(x, y, s=1.0, nm="sm"):
    for k, (q, r) in enumerate(((.20, .25), (.55, .18))): nets(f"{nm}{k}", lambda p, q=q, r=r: np.linalg.norm(p - np.array((x, y, q * s)), axis=-1) - r * s - .012 * vn(p / .05), (x - .3 * s, y - .3 * s, (q - r - .04) * s), (x + .3 * s, y + .3 * s, (q + r + .04) * s), "snow", .022)
    rod(nm + "n", (x + .15 * s, y, .56 * s), (x + .32 * s, y, .55 * s), .028 * s, "mustard", .004)
    for a in (1, -1): rod(f"{nm}e{a}", (x + .155 * s, y + a * .06 * s, .61 * s), (x + .18 * s, y + a * .06 * s, .61 * s), .018 * s, "gun"); rod(f"{nm}a{a}", (x, y + a * .2 * s, .36 * s), (x + .05, y + a * .48 * s, .52 * s), .013, "wood", .006, 5)
def puff(nm, c, r, i):
    """입김 한 덩이"""
    r > .012 and nets(nm, lambda p: np.linalg.norm(p - np.array(tuple(c)), axis=-1) - r * (.72 + .6 * vn(p / (r * .8) + i * .7)), [v - r * 1.4 for v in c], [v + r * 1.4 for v in c], "snow", max(.010, r / 6))
def breath(nm, q, i, d=(1, 0, -.15), per=14, off=0):
    """입에서 나와 커지며 흩어지는 입김"""
    u = ((i + off) % per) / per; D_ = (q["Mh"].to_3x3() @ V(d)).normalized(); a = q["Mh"] @ V((.27, 0, -.13)); u < .8 and puff(nm, a + D_ * (.05 + .30 * u) + V((0, 0, .10 * u)), .035 + .075 * math.sin(math.pi * min(1, u / .8)), i)

# a·i) 줄다리기 ---------------------------------------------------------------------------
CA = ((10.2, 0, 1.45), (0, 0, 1.02), 62); RZ = .70
PL = [(-1, .66), (-1, 1.42), (1, .66), (1, 1.42)]
def rope(nm, P, c="paper", r=.030):
    for k, (a, b) in enumerate(zip(P, P[1:])): rod(f"{nm}{k}", a, b, r, c if k % 2 else "khaki", None, 8)
def puller(j, s, d, sh, lean, i, sit=0.0, fist=0.0, hold=True):
    """줄 잡은 사람. s=-1 왼쪽, d=가운데에서 거리, sh=줄이 밀린 거리, sit=0~1 엉덩방아"""
    w = math.sin(i * .9 + j * 1.3); y = s * (d + .10 * sit) + sh * .8; M = T3((j % 2) * -.10, y, .02 + .02 * sit) @ E(0, 0, -s * 66)
    if sit < .5: k = pose(pel=(-.10 * lean, 0, .93 - .22 * sit), hip=(-17 * lean - 10 * sit, 0, 0), chest=(-5 * lean + 2 * w, 0, 0), head=(12 * lean + 2 * w, 3 * w, 0), fl=(.30, .13, .09), fr=(.02 + .05 * w, -.14, .09), tl=(-8, 14), tr=(0, 16), gl=(1, 0, 0), gr=(1, 0, 0), el=(-.3, .9, -.6), er=(-.3, -.9, -.6))
    else: k = pose(pel=(0, 0, .30), hip=(-10 - 14 * (1 - sit), 0, 0), chest=(4, 0, 0), head=(-4 + 4 * w, 9 * w, 0), fl=(.62, .20, .17), fr=(.60, -.20, .17), tl=(-30, 20), tr=(-30, 20), hl=(-.18, .40, .34), hr=(-.16 + .2 * fist, -.40, .34 + .5 * fist), gl=(0, 0, -1), gr=(0, 0, -1))
    if hold: a = V((.10, s * (d - .33) + sh, RZ + .02 * w)); b = V((.10, s * (d - .13) + sh, RZ - .01)); k = reach(k, M, hl=a if s < 0 else b, hr=b if s < 0 else a)
    return man(f"p{j}", k, M, s > 0)
def field_():
    half(-1); half(1); fence(-7, -.3); fence(.3, 7, c="wood", snow=True); snowman(-3.0, 2.15, 1.25)
    bx("ln", T3(.1, 0, .06), (1.5, .035, .02), "red", .01)                                              # 가운데 선
def ribbon(y, z, i): bx("rb", T3(.13, y, z - .13) @ E(6 * math.sin(i * .8), 0, 0), (.012, .055, .13), "red", .004); nets("rk", lambda p: ell(p, T3(.12, y, z), (.055, .06, .055)), (.05, y - .08, z - .08), (.2, y + .08, z + .08), "red", .014)
def s_a(n=36):
    field_(); fix()
    def build(p, i):
        sh = .20 * math.sin(TAU * p) + .05 * math.sin(TAU * p * 3); out = {}
        for j, (s, d) in enumerate(PL): q = puller(j, s, d, sh, 1 + .25 * s * math.sin(TAU * p), i); out[f"h{j}"] = q["head"]; s > 0 and breath(f"br{j}", q, i, off=j * 5)
        rope("rp", [V((.10, -2.6 + sh, .12)), V((.10, -1.85 + sh, RZ - .05))] + [V((.10, y + sh, RZ + .012 * math.sin(y * 9 + i))) for y in np.linspace(-1.6, 1.6, 15)] + [V((.10, 1.85 + sh, RZ - .05)), V((.10, 2.6 + sh, .16))]); ribbon(sh, RZ, i); return dict(a={**out, "mid": V((.1, sh, RZ))})
    return loop(n, build, CA, a=dict(hz=HZ(CA)))
def s_i(n=84):
    """팽팽하다가(0~20) 줄이 끊어져 양쪽 다 엉덩방아(20~29), 숨을 고른다"""
    field_(); fix(); S0 = 20
    def build(p, i):
        u = ss(i, S0, S0 + 7); sh = (.12 * math.sin(i * .55) + .03 * math.sin(i * 2.3)) * (1 - u); out = {}
        for j, (s, d) in enumerate(PL):
            b = .05 * abs(math.sin(math.pi * ss(i, S0 + 7, S0 + 12))) ; q = puller(j, s, d, sh, 1.15, i, u, .5 + .5 * math.sin(i * .35 + j * 2) if i > S0 + 24 and j in (0, 2) else 0, i < S0 + 1); out[f"h{j}"] = q["head"]; s > 0 and breath(f"br{j}", q, i, off=j * 5)
        if i < S0: rope("rp", [V((.10, -2.6 + sh, .12)), V((.10, -1.85 + sh, RZ - .05))] + [V((.10, y + sh, RZ + .01 * math.sin(y * 9 + i * 2))) for y in np.linspace(-1.6, 1.6, 15)] + [V((.10, 1.85 + sh, RZ - .05)), V((.10, 2.6 + sh, .16))]); ribbon(sh, RZ, i)
        else:
            f = min(1, (i - S0) / 8); z = lambda q: max(.09, RZ + .45 * math.sin(math.pi * min(1, f * 1.1)) * (1 - q) - (RZ - .09) * f * f)
            for s in (-1, 1): rope(f"rp{s}", [V((.45 + .10 * math.sin(k * 1.9 + s), s * (.10 + .30 * f + k * .17), z(k / 9) + (.07 if s > 0 else 0))) for k in range(10)])
            bx("rb", T3(.55, -.05, .10 + .5 * math.sin(math.pi * f) * (f < 1)) @ E(70 * f, 25 * f, 40 * f), (.012, .055, .13), "red", .004)
        return dict(a={**out, "mid": V((.1, 0, RZ))})
    return loop(n, build, CA, a=dict(hz=HZ(CA)))

# b) 여름: 가만히 서 있어도 땀 -------------------------------------------------------------
CB = ((7.6, -.1, 1.45), (0, 0, 1.10), 62)
def yardw(winter):
    s = 1 if winter else -1
    def h(X, Y): return (LD.fb(X * .5, Y * .5, 5) - .5) * .12 + (LD.fb(X * 3, Y * 3, 8, 2) - .5) * .04
    LD.ground(h, (-24, 8), (-12, 12), "snow" if winter else "soil", 260, 220); rn = random.Random(8); T_ = [(-9, -4.5, 4.4), (-10.5, -2.0, 5.2), (-11, 1.4, 4.8), (-9.4, 4.2, 4.6), (-10, 6.5, 5.4), (-10, -7, 5)]
    for i, (x, y, q) in enumerate(T_): LD.pine(x, y, 0, q, 90 + i, "grass", True) if winter else SA.tree(x, y, q, 60 + i)
    fence(-7, 7, -6.2, snow=winter); bx("pl", T3(-3.8, 0, .28), (.7, 1.25, .28), "wall", .03); bx("pt", T3(-3.8, 0, .59), (.78, 1.33, .05), "snow" if winter else "cream", .02)   # 단상
    if not winter: LD.tufts("t1", [(rn.uniform(-7, 2.6), rn.uniform(-4, 4), 0) for _ in range(150)], .15, "uni", 8, 3); nets("pud", lambda p: np.maximum(np.hypot(p[..., 0] - .42, (p[..., 1] + .02) / 1.15) - .30 - .09 * vn(p / .12), np.abs(p[..., 2] - .035) - .018), (-.1, -.6, 0), (.95, .6, .07), "water", .016)
    else:
        for i in range(14): LD.stone(rn.uniform(-5, 2.2), rn.choice((-1, 1)) * rn.uniform(.5, 3.5), .05, rn.uniform(.05, .14), 300 + i, "snow")
        snowman(-2.4, 1.72, 1.1)
def canteen_kit():
    def f():
        c = T3(0, 0, 0); nets("ct", lambda p: rbox(p, c, (.055, .10, .12), .05) - .008 * vn(p / .05), (-.09, -.14, -.16), (.09, .14, .16), "uni2", .010); rod("cn", (0, 0, .11), (0, 0, .165), .030, "steel", None, 14); bx("cs", T3(.058, 0, .0), (.006, .02, .10), "web", .002)
    group("can", f)
def s_b(n=32):
    yardw(False); canteen_kit(); fix()
    def build(p, i):
        out = {}; u = ss(i, 8, 14); sk = math.sin(i * 2.2) * ss(i, 15, 17) * (1 - ss(i, 24, 27))
        for j, y in enumerate((0, -.98, .98, -.5, .5)):
            x = 0 if j < 3 else -1.25; w = math.sin(i * .28 + j * 1.7); k = pose(head=(4 + 3 * w + (-26 * u if j == 0 else 0), 4 * w, 0), chest=(4, 0, 0), hl=(.02, .27, .84), hr=(.02, -.27, .84)); M = T3(x, y, 0)
            if j == 0: k = reach(pose(head=(-22 * u + 3, 0, 0), chest=(3 - 5 * u, 0, 0), hl=(.02, .27, .84), er=(-.2, -1, -.2), gr=(.6, .5, .3)), M, hr=V((.30 + .07 * u, -.30 + .22 * u, .58 + .50 * u + .02 * sk)))
            q = man(f"m{j}", k, M, hat="cap"); out[f"h{j}"] = q["head"]
            if j == 0: R_ = T3(*(q["hr"] + V((.03, .03, .06)))) @ E(0, 0, 0) @ E(0, -150 * u, 0) @ T3(0, 0, -.05 * (1 - u)); put("can", R_ @ Matrix.Scale(1.05, 4)); out["can"] = q["hr"] + V((0, 0, .1)); out["lip"] = q["Mh"] @ V((.24, 0, -.12))
        return dict(a=out)
    return loop(n, build, CB, a=dict(hz=HZ(CB), pud=V((.42, 0, .04))))
CC = ((6.6, -.05, 1.20), (0, 0, .92), 66)
def s_c(n=32):
    """겨울: 장갑 낀 언 손으로 맨 위 단추를 잠그려다 자꾸 놓친다"""
    yardw(True); fix()
    def build(p, i):
        out = {}
        for j, y in enumerate((0, -1.02, 1.02)):
            sv = .012 * math.sin(i * 2.9 + j * 2); M = T3(-.55 * (j > 0), y + sv, 0) @ E(0, 0, (0, 14, -14)[j]); w = math.sin(i * .9)
            if j == 0:
                t = i % 16; go = ss(t, 0, 5) - ss(t, 9, 11); k = reach(pose(head=(20 - 8 * ss(t, 9, 11) * (1 - ss(t, 13, 16)), 0, 3 * w), chest=(5, 0, 0), el=(-.2, 1, -.35), er=(-.2, -1, -.35), gl=(.2, -1, .2), gr=(.2, 1, .2)), M, hl=V((.285, .125 - .055 * go + sv, .80 + .012 * math.sin(i * 2.4))), hr=V((.285, -.125 + .055 * go + sv, .79 - .012 * math.sin(i * 2.7))))
            else: k = reach(pose(head=(10, 5 * math.sin(i * .4 + j), 0), chest=(9, 0, 0), el=(-.3, 1, -.4), er=(-.3, -1, -.4)), M, hl=M @ V((.24, .04, .74 + .01 * math.sin(i * 2.5))), hr=M @ V((.25, -.04, .78 - .01 * math.sin(i * 2.5))))
            q = person(f"m{j}", k, {**WI, "hatc": ("teal", "denim", "red")[j]}, ("belt",) if j == 0 else ("belt", "scarf"), M, puff=.20); out[f"h{j}"] = q["head"]; breath(f"b{j}", q, i, off=j * 5)
            if j == 0:
                for a, z in enumerate((.235, .165, .09, .015)):
                    B = q["Mc"] @ T3(.186 * q["U"] - (.012 if a == 0 else 0), (.050 if a == 0 else 0) * q["U"], z * q["U"]); rod(f"bt{a}", B.translation, B @ V((.022, 0, 0)), .030, "mustard", .026, 14)
                    if a == 0: out["bt"] = B.translation
        return dict(a=out)
    return loop(n, build, CC, a=dict(hz=HZ(CC)))

# d) 여름밤 모기 ---------------------------------------------------------------------------
def mosq_kit():
    def body():
        nets("mb", lambda p: smin(smin(ell(p, T3(0, 0, 0), (.10, .075, .085)), ell(p, T3(.135, 0, .005), (.060, .055, .055)), .02), cone(p, np.array((-.06, 0, -.02)), np.array((-.34, 0, -.13)), .058, .020), .03), (-.42, -.14, -.22), (.24, .14, .12), "gun", .012)
        for k in range(4): a = V((-.12 - .055 * k, 0, -.042 - .026 * k)); rod(f"mr{k}", a, a + V((-.018, 0, -.008)), .062 - .007 * k, "cream", None, 14)
        rod("mn", (.18, 0, -.01), (.42, 0, -.17), .010, "steel", .003, 6)
        for s in (1, -1):
            nets(f"me{s}", lambda p, s=s: ell(p, T3(.155, s * .042, .022), (.028, .026, .030)), (.11, s * .042 - .04, -.02), (.2, s * .042 + .04, .07), "red", .009); rod(f"ma{s}", (.18, s * .02, .03), (.30, s * .09, .09), .007, "gun", .002, 5)
            for k, x in enumerate((.05, 0, -.05)): a, b, c = V((x, s * .05, -.05)), V((x + (.05 - .05 * k), s * .24, .08)), V((x + .10 - .12 * k, s * .30, -.24)); rod(f"ml{s}{k}", a, b, .010, "gun", .008, 5); rod(f"mk{s}{k}", b, c, .008, "gun", .004, 5)
    group("mos", body); group("wng", lambda: mesh("wg", [(0, 0, 0), (-.06, .16, 0), (-.16, .34, .01), (-.26, .36, .01), (-.24, .20, 0), (-.12, .05, 0)], [(0, 1, 2, 3, 4, 5)], "glass"))
def mosquito(M, i):
    put("mos", M); a = (38, 8, -18, 10)[i % 4]
    for s in (1, -1): put("wng", M @ T3(-.01, s * .03, .07) @ Matrix.Diagonal((1, s, 1, 1)) @ E(a, 0, -10))
CD = ((6.4, -.15, 1.75), (0, -.02, 1.02), 66)
def s_d(n=36):
    """잠든 얼굴로 다가온 모기 → 눈을 번쩍 뜨고 자기 뺨을 찰싹 → 모기는 이미 날아갔다"""
    for i in range(14): bx(f"fl{i}", T3(-1.6 + i * .32, 0, -.03), (.155, 4, .03), "wood", .006)
    SA.blocks("bw", -1.35, -4, 4, .9, 4.2, .62, .30, ("wall",), 4, [(.25, 1.35, 1.35, 2.25)], gap=.008, back="wall"); bx("dd", T3(-1.28, 0, .45), (.05, 4, .46), "teal", .01); bx("dr", T3(-1.22, 0, .93), (.06, 4, .035), "cream", .01)
    bx("nt", T3(-1.75, .8, 1.8), (.02, .8, .7), "denim", 0); nets("mo", lambda p: np.maximum(np.linalg.norm((p - np.array((-1.66, 1.0, 1.98))) * np.array((2.4, 1, 1)), axis=-1) - .15, .115 - np.linalg.norm((p - np.array((-1.66, .93, 2.02)))[..., 1:], axis=-1)), (-1.75, .8, 1.8), (-1.58, 1.2, 2.16), "winl", .012)
    for s in (0, 1): bx(f"wv{s}", T3(-1.26, .25 + 1.1 * s, 1.8), (.07, .05, .50), "cream", .01); bx(f"wh{s}", T3(-1.26, .8, 1.35 + .9 * s), (.07, .60, .05), "cream", .01)
    bx("wm", T3(-1.27, .8, 1.8), (.04, .025, .45), "cream", .005)
    for s in (-1, 1): rod(f"bp{s}", (.40, s * 1.28, 0), (.40, s * 1.28, .82), .035, "steel"); rod(f"bq{s}", (-.55, s * 1.28, 0), (-.55, s * 1.28, 1.0), .035, "steel"); [rod(f"br{s}{z}", (-.55, s * 1.28, z), (.40, s * 1.28, z), .026, "steel") for z in (.55, .78)]
    bx("bs", T3(-.08, 0, .40), (.50, 1.28, .045), "steel", .01); nets("mt", lambda p: rbox(p, T3(-.08, 0, .52), (.47, 1.24, .09), .07) - .012 * vn(p / .09), (-.6, -1.3, .4), (.45, 1.3, .66), "cream", .022); nets("pw", lambda p: rbox(p, T3(-.05, -.95, .68) @ E(0, 0, 0), (.33, .27, .085), .08) - .020 * vn(p / .09), (-.45, -1.28, .55), (.36, -.6, .84), "paper", .016)
    mosq_kit(); fix()
    def build(p, i):
        wk = ss(i, 17, 19); sl = ss(i, 19, 21) - .55 * ss(i, 27, 31); ML = T3(-.02, .02, .80) @ E(0, 0, 90) @ E(0, -90 + 14 * wk, 0); b = .012 * math.sin(i * .5)
        k = pose(pel=(0, 0, .93), head=(-4 + 10 * wk, 0, -32 + 4 * math.sin(i * .5) * (1 - wk)), hl=(.02, .26, .84), hr=(.18, -.24, .95), er=(.6, -.8, 0), gr=(0, 1, .6)); M_ = ML @ T3(0, 0, -.62)
        k = pose(head=(4, 0, -38), hl=(.05, .27, .84), hr=(.05, -.27, .84), er=(.8, -.6, 0)); q0 = V((.26, -.60, .92)); k = reach(k, M_, hr=V((.22, -.28, .90)).lerp(V((.22, -.84, .98)), sl))
        q = person("s", k, dict(top="khaki", bot="uni2", hat="hair", nape=-.1, face="none" if wk < .5 else "dot"), (), M_); nets("bk", lambda p: smin(rbox(p, T3(-.06, .52, .70 + b), (.46, .70, .10), .09), ell(p, T3(-.05, .30, .74 + b), (.36, .52, .17)), .10) - .035 * np.abs(vn(p / np.array([.10, .22, .12]) + 3) - .5) - .012 * vn(p / .05), (-.62, -.30, .5), (.50, 1.28, 1.02), "blanket", .018)
        eyes = {f"e{j}{k}": q["Mh"] @ (V((.238 - .010 * abs(k - 1), y + (k - 1) * .034, -.055 - .016 * (k == 1))) * q["U"]) for j, y in enumerate((.084, -.084)) for k in (0, 1, 2)} if wk < .5 else {}   # 감은 눈 선(2D에서 그린다)
        f = ss(i, 0, 15); tg = q["Mh"] @ V((.34, .02, .0)); st = V((1.9, .95, 1.75)); A_ = st.lerp(tg + V((.16, .05, .18)), f) + V((.0, .10 * math.sin(i * .7), .07 * math.sin(i * 1.1))) * (1 - .6 * f); e = ss(i, 18, 24); A_ = A_.lerp(V((1.6, .95, 1.55)), e) + V((0, .12 * math.sin(i * .8), .10 * math.sin(i * 1.3))) * e
        mosquito(Matrix.Translation(A_) @ E(0, 12 * f, -112 + 10 * math.sin(i * .5) + 150 * ss(i, 24, 30)) @ Matrix.Scale(.86, 4), i); return dict(a=dict(mos=A_, head=q["head"], hand=q["hr"], **eyes))
    return loop(n, build, CD)

# e) 겨울 새벽: 쓸고 돌아보면 또 하얗다 ------------------------------------------------------
CE = ((7.8, .55, 2.35), (0, 0, .82), 60)
def broom_kit():
    def f():
        rod("bh", (0, 0, 0), (0, 0, 1.05), .020, "wood"); rn = random.Random(4); rod("bb", (0, 0, 1.0), (0, 0, 1.10), .045, "red", .06, 12)
        for k in range(46): a, r = rn.uniform(0, 6.28), rn.uniform(0, .05); rod(f"bs{k}", (r * math.cos(a), r * math.sin(a), 1.07), (r * 3.4 * math.cos(a), r * 3.4 * math.sin(a) * 1.3, 1.07 + rn.uniform(.30, .38)), .011, "khaki", .006, 5)
    group("brm", f)
def s_e(n=38):
    import assets_px_snow as SN
    yardw(True); broom_kit()
    for s in (1, -1): nets(f"bk{s}", lambda p, s=s: np.maximum(ell(p, T3(-1.8, s * 1.12, .0), (6.4, .36, .26)) - .10 * vn(p / .22), -p[..., 2] - .05), (-8, s * 1.12 - .5, -.06), (3.6, s * 1.12 + .5, .36), "snow", .05)
    bx("rd", T3(-2, 0, .045), (7.5, .80, .03), "asph", 0); rn = random.Random(2); SP = [(-5.2 + .36 * a + rn.uniform(-.1, .1), -.62 + .31 * b + rn.uniform(-.08, .08), rn.uniform(.24, .32)) for a in range(25) for b in range(5)]
    group("sp", lambda: nets("s", lambda p: np.maximum(ell(p, I4, (1, 1, .30)) - .16 * vn(p / .35), -p[..., 2] - .02), (-1.2, -1.2, -.05), (1.2, 1.2, .5), "snow", .09)); fix()
    def build(p, i):
        x = -2.6 + .104 * min(i, 23); stop = ss(i, 22, 25); tn = ss(i, 26, 30); sw = math.sin(i * .95) * (1 - stop)
        for k, (a, b, r) in enumerate(SP):                                                               # 사람 앞·뒤 눈: 빗자루가 닿으면 사라졌다가 곧 다시 쌓인다
            t0 = (a - .55 + 2.6) / .104; c = ss(i, t0 - 1, t0 + 1) if a > -2.4 else 1; c *= 1 - ss(i, max(t0, 0) + 7, max(t0, 0) + 15); v = r * (1 - c); v > .03 and put("sp", T3(a, b, .06) @ Matrix.Diagonal((v, v * 1.05, v * .62, 1)))
        M = T3(x, 0, .07) @ E(0, 0, 14 * sw + 158 * tn); k = walk((i / 12 * 1.1) % 1, hands=False, lean=6) if i < 23 else pose(head=(8, 0, 0)); k = dict(k); top = M @ V((.20, .16, 1.02)); tip = M @ V((.66 - .25 * tn, .42 * sw - .1, .03)); d = (top - tip).normalized(); k = reach({**k, "el": (-.2, 1, -.2), "er": (-.2, -1, -.2), "head": (14 * (1 - stop) + 16 * ss(i, 31, 34), 0, 8 * sw)}, M, hl=top - d * .12, hr=top - d * .50)
        q = man("s", k, M, True, hatc="red"); put("brm", along(top, tip)); breath("b", q, i); return dict(a=dict(head=q["head"], tip=tip, back=V((x - 1.5, 0, .1))))
    return loop(n, build, CE, a=dict(hz=HZ(CE)))

# f) 같은 곳의 여름과 겨울: 온도계 -----------------------------------------------------------
CF = ((9.0, 0, 1.75), (0, 0, 1.34), 60); Z0, ZK = .62, .0345                                          # 눈금: 높이 = Z0 + (온도+15)*ZK
TZ = lambda c: Z0 + (c + 15) * ZK
def s_f(n=42):
    half(-1, seed=6); half(1, seed=6); fence(-7, -.3); fence(.3, 7, snow=True)
    bx("tb", T3(0, 0, 1.36), (.05, .30, 1.10), "paper", .03); bx("tw", T3(-.03, 0, 1.36), (.05, .35, 1.15), "wood", .03); bx("tl", T3(0, 0, .09), (.25, .42, .08), "wall", .02)
    nets("tu", lambda p: np.maximum(smin(cone(p, np.array((.085, 0, .55)), np.array((.085, 0, 2.30)), .062, .062), ell(p, T3(.10, 0, .42), (.11, .135, .135)), .03), p[..., 0] - .10), (-.1, -.2, .2), (.25, .2, 2.4), "glass", .014)
    for c in range(-15, 36, 5): z = TZ(c); bx(f"tk{c}", T3(.055, .18, z), (.008, .07 if c % 10 == 0 else .042, .010), "gun", 0)
    bx("t0", T3(.055, -.16, TZ(0)), (.008, .09, .012), "blue", 0); fix()
    def build(p, i):
        c = -15 + 43.9 * ss(i, 2, 13) - 40.7 * ss(i, 19, 31) + .35 * math.sin(i * 1.1); hot = ss(i, 4, 12) * (1 - ss(i, 18, 24)); cold = ss(i, 22, 30); out = {}
        nets("bl", lambda p: ell(p, T3(.13, 0, .42), (.095, .105, .105)), (0, -.13, .28), (.26, .13, .56), "red", .012); rod("mc", (.118, 0, .46), (.118, 0, TZ(c)), .040, "red", None, 16)
        M = T3(.1, -1.02, 0) @ E(0, 0, 18); fa = math.sin(i * 1.5); k = reach(pose(head=(4 - 10 * hot, 0, 10), chest=(2, 0, 0), er=(-.3, -1, -.3)), M, hr=M @ V((.34, -.02 + .05 * fa, .84))); q = man("u", k, M); bx("fan", T3(*(q["hr"] + V((.03, .03, .10)))) @ E(0, 22 * fa, 18), (.012, .10, .12), "mustard", .01); out["su"] = q["head"]
        M = T3(.1, 1.02 + .014 * math.sin(i * 2.8), .05) @ E(0, 0, -18); k = reach(pose(head=(10, 0, -8 * cold), chest=(8, 0, 0), el=(-.3, 1, -.4), er=(-.3, -1, -.4)), M, hl=M @ V((.26, .05, .80 + .02 * math.sin(i * 1.7))), hr=M @ V((.26, -.05, .80 - .02 * math.sin(i * 1.7)))); q = man("w", k, M, True); breath("b", q, i); out["wi"] = q["head"]
        return dict(a={**out, "mc": V((.12, 0, TZ(c))), "z28": V((.12, 0, TZ(28.9))), "z11": V((.12, 0, TZ(-11.8)))})
    return loop(n, build, CF, a=dict(hz=HZ(CF)))

# g) 18칸 달력 길 ---------------------------------------------------------------------------
SEA = lambda m_: "WWPPPSSSAAAW"[(m_ - 1) % 12]                                                          # 12~2 겨울, 3~5 봄, 6~8 여름, 9~11 가을
TL = 1.02; LY = {0: -.62, 1: .62}; M0 = {0: 7, 1: 1}; GS, GF = 14, 4.0                                  # 줄 0=7월 입대, 1=1월 입대. 14장부터 네 장에 한 칸
def tile_kit():
    def base(c, top):
        return lambda: (bx("b", T3(0, 0, -.16), (.475, .55, .13), c, .03), bx("t", T3(0, 0, -.02), (.49, .565, .035), top, .02))
    def summer():
        base("wood", "canopy")(); rn = random.Random(1); LD.tufts("t", [(rn.uniform(-.42, .42), rn.choice((-1, 1)) * rn.uniform(.36, .5), .01) for _ in range(16)], .15, "uni", 7, 2)
        x, y = -.30, -.42; rod("sf", (x, y, 0), (x + .02, y, .52), .016, "uni"); [rod(f"sp{k}", (x + .04, y, .54), (x + .05, y + .15 * math.cos(k * .628), .54 + .15 * math.sin(k * .628)), .030, "mustard", .016, 6) for k in range(10)]; rod("sc", (x + .03, y, .54), (x + .075, y, .54), .065, "wood", .055, 14)
    def winter(): base("rock", "snow")(); [nets(f"n{k}", lambda p, x=x, y=y, r=r: np.maximum(np.linalg.norm(p - np.array((x, y, 0)), axis=-1) - r - .03 * vn(p / .08), -p[..., 2]), (x - r - .05, y - r - .05, 0), (x + r + .05, y + r + .05, r + .05), "snow", .025) for k, (x, y, r) in enumerate(((.25, -.44, .11), (-.1, .46, .13), (.3, .42, .08)))]; snowman(-.28, -.40, .62, "ts")
    def spring():
        base("wood", "canopy2")(); rn = random.Random(3); rod("tr", (-.3, .42, 0), (-.28, .42, .42), .030, "wood", .02); [nets(f"bl{k}", lambda p, c=c: np.linalg.norm(p - np.array(c), axis=-1) - .13 - .05 * (vn(p / .06) - .5), [q - .2 for q in c], [q + .2 for q in c], "skind", .02) for k, c in enumerate(((-.28, .42, .52), (-.22, .34, .60), (-.32, .48, .64)))]; [nets(f"pt{k}", lambda p, x=x, y=y: ell(p, T3(x, y, .02), (.03, .025, .01)), (x - .05, y - .05, 0), (x + .05, y + .05, .05), "skind", .010) for k, (x, y) in enumerate((rn.uniform(-.4, .4), rn.uniform(-.5, .5)) for _ in range(9))]
    def autumn():
        base("wood", "khaki")(); rn = random.Random(5); rod("tr", (-.3, .42, 0), (-.28, .42, .42), .030, "wood", .02); [nets(f"bl{k}", lambda p, c=c: np.linalg.norm(p - np.array(c), axis=-1) - .13 - .05 * (vn(p / .06) - .5), [q - .2 for q in c], [q + .2 for q in c], ("rust", "mustard", "rust")[k], .02) for k, c in enumerate(((-.28, .42, .52), (-.22, .34, .60), (-.32, .48, .64)))]
        for k in range(13): x, y = rn.uniform(-.42, .42), rn.uniform(-.5, .5); bx(f"lf{k}", T3(x, y, .025) @ E(rn.uniform(-20, 20), rn.uniform(-20, 20), rn.uniform(0, 90)), (.035, .025, .006), rn.choice(("rust", "mustard", "red")), 0)
    for k, f in (("S", summer), ("W", winter), ("P", spring), ("A", autumn)): group("T" + k, f)
def prog(i): t = max(0, (i - GS) / GF); return min(17, t)
def s_g(n=96):
    """두 줄 18칸을 나란히 깡충깡충. 옷도 계절 따라 바뀐다"""
    LD.ground(lambda X, Y: (LD.fb(X * .5, Y * .5, 4) - .5) * .25 - .42, (-16, 34), (-16, 16), "canopy2", 220, 200); rn = random.Random(9); LD.tufts("gt", [(rn.uniform(-8, 24), rn.choice((-1, 1)) * rn.uniform(1.5, 5), -.38) for _ in range(330)], .22, "uni", 8, 5)
    for k in range(17): SA.tree(-10 + 2.1 * k, (-1) ** k * rn.uniform(3.3, 5.4), rn.uniform(2.4, 3.4), 200 + k) if k % 3 else LD.pine(-10 + 2.1 * k, (-1) ** k * rn.uniform(3.2, 4.8), -.4, rn.uniform(2.6, 3.6), 260 + k)
    tile_kit(); [put("T" + SEA(M0[l] + k), T3(k * TL, LY[l], 0) @ Matrix.Diagonal((1, -1 if l == 0 else 1, 1, 1))) for l in (0, 1) for k in range(18)]; fix()
    def build(p, i):
        t = prog(i); k = int(t); f = t - k; h = ss(f, .25, .95) if k < 17 else 0; hp = .34 * math.sin(math.pi * h); x = (k + h) * TL; out = {}; idle = math.sin(i * .8) * (t == 0 or t >= 17)
        for l in (0, 1):
            s = SEA(M0[l] + int(k + h + .5)); M = T3(x, LY[l], .015 + hp + .02 * abs(idle)) @ E(0, 0, (8, -8)[l]); up = math.sin(math.pi * h)
            kk = pose(pel=(0, 0, .93 - .05 * (1 - up) * (0 < t < 17)), hip=(6 * up, 0, 0), head=(-4, 4 * idle, 0), hl=(.10 + .15 * up, .32 + .10 * up, .84 + .34 * up), hr=(.10 + .15 * up, -.32 - .10 * up, .84 + .34 * up), fl=(.05 + .22 * up, .11, .09 + .10 * up), fr=(.05 - .18 * up, -.11, .09 + .14 * up), tl=(20 * up, 8), tr=(34 * up, 8))
            wd = dict(S=SU, W=WI, P={**SU, "top": "uni"}, A={**SU, "top": "uni"})[s]; q = person(f"r{l}", kk, {**wd, "size": .86}, ("belt", "scarf") if s == "W" else ("belt",), M, puff=.2 if s == "W" else 0); out[f"r{l}"] = q["head"]; out[f"f{l}"] = V((x + .5, LY[l], -.1)); s == "W" and breath(f"b{l}", q, i)
        cx = x; zoom = 1 - ss(i, 2, GS); return dict(cam=((cx + 7.6, 0, 3.05), (cx - .35, 0, .62), 56), a=out)
    c0 = ((7.6, 0, 3.05), (-.35, 0, .62), 56); return loop(n, build, c0, a=dict(hz=HZ(c0)))

# h) 나가는 날: 계절이 서로 바뀌어 있다 --------------------------------------------------------
CH = ((9.0, 0, 1.62), (0, 0, 1.12), 62)
def s_h(n=40):
    """왼쪽(7월 입대)은 눈 속, 오른쪽(1월 입대)은 한여름. 정문을 나와 서로의 날씨를 보고 놀란다"""
    R_ = T3(0, 0, 0) @ E(0, 0, 180); o0 = set(bpy.data.objects); half(1, -8, 15, seed=7); half(-1, -8, 15, seed=7); fence(-7, -1.9, 4.6, snow=False); fence(1.9, 7, 4.6, snow=True); bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o not in o0]: o.matrix_world = R_ @ o.matrix_world                                                       # 반 바퀴 돌려 눈은 왼쪽·여름은 오른쪽(나무·울타리는 뒤로)
    for o in [o for o in bpy.data.objects if o.name.startswith(("tt", "tl", "pt", "pa", "ps")) and o not in o0]: pass
    for i, (x, y, q) in enumerate(((-7.5, -2.6, 4.4), (-8.6, -4.6, 5.0))): LD.pine(x, y, 0, q, 150 + i, "grass", True)
    for i, (x, y, q) in enumerate(((-7.6, 2.7, 4.2), (-8.6, 4.8, 4.8))): SA.tree(x, y, q, 160 + i)
    for s in (-1, 1): SA.blocks(f"gp{s}", -1.95, s * 1.72 - .28, s * 1.72 + .28, 0, 2.30, .30, .20, ("brickw",), 3 + s, gap=.010, dep=.24); bx(f"gc{s}", T3(-1.95, s * 1.72, 2.36), (.34, .36, .07), "cream", .02); nets(f"gs{s}", lambda p, s=s: np.maximum(ell(p, T3(-1.95, s * 1.72, 2.43), (.34, .36, .12)) - .03 * vn(p / .1), 2.42 - p[..., 2]), (-2.4, s * 1.72 - .45, 2.4), (-1.5, s * 1.72 + .45, 2.62), "snow", .03) if s < 0 else rod("gl", (-1.95, 1.72, 2.43), (-1.95, 1.72, 2.66), .13, "winl", .10, 12)
    bx("gb", T3(-1.95, 0, 2.62), (.10, 1.45, .16), "teal", .02); [bx(f"gz{k}", T3(-1.84, -1.2 + .4 * k, 2.62), (.012, .10, .10), "cream", .005) for k in range(7)]; fix()
    def build(p, i):
        out = {}; x = -2.9 + .145 * min(i, 21); st = ss(i, 20, 23); lk = ss(i, 24, 27) * (1 - ss(i, 33, 36)); wv = ss(i, 35, 38)
        for l, y in ((0, -.66), (1, .66)):
            s = -1 if l == 0 else 1; k = dict(walk((i / 12 * 1.15 + .5 * l) % 1)) if i < 21 else pose(chest=(-3, 0, 0)); M = T3(x, y, .05 if l == 0 else 0) @ E(0, 0, (4, -4)[l] * st); k["head"] = (-4 * lk - 8 * wv, 0, -s * 52 * lk)
            up = max(0, wv) * (.5 + .5 * math.sin(i * 1.6)); a = "hr" if l == 0 else "hl"; k[a] = tuple(V(k[a]).lerp(V((.25, s * .42, 1.62)), max(wv, .0)))
            q = person(f"v{l}", k, {**(WI if l == 0 else SU), "pack": "uni2"}, ("belt", "pack") + (("scarf",) if l == 0 else ()), M, puff=.2 if l == 0 else 0); out[f"v{l}"] = q["head"]; l == 0 and breath("b", q, i)
        return dict(a=out)
    return loop(n, build, CH, a=dict(hz=HZ(CH)))
SHOTS = dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i)
if __name__ == "__main__": main(SHOTS)
