"""MD170 재입대 꿈 3D(특정 부대가 아닌 개략. 통지서·문서 양식·계급 표지는 그리지 않는다). 앞=+X(카메라 쪽), 화면 오른쪽=+Y.
샷: a 거울 속 군복 입은 내가 나를 끌고 들어간다 / b 첫째 꿈(또 쌓이는 보급품) / c 침대에서 벌떡 → 안심 → 다시 눕는다 / d 둘째 꿈(뜯어도 뜯어도 D-1) / e 스무 명의 꿈 구름 / f 이미 붙은 시험을 또 치는 꿈 / g 거울을 사이에 둔 주먹 인사 / h 두 꿈 사이에 앉은 나
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_redream.py <샷,…> px3/MD170 [장 번호,…]"""
from assets_px_watch3 import *
import assets_px_watch3 as W3
CIV = dict(top="teal", bot="denim", boot="cream", sole="khaki", hat="hair", nape=-.1, cargo=False, face="none")       # 전역한 나
SOL = dict(top="uni", bot="uni2", boot="boot", hat="hair", nape=-.1, face="none")                                     # 꿈속 군복
lerp = lambda a, b, u: tuple(x + (y - x) * u for x, y in zip(a, b))
mixc = lambda a, b, u: (lerp(a[0], b[0], u), lerp(a[1], b[1], u), a[2] + (b[2] - a[2]) * u)
# ---------------- 소품 ----------------
def helmet():
    """머리에 얹는 헬멧: 원점 = 머리 중심(반지름 .24)"""
    nets("h", lambda p: np.maximum(np.maximum(ell(p, T3(-.01, 0, .03), (.285, .275, .265)), -ell(p, T3(-.01, 0, .0), (.255, .245, .235))), .045 + .06 * np.clip(p[..., 0] / .2, -1, 1) * 0 - p[..., 2]) - .004 * vn(p / .05), (-.34, -.33, .0), (.34, .33, .34), "helm", .012)
    nets("hr", lambda p: np.maximum(np.abs(np.sqrt(((p[..., 0] + .01) / .292) ** 2 + (p[..., 1] / .282) ** 2) - 1) * .28 - .014, np.abs(p[..., 2] - .060) - .016), (-.36, -.34, .02), (.36, .34, .10), "helm", .010); tube("hb", [(.285 * math.cos(a) - .01, .278 * math.sin(a), .115) for a in (TAU * k / 28 for k in range(29))], [.011] * 29, "khaki", 6)
def boots():
    """발목이 긴 군화 한 켤레, 바닥 z 0, 코가 +X"""
    for s in (1, -1):
        y = s * .085; nets(f"b{s}", lambda p: np.maximum(smin(ell(p, T3(.05, y, .055), (.135, .068, .062)), cone(p, A_(-.04, y, .06), A_(-.05, y, .235), .062, .060), .03) - .003 * vn(p / .03), .012 - p[..., 2]), (-.16, y - .1, 0), (.22, y + .1, .32), "boot", .011); bx(f"so{s}", T3(.045, y, .012), (.135, .066, .013), "gun", .008); rod(f"bo{s}", (-.05, y, .262), (-.05, y, .292), .060, "khaki", .060, 14)
        for k in range(4): rod(f"l{s}{k}", (.025 - .012 * k, y - .034, .125 + .035 * k), (.025 - .012 * k, y + .034, .125 + .035 * k), .007, "khaki", None, 5)
def fold(c, h, seed, c2=None):
    """접은 옷·모포: 바닥 z 0, 높이 h"""
    nets("f", lambda p: rbox(p, T3(0, 0, h / 2), (.19, .27, h / 2), .045) - .014 * vn(p / .055 + seed) - .010 * (np.abs((p[..., 2] * (3 / h)) % 1 - .5) < .12), (-.26, -.34, -.05), (.26, .34, h + .06), c, .014)
    if c2: bx("s", T3(.02, 0, h / 2), (.196, .030, h / 2 + .008), c2, .01); bx("s2", T3(0, .0, h + .006), (.19, .030, .008), c2, .003)
def canteen(): nets("c", lambda p: ell(p, T3(0, 0, .12), (.085, .055, .13)) - .003 * vn(p / .03), (-.12, -.09, -.03), (.12, .09, .28), "uni2", .011); rod("cc", (0, 0, .24), (0, 0, .29), .030, "gun", None, 12); tube("cs", [(.088 * math.cos(a), 0, .12 + .135 * math.sin(a)) for a in (TAU * k / 20 for k in range(21))], [.010] * 21, "khaki", 6)
def kits():
    group("helm", helmet); group("boots", boots); group("f0", lambda: fold("blanket", .12, 1, "khaki")); group("f1", lambda: fold("uni", .09, 4)); group("f2", lambda: fold("uni2", .10, 7, "web")); group("cant", canteen)
def cloud(nm, c="snow", k=1.0):
    """꿈 구름: 가운데 원점, 너비 약 1.3, 얇은 판(앞면 +X)"""
    B = [(0, -.36, 0, .27), (0, .36, .02, .28), (0, -.12, .16, .28), (0, .18, .18, .26), (0, 0, -.12, .30), (0, -.30, -.14, .20), (0, .32, -.13, .21)]
    def f(p):
        d = None
        for x, y, z, r in B: q = ell(p, T3(x, y, z), (r * .42, r, r)); d = q if d is None else smin(d, q, .05)
        return d - .006 * vn(p / .09)
    nets(nm, f, (-.2, -.72, -.5), (.2, .72, .52), c, .020)
def plant(x, y, k=1.0):
    lathe2 = [(.10, 0), (.13, .20), (.15, .22), (.15, .25), (.0, .25)]; rod("pp", (x, y, 0), (x, y, .24 * k), .11 * k, "copper", .15 * k, 16); rn = random.Random(5)
    for j in range(13): a = j * 2.4; l = (.34 + .22 * rn.random()) * k; t = R(38 + 34 * rn.random()); c = V((math.cos(a) * math.cos(t), math.sin(a) * math.cos(t), math.sin(t))); b = V((x, y, .24 * k)); s = c.cross(V((0, 0, 1))).normalized() * .050 * k; m = b + c * l * .6 + V((0, 0, .03)); e = b + c * l; mesh(f"pl{j}", [b - s * .3, b + s * .3, m + s, e, m - s], [(0, 1, 2, 4), (4, 2, 3)], "uni" if j % 3 else "uni2")
def home(y0=-3.2, y1=3.2, hole=None, x=0.0, floor=True, z1=4.4):
    """집 방: 마루 + 줄무늬 벽지. hole=(y0, y1, z0, z1) 거울 구멍"""
    if floor:
        rn = random.Random(4)
        for i in range(20): bx(f"fl{i}", T3(x + .14 + i * .28, (y0 + y1) / 2, -.03 + rn.uniform(-.004, .004)), (.135, (y1 - y0) / 2, .03), ("wood", "khaki")[i % 6 == 2], .006)
    n = int(round((y1 - y0) / .32))
    for k in range(n):
        a, b = y0 + .32 * k, y0 + .32 * (k + 1); c = ("paper", "cream")[k % 2]
        if hole and b > hole[0] + .01 and a < hole[1] - .01:
            a2, b2 = a, b
            bx(f"wa{k}", T3(x - .04, (a + b) / 2, (hole[3] + z1) / 2), (.04, .16, (z1 - hole[3]) / 2), c, 0); hole[2] > .02 and bx(f"wb{k}", T3(x - .04, (a + b) / 2, hole[2] / 2), (.04, .16, hole[2] / 2), c, 0)
        else: bx(f"wa{k}", T3(x - .04, (a + b) / 2, z1 / 2), (.04, .16, z1 / 2), c, 0)
    bx("sk", T3(x + .02, (y0 + (hole[0] if hole else y1)) / 2, .07), (.025, ((hole[0] if hole else y1) - y0) / 2, .07), "wood", .008)
    if hole: bx("sk2", T3(x + .02, (hole[1] + y1) / 2, .07), (.025, (y1 - hole[1]) / 2, .07), "wood", .008)
def barracks(x0, y0, y1, zf=0.0):
    """거울 속 생활관 한 칸: 벽돌·청록 널·관물대·침대"""
    W = y1 - y0; SA.blocks("bb", x0, y0, y1, zf + 1.0, zf + 3.4, .46, .22, ("wall",), 6, [], gap=.008, back="wall"); bx("bd", T3(x0 + .05, (y0 + y1) / 2, zf + .5), (.05, W / 2, .5), "teal", .01); bx("be", T3(x0 + .10, (y0 + y1) / 2, zf + 1.0), (.06, W / 2, .04), "cream", .01); [bx(f"bv{k}", T3(x0 + .11, y0 + .2 * k, zf + .48), (.012, .014, .46), "cream", 0) for k in range(int(W / .2) + 1)]
    bx("bf", T3((x0 + 0) / 2, (y0 + y1) / 2, zf - .04), (-x0 / 2, W / 2, .04), "rust", 0)
    for s, y in ((-1, y0), (1, y1)): bx(f"bs{s}", T3(x0 / 2, y + s * .03, zf + 1.7), (-x0 / 2, .03, 1.7), "wall", 0)

# a) 거울 속 내가 손을 뻗는다
HA = (-.16, 1.12, .12, 2.24); YM = .48
CA = ((6.3, -.95, 1.42), (0, .16, 1.24), 61)
def s_a(n=40):
    home(-3.2, 3.2, HA); barracks(-2.3, -.9, 1.9, .12); [bx(f"lk{k}", T3(-2.02, -.25 + .62 * k, 1.05), (.22, .29, .92), ("khaki", "uni2", "khaki", "uni2")[k], .015) for k in range(4)]; [bx(f"lh{k}", T3(-1.79, -.05 + .62 * k, 1.15), (.012, .018, .09), "gun", .003) for k in range(4)]; [bx(f"lv{k}{j}", T3(-1.795, -.25 + .62 * k, 1.68 + .06 * j), (.006, .14, .012), "gun", 0) for k in range(4) for j in range(3)]
    y0, y1, z0, z1 = HA
    for s, y in ((-1, y0), (1, y1)): bx(f"fr{s}", T3(.05, y + s * .05, (z0 + z1) / 2), (.07, .065, (z1 - z0) / 2 + .11), "wood", .025); bx(f"fg{s}", T3(.115, y + s * .015, (z0 + z1) / 2), (.012, .018, (z1 - z0) / 2), "mustard", .004)
    for z in (z0, z1): bx(f"fh{z}", T3(.05, (y0 + y1) / 2, z + (.05 if z == z1 else -.05)), (.07, (y1 - y0) / 2 + .11, .065), "wood", .025); bx(f"fk{z}", T3(.115, (y0 + y1) / 2, z), (.012, (y1 - y0) / 2, .018), "mustard", .004)
    for k, (y, z, l) in enumerate(((.02, 1.98, .24), (.12, 1.92, .30), (1.00, .52, .22))): bx(f"gl{k}", T3(.03, y, z) @ E(-38, 0, 0), (.004, .012, l / 2), "screen", 0)      # 거울 반짝임
    plant(.35, 1.62, 1.25); bx("dr", T3(.28, -1.55, .42), (.26, .50, .42), "wood", .02); [bx(f"dw{k}", T3(.55, -1.55, .22 + .36 * k), (.012, .44, .155), "khaki", .01) for k in (0, 1)]; [nets(f"dk{k}", lambda p, k=k: np.linalg.norm(p - A_(.58, -1.55, .22 + .36 * k), axis=-1) - .032, (.5, -1.62, .1), (.66, -1.48, .7), "mustard", .012) for k in (0, 1)]
    rod("lm", (.28, -1.42, .84), (.28, -1.42, 1.16), .022, "steel", None, 10); rod("ls", (.28, -1.42, 1.12), (.28, -1.42, 1.40), .19, "mustard", .11, 20); nets("rug", lambda p: np.maximum(ell(p, T3(1.5, .0, .0), (1.15, 1.35, .05)) - .008 * vn(p / .03), -p[..., 2]), (.2, -1.5, -.01), (2.8, 1.5, .09), "blanket", .035); kits(); gobo((.85, -.62, .70), (.2, -.2, 1.2), .95); fix()
    def build(p, i):
        g = ss(i, 15, 20); pull = ss(i, 24, 38) ** 1.25; sh = .012 * math.sin(i * 2.4)
        XR, YR = .95 - 1.95 * pull, -.34 + .80 * pull; ZR = .34 * math.sin(math.pi * min(1, pull * 1.05)) + .12 * ss(i, 34, 38); R_ = T3(XR, YR, ZR) @ E(0, -20 * pull * (1 - ss(i, 36, 40)) - 5 * (i >= 20), 0) @ E(0, 0, 6 - 6 * pull)
        LX = -.62 + .62 * g - .62 * pull; L_ = T3(LX, YM - .05 * g, .13 + .012 * math.sin(i * .9)) @ E(0, 24 * g * (1 - .6 * pull), 0) @ E(0, 0, -10 * g)
        fl = math.sin(i * 1.9) * (pull > .03); q = person("r", pose(head=(-3, 6 * math.sin(i * .5), 9 * math.sin(i * .45) * (1 - pull)), hl=(.20 + .22 * pull, .46, 1.18 + .20 * pull + .05 * fl), hr=(.22 + .26 * pull, -.46, 1.18 + .20 * pull - .05 * fl), el=(0, 1, -.2), er=(0, -1, -.2), gl=(0, .2, 1), gr=(0, -.2, 1), fl=(.05 + .34 * pull, .12, .09 + .25 * pull + .04 * fl), fr=(.05 + .34 * pull, -.12, .09 + .25 * pull - .04 * fl)), CIV, (), R_)
        look = (.030, .0) if i < 6 or 12 < i < 22 else (.0, .0); face(q, "shock", look=look, nm="fr", mouth="O" if i > 2 else "o")
        shl, shr = R_ @ V((.02, .21, 1.02)), R_ @ V((.02, -.21, 1.02))
        if i < 15: u = hop(i, 0, 4, 1.5) if i < 11 else 1 - ss(i, 11, 15); k = pose(head=(0, 0, -8), hr=(.10 + .12 * u, -.30 + .03 * u, .84 + .70 * u), er=(.1, -1, .15), gr=(0, .8, .6), hl=(.05, .27, .84))
        else: k = reach(pose(head=(-16 * g, 0, 4), el=(.1, 1, .2), er=(.1, -1, .2)), L_, hl=shl, hr=shr)
        s = person("m", k, SOL, ("belt",), L_); face(s, "smug", nm="fm", look=(-.022, -.006)); put("helm", s["Mh"] @ SC_(s["U"]) @ T3(0, 0, .045) @ E(0, -4, 0)); return dict(a=dict(head=q["head"], mir=s["head"]), cam=mixc(CA, ((4.7, -.35, 1.45), (-.2, .40, 1.32), 61), ss(i, 20, 38)))
    return loop(n, build, CA, sun=(.85, -.62, .70), amb=.17, pow=3.3)

# b) 첫째 꿈: 또 입대. 보급품이 하늘에서 끝없이
CB = ((4.9, .62, .62), (0, .02, 1.20), 56)
DROP = [(2, "f0", .13), (7, "f1", .10), (11, "f2", .11), (15, "f1", .10), (19, "f0", .13), (23, "boots", .0)]
def s_b(n=42):
    room((), x1=3.4); [cabinet(y, k) for k, y in enumerate((-1.75, -.88, .0, .88, 1.75))]; kits(); bx("tb", T3(2.55, 0, .30), (.24, 2.4, .035), "wood", .01); [bx(f"tl{s}", T3(2.55, s * 1.3, .14), (.2, .05, .14), "wood", .01) for s in (-1, 1)]; [put("boots", T3(2.52, y, .335) @ E(0, 0, r) @ SC_(1.05)) for y, r in ((-1.02, 8), (-.62, -4), (.66, 6), (1.06, -8))]; gobo((.72, .80, .62), (-.2, 0, 1.25), .74); fix()
    def build(p, i):
        out = {}; imp = sum(max(0, 1 - (i - a - 3) / 3) * (i >= a + 3) for a, _, _ in DROP) + 1.4 * max(0, 1 - abs(i - 32) / 3); top = sum(1 for a, _, _ in DROP if i >= a + 3); pk = ss(i, 20, 26); w = math.sin(i * .8) * (.3 + .12 * top)
        M = T3(-.35, .0, -.022 * min(1.5, imp)) @ E(1.6 * w, 0, 0); k = pose(hip=(-3 - top, 0, 0), chest=(-4, 20 * pk, 0), head=(-5 + 7 * min(1, imp), 15 * pk, 5 * math.sin(i * .5) - 10 * pk), hl=(.46, .20, .84 - .02 * imp), hr=(.46, -.20, .84 - .02 * imp), el=(-.1, 1, -.5), er=(-.1, -1, -.5), gl=(1, 0, .2), gr=(1, 0, .2), fl=(.05, .17, .09), fr=(.05, -.17, .09), kl=(1, .4, 0), kr=(1, -.4, 0))
        q = person("s", k, CIV, (), M); face(q, nm="f", **(FACES["shock"] if i < 5 else mixf("shock", "glare", ss(i, 6, 10)) if i < 30 else mixf("glare", "sad", ss(i, 30, 34)))); H_ = (q["hl"] + q["hr"]) / 2 + V((.06, 0, .05)); z = 0
        for j, (a, nm, h) in enumerate(DROP):
            if i < a: break
            u = min(1, (i - a) / 3); y = 2.4 * (1 - u * u); sw = .018 * w * (j + 1); put(nm, T3(H_.x, H_.y + sw, H_.z + z + y) @ E(-1.5 * w + (25 * (1 - u)), 0, (-6, 5, -3, 7, -5, 0)[j]) @ SC_(1.0)); z += h * (1 - .12 * max(0, 1 - abs(i - a - 4) / 2))
        if i >= 27: u = min(1, (i - 27) / 5); HM = q["Mh"] @ SC_(q["U"]) @ T3(0, 0, .05 - .05 * (i >= 32) * max(0, 1 - (i - 32) / 3)) @ E(0, 3, 0); HM = T3(0, 0, 2.2 * (1 - u * u)) @ HM; put("helm", HM)
        out["head"] = q["head"]; out["st"] = H_; return dict(a=out, cam=mixc(CB, ((4.3, .75, .92), (0, .10, 1.32), 60), ss(i, 20, 34)))
    return loop(n, build, CB, sun=(.72, .80, .62), amb=.15, pow=3.4)

# c) 벌떡 → 휴 → 다시 눕는다(내 방, 달밤)
CC, CC1 = ((2.9, .55, 3.1), (-1.05, .05, 1.10), 58), ((2.55, .30, 2.30), (-.95, .03, 1.28), 62)
def myroom(win=(-1.25, .50)):
    """내 방: 밤 창문·협탁·포스터·화분"""
    room((win,)); bx("hb", T3(-2.12, 0, .72), (.06, .66, .50), "wood", .03); nets("mt", lambda p: rbox(p, T3(-.85, 0, .46), (1.20, .60, .13), .08) - .012 * vn(p / .09), (-2.15, -.7, .28), (.45, .7, .68), "cream", .026); bx("bf", T3(-.85, 0, .24), (1.22, .62, .10), "wood", .02); nets("pw", lambda p: rbox(p, T3(-1.72, 0, .74) @ E(0, 18, 0), (.27, .44, .095), .09) - .020 * vn(p / .09), (-2.1, -.55, .55), (-1.35, .55, .98), "paper", .018)
    bx("nt", T3(-1.95, 1.02, .30), (.24, .27, .30), "wood", .015); bx("nd", T3(-1.70, 1.02, .34), (.012, .21, .12), "khaki", .008); rod("lm", (-1.98, 1.08, .6), (-1.98, 1.08, .86), .02, "steel", None, 8); rod("ls", (-1.98, 1.08, .82), (-1.98, 1.08, 1.06), .17, "mustard", .10, 18); bx("ph", T3(-1.85, .90, .615), (.07, .04, .010), "gun", .006)
    bx("po", T3(WX + .03, .95, 2.05), (.012, .36, .50), "blue", .004); bx("po2", T3(WX + .045, .95, 2.12), (.006, .29, .30), "mustard", .004); nets("po3", lambda p: ell(p, T3(WX + .06, .95, 2.10), (.012, .15, .19)), (WX, .75, 1.85), (WX + .1, 1.15, 2.35), "red", .012)
def s_c(n=32):
    myroom(); gobo((.72, -.80, .78), (-.95, .0, 1.05), .50); fix()
    def build(p, i):
        out = {}; a = hop(i, 2, 7, 1.6) if i >= 2 else 0; b = ss(i, 19, 26); up = 42 * a * (1 - b); sg = .05 * math.sin(math.pi * ss(i, 9, 17)); M = T3(-1.02 + .18 * (up / 42), 0, .78 + .02 * math.sin(i * .6) * (i > 25)) @ E(0, -90 + 30 + up, 0) @ T3(0, 0, -.62); h = up / 42
        k = pose(head=(4 - 4 * h + 16 * sg * 10 * .1, 0, 10 * math.sin(i * 1.4) * (2 <= i < 9)), chest=(2 - 30 * sg, 0, 0), hl=(.20 - .04 * h, .24 - .10 * ss(i, 9, 13) * h, .78 + .24 * h), hr=(.20, -.24, .78 + .10 * h), el=(.2, 1, -.4), er=(.2, -1, -.4), gl=(-1, 0, .2), gr=(1, 0, .2))
        q = person("s", k, {**SL, "top": "teal", "bot": "denim", "face": "none"}, (), M); out["head"] = q["head"]
        if i < 2 or i >= 24: face(q, "sleep", nm="f", mouth="smile" if i >= 24 else "wob")
        elif i < 11: face(q, "shock", nm="f", look=(.03 * math.sin(i * 1.5), 0))
        else: face(q, nm="f", **{**mixf("shock", "sleepy", ss(i, 11, 18)), "mouth": "o" if 11 <= i < 17 else "smile", "brow": ((-.35, .03), (-.35, .03))})
        cover("c", 0, .0, "blanket", x0=-1.05, seed=4); return dict(a=out, cam=mixc(CC, CC1, ss(i, 2, 9) * (1 - .5 * ss(i, 20, 31))))
    return loop(n, build, CC, sun=(.72, -.80, .78), amb=.14, pow=3.4)

# d) 둘째 꿈: 뜯어도 뜯어도 D-1
CD, CD1 = ((5.3, -.95, 1.55), (-1.4, -.14, 1.56), 62), ((5.72, -.55, 2.16), (-1.2, -.12, 1.33), 58)
TEAR = [6, 15, 19, 22, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53]
PW, PH_ = .50, .60                                                                                      # 달력 반폭·반높이
def page():
    """원점 = 윗변 가운데, 아래로 늘어진 종이 한 장 + D-1"""
    nx, nz = 6, 8; vs = [(.05 * (v / nz) ** 2 * 1.2, -PW + 2 * PW * u / nx, -2 * PH_ * v / nz) for v in range(nz + 1) for u in range(nx + 1)]; mesh("pg", vs, [(v * (nx + 1) + u, v * (nx + 1) + u + 1, (v + 1) * (nx + 1) + u + 1, (v + 1) * (nx + 1) + u) for v in range(nz) for u in range(nx)], "paper", True)
    txt("D-1", T3(.05, 0, -.72) @ E(0, 0, 90) @ E(0, 0, 0), .44, "red", .012, "pt"); bx("pr", T3(.012, 0, -.20), (.010, PW * .86, .012), "gun", 0)
def s_d(n=54):
    room(((1.75, .45),), sun=True); [cabinet(y, k) for k, y in enumerate((-2.0, -1.15))]; group("page", page); X = -2.20; YC, ZT = .34, 2.02
    bx("cb", T3(X + .02, YC, ZT - .56), (.03, PW + .07, .74), "wood", .015); bx("ct", T3(X + .11, YC, ZT + .04), (.09, PW + .05, .07), "red", .02); [rod(f"cr{k}", (X + .20, YC - .36 + .24 * k, ZT - .05), (X + .20, YC - .36 + .24 * k, ZT + .12), .022, "steel", None, 10) for k in range(4)]; bx("cs", T3(X + .07, YC, ZT - .60), (.045, PW, .585), "cream", .01); gobo((.80, .72, .62), (X + .5, .1, 1.25), .80); fix()
    rn = random.Random(8); PILE = [(rn.uniform(-.70, .95), rn.uniform(-1.25, 1.05), rn.random(), rn.uniform(-50, 50), rn.uniform(-38, 38), rn.uniform(0, 360)) for _ in range(120)]
    def build(p, i):
        out = {}; W_ = T3(X + .80, -.56, 0); nt = sum(i >= a for a in TEAR); last = max([a for a in TEAR if i >= a], default=-99); nx_ = min([a for a in TEAR if a > i], default=99); gap = nx_ - max(last, 0); pre = ss(i, nx_ - min(4, gap), nx_) if nx_ < 99 else 0; grab = V((X + .20, YC - PW + .05, ZT - 1.0)); fling = max(0, 1 - (i - last) / 4) if last >= 0 else 0
        hand = grab.lerp(V((X + .85, YC - PW - .35, ZT - .62)), fling * (1 - pre)) if i < 44 else None; fz = ss(i, 40, 48); hp = .80 * ss(i, 16, 50); mad = 1 if 16 < i < 42 else 0
        M = W_ @ E(0, 0, 34 - 18 * fz) @ E(2.5 * math.sin(i * 1.3) * mad, 0, 0); k = pose(head=(-4 + 12 * fz, 0, -18 - 4 * fz + 22 * (9 <= i < 14) * 0), chest=(5 * mad, 0, 0), el=(.2, 1, .2), er=(.1, -1, -.3), hr=(.12, -.28, .88), hl=(.06, .30, .84)); k = reach(k, M, hl=hand) if hand else k
        q = person("s", k, SOL, ("belt", "pack"), M); out["head"] = q["head"]; lk = (.030, .004); nm_ = mixf("smug", "smug", 0) if i < 8 else mixf("smug", "shock", ss(i, 8, 10)) if i < 17 else mixf("shock", "glare", ss(i, 17, 20)) if i < 40 else mixf("glare", "tired", ss(i, 40, 45)); face(q, nm="f", look=lk if i < 40 else None, **nm_)
        put("page", T3(X + .125, YC, ZT - .01)); out["cal"] = V((X + .2, YC, ZT - .7))
        for j, a in enumerate(TEAR):                                                                     # 뜯긴 종이가 날아간다
            t = (i - a) / 11
            if 0 <= t < 1: s = -1 if j % 3 else 1; put("page", T3(X + .35 + 1.9 * t, YC - .15 - s * (.0 + 1.0 * t) + .1 * math.sin(6 * t), ZT - .05 + .55 * t - 2.3 * t * t) @ E(s * 120 * t, -95 * t, 60 * t * s) @ SC_(.86))
        for j, (x, y, z, a, b, c) in enumerate(PILE[:int(120 * ss(i, 14, 50))]): z2 = .03 + z * hp * (1 - .35 * abs(y + .2)); put("page", T3(X + 1.0 + x * .9, y, z2) @ E(a * .7, b * .8 + 90, c) @ SC_(.62) @ T3(0, 0, PH_))
        return dict(a=out, cam=mixc(CD, CD1, ss(i, 16, 50)))
    return loop(n, build, CD, sun=(.80, .72, .62), amb=.16, pow=3.3)

# e) 스무 명이 잔다. 12명 위에 군화 구름, 그중 7명은 헬멧 구름
CE = ((11.6, 0, 9.6), (-.35, 0, .55), 72)
ARMY, AGAIN = (0, 2, 3, 5, 6, 8, 9, 11, 13, 14, 16, 19), (2, 5, 6, 9, 13, 16, 19)
SP = [(-2.55 + 1.62 * (k // 5), -1.86 + .93 * (k % 5)) for k in range(20)]
def s_e(n=56):
    rn = random.Random(4); [bx(f"fl{i}", T3(-7 + i * .30, 0, -.03 + rn.uniform(-.004, .004)), (.145, 6.5, .03), ("wood", "khaki")[i % 5 == 2], .008) for i in range(46)]; kits(); group("cw", lambda: cloud("c", "snow")); group("cr", lambda: cloud("c", "red"))
    def sl(j):
        nets("m", lambda p: rbox(p, T3(.15, 0, .07), (.72, .44, .075), .05) - .012 * vn(p / .09), (-.65, -.52, -.03), (.95, .52, .2), "cream", .030); nets("p", lambda p: rbox(p, T3(-.36, 0, .20) @ E(0, 16, 0), (.20, .32, .075), .07) - .018 * vn(p / .09), (-.68, -.42, .05), (-.05, .42, .38), "paper", .022)
        q = person("s", pose(head=(4, 0, (-9, 7, 0)[j]), hl=(.14, .25, .74), hr=(.14, -.25, .74), el=(.2, 1, -.3), er=(.2, -1, -.3)), {**SL, "top": ("teal", "khaki", "red")[j], "face": "none"}, (), T3(-.06, 0, .24) @ E(0, -58, 0) @ T3(0, 0, -.62) @ SC_(.82) @ T3(0, 0, .12), cut=("legs", "boot0", "boot1", "hand0", "hand1")); face(q, "sleep", nm="f")
        nets("c", lambda p: smin(rbox(p, T3(.45, 0, .18), (.46, .46, .07), .06), ell(p, T3(.35, 0, .20), (.42, .30, .15)), .08) - .026 * np.abs(vn(p / A_(.16, .10, .12) + 3 * j) - .5) - .010 * vn(p / .05), (-.12, -.55, .02), (.98, .55, .48), ("blanket", "uni2", "denim")[j], .024)
    [group(f"sl{j}", lambda j=j: sl(j)) for j in range(3)]; fix()
    def build(p, i):
        out = {}
        for k, (x, y) in enumerate(SP): b = 1 + .025 * math.sin(TAU * p * 3 + k * 1.3); put(f"sl{(k * 2 + k // 5) % 3}", T3(x, y, 0) @ Matrix.Diagonal((1, 1, b, 1)))
        for o, k in enumerate(ARMY):
            a = 2 + 1.35 * o; u = hop(i, a, a + 5, 2.4) if i >= a else 0
            if u <= .01: continue
            x, y = SP[k]; r = AGAIN.index(k) if k in AGAIN else -1; c0 = 30 + 2.2 * r; ch = r >= 0 and i >= c0; pu = 1 + .30 * max(0, 1 - abs(i - c0 - 1) / 3) * (r >= 0); M = T3(x - .55, y + .05, 1.16 + .03 * math.sin(i * .35 + k)) @ E(0, -40, 0) @ SC_(.66 * u * pu * (1.06 if ch else .92 if i > 32 else 1)); put("cr" if ch else "cw", M); put("helm" if ch else "boots", M @ T3(.16, 0, -.10 if ch else -.17) @ E(0, 8, (20 if ch else 62)) @ SC_(1.02 if ch else 1.12)); out[f"c{k}"] = M.translation
        return dict(a=out, cam=mixc(((11.2, .5, 9.9), (-.35, 0, 1.75), 63), ((11.2, -.5, 9.3), (-.35, 0, 1.80), 65), i / n))
    return loop(n, build, CE, sun=(.55, -.80, 1.0), amb=.15, pow=3.3)

# f) 이미 붙은 시험을 또 치는 꿈: 연필은 흐물흐물, 시계는 빙빙
CF = ((3.7, -.75, 2.75), (-.05, .02, 1.08), 54)
def s_f(n=42):
    room(((-1.55, .50),), sun=True); [cabinet(y, k) for k, y in enumerate((.55, 1.42))]
    rod("ck", (WX + .05, -.80, 1.12), (WX + .11, -.80, 1.12), .36, "wood", None, 32); rod("cf", (WX + .10, -.80, 1.12), (WX + .125, -.80, 1.12), .31, "paper", None, 32); [bx(f"ct{k}", T3(WX + .13, -.80 + .25 * math.sin(k * TAU / 12), 1.12 + .25 * math.cos(k * TAU / 12)) @ E(-30 * k, 0, 0), (.006, .010, .030), "gun", 0) for k in range(12)]
    bx("dt", T3(.52, 0, .74), (.46, .82, .035), "wood", .015); bx("de", T3(.985, 0, .70), (.014, .80, .055), "khaki", .005); [rod(f"dl{x}{s}", (.52 + x * .38, s * .72, 0), (.52 + x * .38, s * .72, .72), .032, "steel", None, 8) for x in (-1, 1) for s in (-1, 1)]
    for r_, (x, y) in enumerate(((-1.25, -1.35), (-1.25, .9))): bx(f"od{r_}", T3(x, y, .62), (.30, .42, .03), "khaki", .01); [rod(f"ol{r_}{s}", (x + .2, y + s * .36, 0), (x + .2, y + s * .36, .6), .025, "steel", None, 8) for s in (-1, 1)]
    def sheet_():
        bx("sh", I4, (.27, .21, .004), "paper", 0)
        for k in range(7): bx(f"sl{k}", T3(-.19 + .062 * k, (-.03, .0, -.05, .01, -.02, .0, -.06)[k], .006), (.007, (.15, .18, .13, .17, .16, .18, .12)[k], .002), "gun", 0)
        bx("sb", T3(-.245, .0, .006), (.012, .10, .002), "red", 0)
    group("sheet", sheet_); rn = random.Random(3); [put("sheet", T3(.48, .60, .785 + .011 * k) @ E(0, 0, 90 * 0 + rn.uniform(-12, 12))) for k in range(16)]; gobo((.85, -.70, .62), (.2, 0, 1.0), .66); fix()
    def build(p, i):
        out = {}; sh = math.sin(i * 2.2) * .012 * ss(i, 14, 20); M = T3(-.22, 0, -.06); hr = V((.40, -.26, .90 + .012 * math.sin(i * 1.2))); k = reach(pose(head=(7 - 7 * ss(i, 16, 20), 4 * math.sin(i * .3), 3), chest=(12, 0, 0), el=(-.1, 1, -.3), er=(-.1, -1, -.3), gr=(1, 0, -.3)), M, hr=hr, hl=V((.42, .24, .82)))
        q = person("s", k, CIV, (), M @ E(sh * 60, 0, 0)); face(q, nm="f", **(mixf("sleepy", "glare", ss(i, 3, 8)) if i < 17 else mixf("glare", "shock", ss(i, 17, 19)) if i < 32 else mixf("shock", "sad", ss(i, 32, 36)))); out["head"] = q["head"]
        d = ss(i, 11, 19); h = q["hr"] + V((.05, .0, .02)); P_ = []
        for j in range(9):                                                                               # 연필: 꼿꼿하다가 국수처럼 처진다
            u = j / 8 - .35; bend_ = d * max(0, u) ** 1.5; P_.append(h + V((.30 * u * (1 - .3 * d) + .05 * bend_, .10 * u + .05 * d * math.sin(i * .9 - 4 * u) * max(0, u), -.36 * u * (1 - 1.2 * d * (u > 0)) + d * (.24 * max(0, u) - .95 * max(0, u) ** 2))))
        tube("pc", P_[1:8], [.020] * 7, "mustard", 10); tube("pe", P_[:2], [.021] * 2, "red", 10); tube("pt", P_[7:], [.019, .004], "wood", 10)
        put("sheet", T3(.56, -.08, .782) @ E(0, 0, 4) @ SC_(1.25))
        for j, a in enumerate(range(20, 40, 3)):                                                         # 시험지가 끝없이 날아와 쌓인다
            if i >= a: u = min(1, (i - a) / 5); e = ease(u); put("sheet", T3(.56 - .9 * (1 - e), -.10 + .05 * (j % 3) + (1.2 if j % 2 else -1.2) * (1 - e), .792 + .008 * j + 1.1 * (1 - e) ** 1.3) @ E(50 * (1 - e), 0, 4 + (-9, 7, -3, 10)[j % 4]) @ SC_(1.25))
        for nm, l, w, sp in (("hm", .22, .010, 17), ("hh", .14, .014, 3)): a = -i * sp * (1 + d) ; bx(nm, T3(WX + .14, -.80, 1.12) @ E(a, 0, 0) @ T3(0, 0, l / 2), (.006, w, l / 2), "red" if nm == "hm" else "gun", 0)
        return dict(a=out, cam=mixc(CF, ((3.0, -.30, 2.15), (-.1, .0, 1.12), 56), ss(i, 12, 36)))
    return loop(n, build, CF, sun=(.85, -.70, .62), amb=.15, pow=3.4)

# g) 거울 테두리를 사이에 두고 마주 선 둘
CG, CG1 = ((6.7, .10, 1.02), (.2, .05, 1.36), 60), ((5.3, .10, 1.20), (.2, .05, 1.37), 57)
def s_g(n=52):
    home(-3.2, 0.0, None, -1.5); n0 = 3.2; SA.blocks("bb", -1.5, 0.0, 3.2, 1.0, 4.4, .46, .22, ("wall",), 6, [], gap=.008, back="wall"); bx("bd", T3(-1.45, 1.6, .5), (.05, 1.6, .5), "teal", .01); bx("be", T3(-1.40, 1.6, 1.0), (.06, 1.6, .04), "cream", .01); [bx(f"bv{k}", T3(-1.39, .2 * k + .1, .48), (.012, .014, .46), "cream", 0) for k in range(16)]; [bx(f"f2{i}", T3(-1.36 + i * .28, 1.6, -.03), (.135, 1.6, .03), ("rust", "asph")[i % 2], .006) for i in range(20)]
    for s in (-1, 1): bx(f"mf{s}", T3(-.42 + s * .62, 0, 1.28), (.060, .075, 1.20), "wood", .025); bx(f"mg{s}", T3(-.42 + s * .62 + .065, 0, 1.28), (.010, .030, 1.14), "mustard", .004)
    for z in (.08, 2.48): bx(f"mh{z}", T3(-.42, 0, z), (.68, .085, .075), "wood", .025)
    plant(-.75, -1.45, 1.35); bx("sh", T3(-1.36, -.95, 1.72), (.13, .42, .022), "wood", .008); [bx(f"bk{k}", T3(-1.36, -1.22 + .085 * k, 1.87 + .01 * (k % 3)), (.09, .034, .13 + .01 * (k % 3)), ("red", "teal", "mustard", "denim", "cream")[k % 5], .005) for k in range(7)]; cab = None
    bx("lk", T3(-1.16, 1.28, 1.02), (.26, .52, 1.0), "khaki", .015); bx("lk2", T3(-.895, 1.28, 1.02), (.008, .008, .96), "gun", 0); [bx(f"lh{s}", T3(-.89, 1.28 + s * .09, 1.1), (.012, .016, .08), "gun", .003) for s in (-1, 1)]; kits(); gobo((.85, .78, .55), (0, 0, 1.3), 1.0); fix()
    def build(p, i):
        out = {}; ch = ss(i, 13, 19); rc = ss(i, 24, 28); bp = ss(i, 17, 21) * (1 - rc); imp = max(0, 1 - abs(i - 21) / 2); pat = ss(i, 29, 34); w = math.sin(i * .35)
        K1, K2 = T3(.34, -.53 + .03 * pat, .015 * imp) @ E(0, 0, 50), T3(.34, .53 - .10 * pat, .015 * imp + .012 * max(0, w)) @ E(0, 0, -50); FP = V((.62, 0, .98)); rest1, rest2 = K1 @ V((.10, -.30, .62)), K2 @ V((.10, .30, .62))
        hd = V((.44, -.36, 1.60 + .035 * abs(math.sin(i * .9)) * (pat > .9)))
        a = pose(head=(20 * (1 - ch) + 12 * pat, 0, -14), chest=(9 * (1 - ch), 0, 0), hl=(.05, .27, .80), hr=(.05, -.27, .80), el=(-.1, 1, -.3), er=(-.1, -1, -.3)); a = reach(a, K1, hl=rest1.lerp(FP + V((0, -.065, 0)), bp)) if bp > .02 else a
        q = person("r", a, CIV, (), K1); face(q, nm="fr", **(mixf("sad", "sad", 0) if i < 14 else {**mixf("sad", "smug", ss(i, 16, 22)), "brow": ((-.30, .024), (-.30, .024))})); out["r"] = q["head"]
        b = pose(head=(-3, 0, 14), hl=(.05, .27, .80), hr=(.05, -.27, .80), el=(-.1, 1, -.3), er=(-.1, -1, -.1)); hx = rest2.lerp(FP + V((0, .065, 0)), bp) if pat < .02 else rest2.lerp(hd, pat); b = reach(b, K2, hr=hx) if max(bp, pat) > .02 else b
        s = person("m", b, SOL, ("belt",), K2); face(s, nm="fm", **{**FACES["smug"], "eL": (1.06, .14, .0, 0, 0, .024), "eR": (1.06, .14, .0, 0, 0, .024), "brow": ((-.25, .024), (-.25, .024))}); put("helm", s["Mh"] @ SC_(s["U"]) @ T3(0, 0, .045) @ E(0, -5, 0)); out["m"] = s["head"]; out["fp"] = FP
        return dict(a=out, cam=mixc(CG, CG1, ss(i, 6, 40)))
    return loop(n, build, CG, sun=(.85, .78, .55), amb=.17, pow=3.3)

# h) 두 꿈 사이: 왼쪽 구름=보급품, 오른쪽 구름=D-1. 끝에는 뒤에서 헬멧이 슥
CH, CH1 = ((5.4, .18, 1.45), (-1.1, .0, 2.24), 76), ((5.2, -.18, 1.75), (-1.1, .0, 2.24), 79)
def s_h(n=96):
    myroom((-1.35, .50)); kits(); group("cw", lambda: cloud("c", "snow")); group("page", page); gobo((.80, -.72, .70), (-.95, 0, 1.15), .62); fix()
    def build(p, i):
        out = {}; f = math.sin(TAU * i / 30); tp = i >= n - 15; u = ss(i, n - 15, n - 7); lk = .034 * f * (1 - u); M = T3(-1.15, 0, .93 + .008 * math.sin(i * .4)) @ E(0, -14, 0) @ T3(0, 0, -.62)
        k = pose(head=(4 - 4 * u, 0, 16 * f * (1 - u)), fl=(.55, .13, .55), fr=(.55, -.13, .55), kl=(.3, .1, 1), kr=(.3, -.1, 1), hl=(.30, .13, .80), hr=(.30, -.13, .84), el=(0, 1, -.4), er=(0, -1, -.4), gl=(0, -1, .2), gr=(0, 1, .2)); q = person("s", k, {**SL, "top": "teal", "bot": "denim", "face": "none"}, (), M); out["head"] = q["head"]; face(q, nm="f", look=(lk, -.012), **(mixf("tired", "sad", .5 - .5 * math.cos(TAU * i / 48)) if not tp else mixf("sad", "shock", u)))
        nets("pl", lambda p: rbox(p, T3(-.72, 0, .98) @ E(10, -58, 0), (.20, .33, .10), .09) - .020 * vn(p / .09), (-1.1, -.5, .6), (-.35, .5, 1.4), "paper", .020); cover("c", 0, .0, "blanket", x0=-.95, seed=4)
        for s, a in ((-1, max(0, -f)), (1, max(0, f))):
            K_ = T3(-1.05, s * (.43 + .22 * u), 2.60 + .02 * math.sin(i * .3 + s)) @ E(0, 8, 0) @ SC_(.52 + .07 * a); put("cw", K_); out[f"c{s > 0:d}"] = K_.translation
            if s < 0: put("f0", K_ @ T3(.16, 0, -.27) @ SC_(.80)); put("boots", K_ @ T3(.16, .0, -.18) @ E(0, 0, 60) @ SC_(.85)); put("helm", K_ @ T3(.20, .03, .05 + .05 * a * abs(math.sin(i * .9))) @ E(0, 6, 15) @ SC_(.78))
            else: put("page", K_ @ T3(.16, .02, .30) @ E(4 * math.sin(i * .5), 8 * a, 0) @ SC_(.50)); put("page", K_ @ T3(.18, .02 + .0, .30 - .5 * ((i % 15) / 15) ** 2) @ E(60 * (i % 15) / 15, 30 * (i % 15) / 15, 0) @ SC_(.50 * (1 - .6 * (i % 15) / 15))) if a > .2 else None
        for s in (-1, 1):
            for j in range(2): nets(f"db{s}{j}", lambda p, s=s, j=j: np.linalg.norm(p - A_(-1.05, s * (.40 - .03 * j), 2.28 - .07 * j), axis=-1) - (.036 - .010 * j), (-1.2, s * .4 - .2, 2.1), (-.9, s * .4 + .2, 2.4), "snow", .012)
        if tp:                                                                                           # 침대 머리 뒤에서 군복 입은 내가 슥 올라온다
            m = person("m", pose(head=(6, 0, 6), hl=(.34, .30, 1.0), hr=(.34, -.30, 1.0)), SOL, (), T3(-1.90, .0, .20 + 1.05 * u), cut=("legs", "boot0", "boot1")); face(m, "smug", nm="fm", look=(0, -.02)); put("helm", m["Mh"] @ SC_(m["U"]) @ T3(0, 0, .045))
        return dict(a=out, cam=mixc(CH, CH1, ss(i, 0, n - 1)))
    return loop(n, build, CH, sun=(.80, -.72, .70), amb=.145, pow=3.4)
SHOTS = {k: (lambda f=f: shot(f)) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h).items()}
if __name__ == "__main__": main(SHOTS)
