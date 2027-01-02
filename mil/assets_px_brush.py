"""MD172 치약 대청소 3D(특정 부대가 아닌 개략 생활관. 상표·부대 표식 없음. 시키는 사람 없이 셋이 함께 신나게). 앞=+X(카메라 쪽), 화면 오른쪽=+Y.
샷: a 거대한 치약 튜브 위에서 콩콩 / b 솔 셋이 나란히 쓱쓱(위에서) / c 연마제 알갱이 단면 / d 거품 수염 / e 미끌! 하고 받아 주기 / f 바닥에 얼굴을 대고 보기 / g 물걸레가 거품을 데려간다 / h 거울 바닥에 발자국 / i 치약·물걸레
젖은 바닥 반사: 샷 이름 앞에 r을 붙이면(ra, rb, …) 바닥을 숨기고 카메라를 바닥 아래로 뒤집어 찍는다. 2D에서 위아래로 뒤집어 floorw 바닥색 위에만 얹으면 정확한 거울상이다. 바닥 좌표는 앵커 w0~w3.
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_brush.py <샷,…> px3/MD172 [장 번호,…]"""
from assets_px_watch3 import *
import assets_px_watch3 as W3
S.M["floorw"] = (.50, .72, .58)
lerp = lambda a, b, u: tuple(x + (y - x) * u for x, y in zip(a, b)); mixc = lambda a, b, u: (lerp(a[0], b[0], u), lerp(a[1], b[1], u), a[2] + (b[2] - a[2]) * u)
JOY = dict(eL=(1.16, .0, .14, .0, .006, .030), eR=(1.16, .0, .14, .0, .006, .030), brow=((-.22, .034), (-.22, .034)), mouth="smile"); WOW = {**JOY, "mouth": "O"}
LK = lambda f, dx, dz=0.: {**f, "eL": (*f["eL"][:3], dx, dz, f["eL"][5]), "eR": (*f["eR"][:3], dx, dz, f["eR"][5])}
WR = lambda top: dict(top=top, bot="uni2", hat="hair", nape=-.1, cargo=False, face="none"); CA_, CB_, CC_ = WR("mustard"), WR("cream"), WR("blue")      # 세 친구: 노랑·크림·파랑
SUN = (.85, .70, .85)
# ---------------- 방·바닥 ----------------
def hall(wins=((-1.05, .62), (1.05, .62)), beds=True, x1=7.8):
    """생활관: 벽·창·관물대·침대 + 타일 바닥(이름 fl로 시작 → 반사 샷에서 숨김). 창밖은 비워 두고 2D에서 파란 하늘"""
    room(wins); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith("fl")]; group("fl", lambda: bx("t", T3(0, 0, -.03), (.296, .296, .03), "floorw", .006)); bx("flb", T3(2.7, 0, -.08), (5.5, 4.6, .03), "asph", 0)
    for a in range(int((x1 - WX) / .6) + 1):
        for b in range(-7, 7): put("fl", T3(WX + .3 + .6 * a, .3 + .6 * b, 0))
    bx("wt", T3(WX - .06, 0, 5.3), (.05, 4.6, 1.02), "wall", 0); bx("wu", T3(WX + .05, 0, 4.32), (.09, 4.6, .06), "cream", .01)
    if beds: cabinet(0, 0); [bedx(f"bd{k}", y) for k, y in enumerate((-2.0, 2.0))]; [cover(f"cv{k}", y, 0, ("teal", "blanket")[k], seed=k * 3 + 2, flat=True) for k, y in enumerate((-2.0, 2.0))]
def kit():
    for j in range(3):
        rn = random.Random(j + 3); Q0 = [(rn.uniform(-.13, .13), rn.uniform(-.13, .13), rn.uniform(.02, .11), rn.uniform(.045, .10)) for _ in range(17)]
        group(f"fm{j}", lambda Q0=Q0: nets("f", lambda p: np.maximum(np.min([np.linalg.norm(p - A_(*q[:3]), axis=-1) - q[3] for q in Q0], axis=0), -p[..., 2] - .01), (-.25, -.25, -.02), (.25, .25, .24), "snow", .013))
    def dbr(): bx("h", T3(0, 0, .105), (.070, .21, .030), "wood", .01); [bx(f"b{k}{s}", T3(.032 * s, -.18 + .045 * k, .040) @ E(0, -10 * s, 0), (.022, .018, .042), ("teal", "cream")[k % 2], .004) for k in range(9) for s in (-1, 1)]; rod("n", (0, 0, .12), (-.05, 0, .22), .030, "red", None, 10)
    group("dbr", dbr)
    def mop():
        bx("p", T3(0, 0, .09), (.050, .22, .024), "steel", .008); rod("n", (0, 0, .10), (-.05, 0, .22), .032, "blue", None, 10); rn = random.Random(7)
        for k in range(34): s = 1 if k % 2 else -1; y = -.21 + .42 * k / 33; r = rn.uniform(.18, .30); d = rn.uniform(-.06, .06); tube(f"c{k}", [(0, y, .085), (s * r * .35, y * 1.08 + d * .3, .075), (s * r * .75, y * 1.18 + d, .030), (s * r, y * 1.24 + d * 1.5, .016)], [.019, .021, .021, .016], ("paper", "cream")[k % 3 == 0], 7)
    group("mop", mop)
    def bucket(): rod("b", (0, 0, .0), (0, 0, .34), .17, "blue", .225, 26); rod("r", (0, 0, .33), (0, 0, .365), .24, "blue", None, 26); rod("w", (0, 0, .345), (0, 0, .368), .205, "ice", None, 24); [rod(f"s{z}", (0, 0, z), (0, 0, z + .025), .19 + .13 * z * .6, "cream", None, 26) for z in (.10,)]
    group("bkt", bucket)
def foam(pts):
    """[(x, y, 크기) 또는 (x, y, z, 크기)]: 거품 덩어리"""
    for k, q in enumerate(pts):
        x, y, z, s = q if len(q) == 4 else (q[0], q[1], 0, q[2])
        if s > .05: put(f"fm{k % 3}", T3(x, y, z) @ E(0, 0, k * 77) @ SC_(s))
def stick(nm, key, b, top, yaw=0., c="khaki"):
    """자루 달린 솔·물걸레: b=바닥에 닿는 자리, top=자루 끝"""
    b, top = V(b), V(top); put(key, Matrix.Translation(b) @ E(0, 0, yaw)); a = b + V((0, 0, .15)); rod(nm, a, top, .021, c, None, 10); rod(nm + "e", top - (top - a).normalized() * .07, top + (top - a).normalized() * .01, .027, "red", None, 10); return lambda u: a + (top - a) * u
def hold(nm, k, M, W_, L_=None, R_=None, f=JOY, **kw): s = person(nm, reach(k, M, hl=L_, hr=R_), W_, (), M, **kw); face(s, nm="f" + nm, **f); return s
def bar(M, sq=0.0, k=1.0, nm="tp", cap=False):
    """상표 없는 커다란 치약 튜브. 원점=꼬리 아래 가운데, +X가 입구. sq=눌림 0~1. 반환 입구 자리"""
    o0 = set(bpy.data.objects); L0 = 1.45; Z0 = .30 - .10 * sq
    def sec(p, g=0.): u = np.clip(p[..., 0] / L0, 0, 1); ry = .37 - .07 * u + .05 * sq + g; rz = (.035 + (Z0 - .035) * np.clip(u * 1.35, 0, 1) ** .65) + g; return (np.sqrt((p[..., 1] / ry) ** 2 + ((p[..., 2] - Z0) / rz) ** 2) - 1) * np.minimum(ry, rz)
    nets("b", lambda p: np.maximum(sec(p) - .006 * np.sin(p[..., 1] * 46 + 2) * np.clip(1 - p[..., 0] * 1.6, 0, 1), np.maximum(-p[..., 0], p[..., 0] - L0)), (0, -.46, 0), (L0, .46, .64), "cream", .020)
    for j, (a, b, c) in enumerate(((.34, .50, "red"), (.56, .64, "teal"), (1.28, 1.36, "red"))): nets(f"s{j}", lambda p, a=a, b=b: np.maximum(sec(p, .010), np.maximum(a + .22 * p[..., 1] ** 2 - p[..., 0], p[..., 0] - b - .22 * p[..., 1] ** 2)), (a - .04, -.47, -.02), (b + .08, .47, .66), c, .018)
    nets("st", lambda p: np.maximum(sec(p, .012), np.sqrt(((p[..., 0] - .96) / .20) ** 2 + ((p[..., 1]) / .17) ** 2) - 1), (.72, -.2, Z0), (1.20, .2, .66), "ice", .016)           # 글자 없는 둥근 무늬
    bx("cr", T3(-.03, 0, Z0), (.055, .40, .028), "steel", .008); [bx(f"cl{j}", T3(-.03, -.36 + .09 * j, Z0), (.056, .010, .034), "gun", 0) for j in range(9)]
    rod("sh", (L0 - .01, 0, Z0), (L0 + .10, 0, Z0), .285, "cream", .15, 26); rod("nk", (L0 + .09, 0, Z0), (L0 + .22, 0, Z0), .125, "red" if not cap else "teal", .105 if not cap else .14, 20); bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - o0: o.matrix_world = M @ SC_(k) @ o.matrix_world
    return M @ SC_(k) @ V((L0 + .22, 0, Z0))
def paste(P, r=.085, nm="ps"):
    """짜 놓은 치약 줄: 하얀 몸 + 붉은·청록 줄"""
    if len(P) < 3: return
    P = [V(p) for p in P]; n = len(P); rs = [r * (1 + .07 * math.sin(k * 1.9)) * min(1, .35 + .25 * (n - 1 - k)) for k in range(n)]; tube(nm, P, rs, "snow", 14)
    for j, (c, s) in enumerate((("red", -1), ("teal", 1))):
        Q_ = []
        for k, p in enumerate(P): d = P[min(k + 1, n - 1)] - P[max(0, k - 1)]; w = V((-d.y, d.x, 0)); w = w.normalized() if w.length > 1e-5 else V((0, 1, 0)); Q_.append(p + w * s * rs[k] * .48 + V((0, 0, rs[k] * .74)))
        tube(f"{nm}{j}", Q_, [x * .30 for x in rs], c, 8)
WP = lambda **k: dict(k, w0=V((0, -1, 0)), w1=V((0, 1, 0)), w2=V((2, 1, 0)), w3=V((2, -1, 0)))           # 바닥 네 점(2D에서 바닥 좌표를 구한다)

# a) 튜브 위에서 콩콩 뛰면 치약이 화면 쪽으로 쭈욱
CA, CA1 = ((11.1, -.70, 2.5), (.2, .06, 1.25), 62), ((10.3, .05, 2.15), (.3, .06, 1.24), 62); NA = (.97, -.385)
def squig(s):
    """s=나온 길이(m) → 입구(1.05,0,.30)에서 바닥으로 떨어져 꼬불꼬불"""
    if s < .30: return V((NA[0] + .62 * s, NA[1] - .30 * s, .30 - 2.2 * s * s))
    u = s - .30; return V((NA[0] + .186 + .46 * u, NA[1] - .09 + .30 * min(1, u * .7) - .36 * math.sin(u * 3.9) * min(1, u * 2), .095 + .015 * math.sin(u * 9)))
def s_a(n=42):
    hall(); kit(); foam([(1.5, -1.2, 1.3), (1.2, -1.42, 1.0), (1.8, 1.3, 1.4), (1.5, 1.52, 1.0), (.9, 1.5, .8), (2.1, 1.05, .8)]); put("bkt", T3(-.9, 1.25, 0)); fix()
    def build(p, i):
        T_ = 10.5; x = i / T_ + .30; ph = x % 1; k = int(x); air = math.sin(math.pi * max(0, (ph - .22) / .78)); sq = math.sin(math.pi * ph / .22) if ph < .22 else .25 * math.sin((ph - .22) * 30) * max(0, 1 - (ph - .22) * 4); BM = T3(-.45, .50, 0) @ E(0, 0, -32); bar(BM, max(0, sq))
        ln = .30 + .58 * (k + ease(ph / .40)); paste([squig(ln * j / 34) for j in range(35)][::1], .088); z = .56 - .17 * max(0, sq) + .26 * air
        A = person("a", pose(pel=(0, 0, .93 - .16 * max(0, sq)), hl=(.10, .50 + .06 * air, 1.20 + .50 * air), hr=(.10, -.50 - .06 * air, 1.20 + .50 * air), el=(-.1, 1, -.2), er=(-.1, -1, -.2), head=(-3, 6 * math.sin(i * .5), 0), fl=(.0, .13, .09 + .10 * air), fr=(0, -.13, .09 + .16 * air), gl=(0, .3, 1), gr=(0, -.3, 1)), CA_, (), T3(.05, .18, z)); face(A, nm="fa", **LK(WOW if ph > .25 else JOY, 0, -.012))
        bk = .05 * math.sin(i * .8); MB = T3(-.15, 1.00, 0) @ E(-4 + 3 * math.sin(i * .5), 0, -16); B = person("b", pose(head=(6, 0, -12), chest=(-6, 0, 0), hl=(.30, .42, 1.42 + bk), hr=(.34, -.26, 1.36 - bk), el=(0, 1, -.4), er=(0, -1, -.4), gl=(0, 0, 1), gr=(0, 0, 1)), CB_, (), MB); face(B, nm="fb", **LK(FACES["shock"], -.022, -.020))
        MC = T3(-.15, -.80, .03 * abs(math.sin(i * .6))) @ E(0, 0, 14); h = stick("mh", "mop", (.32, -1.00, 0), (.10, -1.12, 1.62), 20); C = hold("c", pose(head=(2, 7 * math.sin(i * .6), 10), el=(.1, 1, -.5), er=(.1, -1, -.5)), MC, CC_, h(.52), h(.76), LK(JOY, .018, -.012))
        return dict(a=WP(nz=V((*NA, .3)), tip=squig(ln), head=A["head"], hb=B["head"], hc=C["head"]), cam=mixc(CA, CA1, ss(i, 0, 40)))
    return loop(n, build, CA, sun=SUN, amb=.24, pow=3.2)

# b) 위에서 내려다본 솔 셋: 박자 맞춰 밀면 거품 물결이 밀려온다
CB, CB1 = ((8.3, -.5, 7.1), (.08, .04, .55), 62), ((8.2, .5, 6.7), (-.10, .04, .55), 62)
def s_b(n=42):
    hall(); kit(); rn = random.Random(9); FM = [(rn.uniform(-.25, .25), -1.35 + 2.7 * (k % 26) / 25 + rn.uniform(-.05, .05), rn.uniform(.8, 1.35)) for k in range(44)]; put("bkt", T3(-.9, 1.15, 0)); fix()
    def build(p, i):
        w = TAU * i / 13; st = .24 * math.sin(w); adv = .55 * p; out = {}; foam([(.84 + adv * .8 + .5 * max(0, st) + .05 * math.sin(w - 1 + y * 3) + x * (.5 + p), y, s * (.50 + .38 * p) * (1 + .06 * math.sin(w + y * 4))) for x, y, s in FM]); foam([(1.26 + adv + .3 * max(0, st) + x * .6, y * .96 + .05, s * (.30 + .45 * p)) for x, y, s in FM])
        for k, y in enumerate((-.74, 0, .74)):
            b = V((.62 + st + adv * .35, y + .10, 0)); M = T3(-.28 + .10 * math.sin(w) + adv * .35, y, .02 * abs(math.cos(w))) @ E(4 * math.sin(w / 2 + k), 0, 0); h = stick(f"h{k}", "dbr", b, b + V((-.66, .17, 1.26)), 0); q = hold(f"s{k}", pose(hip=(8 + 7 * math.sin(w), 0, 0), head=(-20, 9 * math.sin(w / 2 + k * .4), (8, 0, -8)[k]), el=(-.1, 1, -.5), er=(-.1, -1, -.5), fl=(.20, .12, .09), fr=(-.20, -.12, .09)), M, (CC_, CA_, CB_)[k], h(.50), h(.80), (JOY, WOW, JOY)[k]); out[f"h{k}"] = q["head"]
        return dict(a=WP(**out, fm=V((1.5 + adv, 0, .1))), cam=mixc(CB, CB1, ss(i, 0, 41)))
    return loop(n, build, CB, sun=SUN, amb=.22, pow=3.2)

# c) 단면: 솔 끝과 연마제 알갱이가 때를 문질러 뗀다(알갱이에 얼굴을 넣지 않는다)
CC, CC1 = ((5.2, -.75, 1.55), (0, 0, .40), 62), ((4.5, .55, 1.15), (0, .05, .34), 62)
def s_c(n=48):
    hall(beds=False); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('fl')]; bpy.context.view_layer.update(); [setattr(o, 'matrix_world', T3(-1.6, 0, -1.2) @ SC_(1.5) @ o.matrix_world) for o in bpy.data.objects]; rn = random.Random(5); bx('fl9', T3(-3.3, 0, -.06), (2.1, 5, .05), 'floorw', .01); [bx(f'flg{k}', T3(-3.3, -2.4 + .8 * k, -.009), (2.1, .012, .003), 'teal', 0) for k in range(7)]
    bx("s0", T3(-.35, 0, -.05), (.80, 1.6, .05), "floorw", .01); bx("s1", T3(-.35, 0, -.34), (.79, 1.6, .24), "wall", .01); bx("s2", T3(-.35, 0, -.95), (.78, 1.6, .37), "khaki", .01); [nets(f"g{k}", lambda p, c=A_(.44, rn.uniform(-1.1, 1.1), rn.uniform(-.53, -.15)), r=rn.uniform(.03, .07): np.linalg.norm((p - c) / A_(.35, 1.4, 1), axis=-1) - r, (.38, -1.3, -.66), (.48, 1.3, -.04), ("ice", "rust", "steel")[k % 3], .016) for k in range(16)]
    group("gr", lambda: nets("g", lambda p: np.maximum(np.max(np.abs(p @ np.array(E(20, 35, 0).to_3x3()).T), axis=-1) - .046, np.linalg.norm(p, axis=-1) - .064), (-.08,) * 3, (.08,) * 3, "snow", .010))
    GX = 13; DY = [-1.05 + 2.1 * (k + .5) / GX for k in range(GX)]; [group(f"dt{j}", lambda j=j: nets("d", lambda p: np.maximum(ell(p, T3(0, 0, .02), (.80, .115, .060 + .012 * j)) - .07 * (vn(p / .075 + j * 7) - .3), -p[..., 2]), (-.95, -.2, -.01), (.95, .2, .2), "boot", .014)) for j in range(3)]
    GR = [(rn.uniform(-.25, .25), rn.uniform(-.62, .62), rn.uniform(.0, .30) ** 1.6, rn.uniform(0, 360), rn.uniform(.7, 1.25)) for _ in range(58)]; BR = [(x, y) for x in (-.26, .0, .26) for y in (-.36, -.24, -.12, 0, .12, .24, .36)]; fix()
    def build(p, i):
        fr_ = -.62 + 1.16 * ease(p * 1.06); w = TAU * i / 9.5; yb = fr_ - .10 + .24 * math.sin(w); vel = math.cos(w); M = T3(-.02, yb, 0); bx("hd", M @ T3(0, 0, 1.14), (.40, .47, .11), "wood", .02); bx("h2", M @ T3(0, 0, 1.03), (.37, .44, .025), "red", .01)
        for k, (x, y) in enumerate(BR): b = -.16 * vel * (1 + .3 * math.sin(k * 2.1)); tube(f"br{k}", [(x - .02, yb + y, 1.02), (x - .02, yb + y + b * .2, .66), (x - .02, yb + y + b * .6, .32), (x - .02, yb + y + b, .05)], [.034, .033, .030, .024], ("teal", "cream", "teal")[k % 3], 8)
        for k, (x, y, z, a, s) in enumerate(GR): rr = i * 24 * vel; gy = yb + y * (.8 + .2 * math.sin(w + k)); put("gr", T3(x + .18, gy, .065 + z + .03 * abs(math.sin(w * 1.5 + k))) @ E(a + rr, a * 2, a * 3) @ SC_(s))
        for k, y in enumerate(DY):                                                                       # 때: 솔이 지난 칸은 조각나 떠오른다
            d = (fr_ + .22 - y) / .30
            if d < 1: put(f"dt{k % 3}", T3(-.34, y, -.012 - .06 * max(0, d)) @ Matrix.Diagonal((1, 1 - .25 * max(0, d), 1 - .5 * max(0, d), 1)))
            if 0 < d < 4.5:
                for j in range(4): r2 = random.Random(k * 9 + j); u = d / 4.5; q = r2.uniform(.030, .052) * (1 - .4 * u); put("gr0" if False else "bit", T3(r2.uniform(-.1, .45), y + r2.uniform(-.09, .09) + .22 * math.sin(w - j) * u, .06 + (.20 + .55 * r2.random()) * u) @ E(i * 20 + j * 50, 40 * j, 0) @ SC_(q / .04))
        cu = ss(i, 2, 44); return dict(a=dict(fr=V((.4, fr_, 0)), yb=V((.3, yb, .2)), c0=V((.44, -1, 0)), c1=V((.44, 1, 0)), cb=V((-1.1, -1, 0)), cc=V((-1.1, 1, 0))), cam=mixc(CC, CC1, cu))
    group("bit", lambda: nets("b", lambda p: np.linalg.norm(p, axis=-1) - .040 - .03 * (vn(p / .03) - .4), (-.07,) * 3, (.07,) * 3, "boot", .010)); [o.__setitem__("keep_", 1) for o in bpy.data.objects]
    return loop(n, build, CC, sun=(.80, .55, .95), amb=.24, pow=3.2)

# d) 거품 수염: 부풀어 오른 거품에 눈이 휘둥그레 → 씩. 뒤에서 친구가 거품 모자를 쓰고 쏙
CD, CD1 = ((4.9, -.50, 1.55), (0, .02, 1.30), 62), ((4.3, .30, 1.42), (0, .08, 1.32), 62)
def s_d(n=42):
    hall(((-.9, .60), (.9, .60)), beds=False); kit(); rn = random.Random(8); PL = [q for q in ((rn.uniform(.15, .80), rn.uniform(-.85, .85), rn.uniform(0, 1), rn.uniform(.75, 1.1)) for _ in range(150)) if q[2] < .55 + .45 * abs(q[1] + .05) + .25 * math.sin(q[1] * 5)]; fix()
    BD = [(.20, -.13, -.17, .62), (.23, -.05, -.22, .72), (.23, .05, -.22, .72), (.20, .13, -.17, .62), (.14, -.19, -.09, .46), (.14, .19, -.09, .46), (.20, 0, -.32, .66), (.262, -.055, -.105, .26), (.262, .055, -.105, .26)]; HT = [(0, 0, .20, .95), (.02, .09, .17, .7), (.02, -.09, .17, .7), (0, 0, .30, .62), (.05, .02, .38, .36)]
    def build(p, i):
        g = .45 + .55 * ease(p * 1.3); foam([(x, y, max(0, z * .98 * g - .10), s * (.35 + .65 * g)) for x, y, z, s in PL]); tn = ss(i, 20, 25); M = T3(-.15, -.20, .02 * math.sin(i * .5)); out = {}
        f = {**mixf("shock", "smug", tn), "mouth": None}; f = LK(f, .020 * math.sin(i * .35) * (1 - tn) + .020 * tn, -.02 * (1 - tn)); s = person("a", pose(head=(7 * (1 - tn), 6 * math.sin(i * .45), 8), hl=(.34, .36, 1.12 + .05 * math.sin(i * .6)), hr=(.34, -.36, 1.12 - .05 * math.sin(i * .6)), el=(.1, 1, -.4), er=(.1, -1, -.4), gl=(.2, 0, 1), gr=(.2, 0, 1)), CA_, (), M); face(s, nm="fa", **f)
        for k, (x, y, z, c) in enumerate(BD): put(f"fm{k % 3}", s["Mh"] @ Matrix.Translation(V((x, y, z)) * s["U"]) @ E(0, 62, 0) @ SC_(c * (.55 + .55 * g) * 1.0))
        up = ease((i - 22) / 7); up2 = up + .10 * math.sin(math.pi * min(1, max(0, (i - 22) / 7))); b = person("b", pose(head=(-3, 8 * math.sin(i * .55), -12), hl=(.24, .46, 1.55), hr=(.24, -.40, 1.05), el=(0, 1, -.2), er=(0, -1, -.4), gl=(0, 0, 1)), CC_, (), T3(-.45, .50, -1.0 + 1.06 * up2)); face(b, nm="fb", **LK(WOW, -.018))
        for k, (x, y, z, c) in enumerate(HT): put(f"fm{k % 3}", b["Mh"] @ Matrix.Translation(V((x, y, z)) * b["U"]) @ SC_(c * 1.15))
        return dict(a=WP(head=s["head"], hb=b["head"], top=V((.4, 0, .9 * g))), cam=mixc(CD, CD1, ss(i, 14, 32)))
    return loop(n, build, CD, sun=SUN, amb=.25, pow=3.2)

# e) 미끌미끌: 한 발로 쭈욱 → 친구가 양팔로 받아 준다(넘어지지 않는다)
CE, CE1 = ((8.7, .7, .95), (0, -.05, .98), 62), ((7.9, -.2, 1.05), (0, .12, .96), 62)
def s_e(n=46):
    hall(); kit(); foam([(-.3, -1.5, 1.2), (.2, -1.3, .9), (1.5, 1.1, 1.3), (1.9, .85, .9), (1.2, -1.15, .8)]); fix(); HT = 27
    def build(p, i):
        u = min(1, i / HT); y = -1.15 + 1.38 * (u ** 1.15); ct = ss(i, HT - 1, HT + 3); wb = math.sin(i * 1.15) * (1 - ct); M = T3(.15, y, .0) @ E(-15 * (1 - ct) * (1 + .3 * wb) + 12 * ct, 0, 6)
        k = pose(hl=(.10, .56, 1.38 + .42 * math.sin(i * 1.15)) if ct < .5 else (.24, .52, 1.30), hr=(.10, -.56, 1.38 - .42 * math.sin(i * 1.15)) if ct < .5 else (.10, -.42, 1.02), el=(0, 1, -.1), er=(0, -1, -.1), head=(0, -10 * wb, 8 * (1 - ct)), fl=(.24, .30 + .12 * wb, .52 + .10 * wb) if ct < .5 else (.0, .14, .09), fr=(0, -.06, .09), kl=(1, .5, 0), gl=(0, 1, .3), gr=(0, -1, .3)); a = person("a", k, CA_, (), M); face(a, nm="fa", **(FACES["shock"] if i < HT + 5 else JOY))
        sh = .07 * math.sin((i - HT) * 1.3) * max(0, 1 - (i - HT) / 12) * (i >= HT); MC = T3(-.05, .84 + sh, 0) @ E(-5 * ct, 0, -8); c = person("c", pose(head=(0, 5 * ct, -12), hl=(.28, .36 - .3 * ct, 1.34), hr=(.34, -.48, 1.25 + .04 * math.sin(i * .9)), el=(0, 1, -.3), er=(0, -1, -.2), gl=(1, 0, .2), gr=(.2, -1, .2), fl=(.10, .20, .09), fr=(.0, -.20, .09)), CC_, (), MC); face(c, nm="fc", **(LK(FACES["shock"], -.026, 0) if i < HT - 2 else LK(JOY, -.02)))
        mb = T3(-1.15, -.45, 0); h = stick("h", "mop", (-.75, -.60, 0), (-.95, -.66, 1.6), 0); b = hold("b", pose(head=(0, 0, 4 + 14 * u), el=(0, 1, -.5), er=(0, -1, -.5)), mb, CB_, h(.55), h(.8), LK(WOW, -.02 + .04 * u))
        return dict(a=WP(head=a["head"], hc=c["head"], ft=V((.15, y - .05, 0)), hug=V((.3, .5, 1.3))), cam=mixc(CE, CE1, ss(i, 6, 32)))
    return loop(n, build, CE, sun=SUN, amb=.24, pow=3.2)

# f) 바닥에 납작 엎드려 들여다본다: 왼쪽은 거울, 오른쪽은 흠집
CF, CF1 = ((4.3, -.25, .50), (0, -.02, .25), 62), ((3.9, .15, .40), (0, .04, .22), 62)
def s_f(n=46):
    hall(); kit(); foam([(-.8, -1.0, 1.2), (-1.0, -.7, .9)]); put("bkt", T3(-1.1, .95, 0)); fix()
    def build(p, i):
        m = ss(i, 16, 25); y = -.17 + .36 * m; tl = -13 * (1 - m) + 12 * m; f = mixf("smug", "sad", m) if m < .5 else {**mixf("smug", "sad", m)}; f = LK(f, -.016 + .036 * m, -.026); M = T3(-.20, y, -1.04 + .012 * math.sin(i * .5)) @ E(0, 0, 0); s = person("a", pose(head=(4, tl, 0)), CA_, (), M, cut=("legs", "boot0", "boot1", "top", "hand0", "hand1")); face(s, nm="fa", **f); hd = s["head"]
        nets("bk", lambda p: smin(ell(p, T3(-.62, y * .8, .17), (.42, .30, .19)), ell(p, T3(-1.05, y * .7, .15), (.34, .24, .16)), .12) - .016 * vn(p / .08), (-1.5, y * .8 - .45, -.0), (-.15, y * .8 + .45, .42), "mustard", .020)
        for k in (-1, 1): h = V((.10, y + k * .33 + .01 * math.sin(i * .8 + k), .055)); nets(f"hn{k}", lambda p, h=h: smin(ell(p, Matrix.Translation(h), (.10, .065, .05)), ell(p, Matrix.Translation(h + V((.0, -k * .06, .0))), (.045, .05, .04)), .03), h - V((.16,) * 3), h + V((.16,) * 3), "skind", .012); rod(f"ar{k}", h + V((-.05, 0, .01)), (-.50, y * .8 + k * .25, .17), .062, "mustard", .085, 12)
        for k, (xx, yy) in enumerate(((-1.25, -.62), (-1.35, .70))):                                       # 친구 둘도 나란히 엎드려 본다
            tk = (10 if k else -10) + 5 * math.sin(i * .45 + k); c = person(f"c{k}", pose(head=(3, tk, 0)), (CC_, CB_)[k], (), T3(xx, yy, -1.02 + .015 * math.sin(i * .6 + k)), cut=("legs", "boot0", "boot1", "top", "hand0", "hand1")); face(c, nm=f"fc{k}", **(LK(JOY, .0, -.02) if m < .5 else LK(FACES["shock"], .02 - .04 * k, -.02)))
            nets(f"bc{k}", lambda p: ell(p, T3(xx - .55, yy, .16), (.55, .30, .20)) - .016 * vn(p / .08), (xx - 1.15, yy - .4, 0), (xx + .05, yy + .4, .42), ("blue", "cream")[k], .022)
            for q in (-1, 1): h = V((xx + .28, yy + q * .32, .055)); nets(f"hc{k}{q}", lambda p, h=h: ell(p, Matrix.Translation(h), (.10, .075, .055)), h - V((.14,) * 3), h + V((.14,) * 3), "skind", .014); rod(f"ac{k}{q}", h + V((-.05, 0, .01)), (xx - .30, yy + q * .22, .17), .062, ("blue", "cream")[k], .085, 12)
        return dict(a=WP(head=hd, sc=V((.9, .30, 0)), ok=V((.9, -.30, 0))), cam=mixc(CF, CF1, ss(i, 10, 34)))
    return loop(n, build, CF, sun=SUN, amb=.27, pow=3.2)

# g) 물걸레 등장: 지그재그로 쓸면 거품이 사라지고 거울 바닥이 남는다
CG, CG1 = ((9.2, -1.9, 3.9), (.35, 0, .98), 62), ((9.5, .9, 3.0), (.50, 0, 1.00), 62)
def gpath(i): return -.9 + 1.55 * min(1, i / 40), .55 * math.sin(TAU * i / 15)
def s_g(n=46):
    hall(); kit(); put("bkt", T3(-.1, 1.15, 0)); rn = random.Random(12); FM = [(-.9 + 2.9 * (k % 9) / 8 + rn.uniform(-.13, .13), -.85 + 1.7 * (k // 9) / 6 + rn.uniform(-.12, .12), rn.uniform(.8, 1.3)) for k in range(63)]; fix()
    def build(p, i):
        x, y = gpath(i); vy = math.cos(TAU * i / 15); mx = x + .72; got = 0; pts = []
        for a, b, s in FM:
            d = mx - a
            if d > .10: got += 1
            else: pts.append((a + max(0, .12 + d) * .6, b + .10 * vy * max(0, 1 + d * 2), s * (1 + .5 * max(0, .25 + d))))
        foam(pts); rn2 = random.Random(2); foam([(mx + .14 + .10 * rn2.uniform(-1, 1), y + rn2.uniform(-.30, .30), s) for s in [rn2.uniform(.7, 1.1) * (.5 + .02 * got) for _ in range(9)]])
        h = stick("h", "mop", (mx, y, 0), (x + .02, y * .45, 1.62), 14 * vy); M = T3(x, y * .55, .02 * abs(vy)) @ E(-5 * vy, 0, 8 * math.sin(TAU * i / 15)); c = hold("c", pose(hip=(9, 0, 0), head=(-8, -5 * vy, 0), el=(-.1, 1, -.5), er=(-.1, -1, -.5), fl=(.18 * vy, .13, .09), fr=(-.18 * vy, -.13, .09)), M, CC_, h(.50), h(.78), WOW if (i // 8) % 2 else JOY)
        for k, yy in enumerate((-.85, .80)): j = abs(math.sin(i * .5 + k)); s = person(f"o{k}", pose(head=(0, 6 * math.sin(i * .5 + k), 0), hl=(.12, .40, 1.30 + .35 * j), hr=(.12, -.40, 1.30 + .35 * j), el=(0, 1, -.2), er=(0, -1, -.2), gl=(0, 0, 1), gr=(0, 0, 1)), (CA_, CB_)[k], (), T3(-1.45, yy, .07 * j)); face(s, nm=f"fo{k}", **JOY)
        return dict(a=WP(head=c["head"], mop=V((mx, y, 0))), cam=mixc(CG, CG1, ss(i, 4, 42)))
    return loop(n, build, CG, sun=SUN, amb=.24, pow=3.2)

# h) 거울 바닥 완성! 그 순간 해맑게 지나가는 친구
CH, CH1 = ((9.6, -.5, 2.45), (0, 0, .78), 62), ((8.2, .2, 2.15), (-.1, 0, .80), 62); WL = (.06, .03); PX = .95
def s_h(n=54):
    hall(); kit(); group("fp", lambda: [nets("s", lambda p: np.maximum(np.minimum(ell(p, T3(.05, 0, 0), (.105, .058, .02)), ell(p, T3(-.10, 0, 0), (.055, .046, .02))), -p[..., 2]), (-.2, -.08, -.005), (.2, .08, .03), "boot", .010)]); put("bkt", T3(-.8, 1.35, 0)); fix(); V_ = 3.9 / 40; Y0 = -2.35; T0 = 8
    def build(p, i):
        out = {}; y = Y0 + V_ * max(0, i - T0); sk = ss(i, 20, 24); ph = (y - Y0) / 1.0
        for k, yy in enumerate((-.72, 0, .72)):
            j = abs(math.sin(i * .55 + k * .5)) * (1 - sk); dr = ss(i, 38, 44); M = T3(-.45, yy, .07 * j); s = person(f"s{k}", pose(head=(0 + 5 * sk, 7 * math.sin(i * .5 + k) * (1 - sk) + 9 * dr * (k - 1), 0), hl=(.16 + .14 * sk, .44 - .18 * sk, 1.36 + .35 * j + .02 * math.sin(i * 1.9) * sk), hr=(.16 + .14 * sk, -.44 + .18 * sk, 1.36 + .35 * j), el=(0, 1, -.2), er=(0, -1, -.2), gl=(0, -.3 * sk, 1), gr=(0, .3 * sk, 1)), (CC_, CA_, CB_)[k], (), M); face(s, nm=f"fs{k}", **(JOY if sk < .5 else LK(FACES["shock"], max(-.03, min(.03, (y - yy) * .03)), -.022) if dr < .5 else LK(FACES[("sad", "tired", "sad")[k]], .0, -.024) if k != 1 else {**FACES["tired"], "mouth": "wob"})); out[f"h{k}"] = s["head"]
        for k in range(12):
            fy = Y0 + .35 + .36 * k
            if fy < y - .05 and not MIR: put("fp", T3(PX + (.10 if k % 2 else -.10), fy, .004) @ E(0, 0, 90) @ SC_(1.25))
        if i >= T0 - 1 and y < 2.3:
            M = T3(PX, y, .0) @ E(0, 0, 72); k = walk(ph, st=.30); k.update(hl=(.42, .22, 1.04), hr=(.42, -.22, 1.04), el=(-.3, 1, -.5), er=(-.3, -1, -.5), head=(-2, 5 * math.sin(TAU * ph), -50)); q = person("w", k, {**WR("red"), "boot": "boot"}, (), M); face(q, nm="fw", **{**JOY, "eL": (1.1, .30, .25, 0, 0, .030), "eR": (1.1, .30, .25, 0, 0, .030)}); BM = Matrix.Translation((q['hl'] + q['hr']) / 2 + M.to_3x3() @ V((.17, 0, .03))) @ M.to_3x3().to_4x4(); out["w"] = q["head"]
            rod("bk", BM @ V((0, 0, -.10)), BM @ V((0, 0, .12)), .20, "khaki", .27, 22); rod("bk2", BM @ V((0, 0, .11)), BM @ V((0, 0, .15)), .285, "wood", None, 22); [nets(f"ld{j}", lambda p, c=BM @ V((.10 * math.cos(j * 2.1), .12 * math.sin(j * 2.1), .17 + .03 * j)), j=j: np.linalg.norm((p - A_(*c)) / A_(1, 1, .7), axis=-1) - .125 - .03 * (vn(p / .06 + j) - .4), (BM.translation - V((.4, .4, .1))), (BM.translation + V((.4, .4, .5))), ("paper", "teal", "mustard", "paper")[j], .016) for j in range(4)]
        return dict(a=WP(**out, foot=V((PX, y, 0))), cam=mixc(CH, CH1, ss(i, 30, 46)))
    return loop(n, build, CH, sun=SUN, amb=.24, pow=3.2)

# i) 치약이냐 물걸레냐. 가운데 친구가 번갈아 본다. 끝에는 치약이 화면으로 쭉
CI, CI1 = ((8.5, .30, 1.65), (-.1, .14, 1.02), 62), ((7.8, -.10, 1.50), (-.1, .14, 1.02), 62)
def s_i(n=62):
    hall(); kit(); foam([(.75, -1.0, 1.4), (.95, -.72, 1.1), (.60, -1.25, 1.2), (1.15, -1.0, .8), (1.1, -.50, .6)]); fix()
    def build(p, i):
        f = math.sin(TAU * i / 26); tp = ss(i, n - 11, n - 4); a1, a2 = max(0, -f) * (1 - tp) + tp, max(0, f) * (1 - tp); w = math.sin(i * .8); out = {}
        MT = T3(.34, -.70, .36 + .05 * a1 * w) @ E(0, -66 + 52 * tp, 8) @ T3(-.10, 0, -.18) @ SC_(.50); nz = bar(MT, .35 * a1 * abs(w), 1.0, "tp"); d = (MT.to_3x3() @ V((1, 0, 0))).normalized(); g = a1 * (.5 + .5 * abs(w))
        P = [nz + d * (.55 * g + 1.5 * tp) * u + V((0, 0, -.55 * g * u * u)) + V((0, .05 * math.sin(u * 9 + i), 0)) * (1 - tp) for u in (j / 12 for j in range(13))]; g > .08 and paste(P, .052 + .05 * tp, "ps")
        M = T3(-.30, -.70, .03 * a1 * abs(w)) @ E(0, 0, 10); gl = MT @ V((.80, .36, .30)); gr = MT @ V((.62, -.38, .30)); s = hold("l", pose(head=(-5 * a1, 6 * w * a1, 4), el=(.1, 1, -.4), er=(.1, -1, -.4)), M, CA_, gl, gr, WOW if a1 > .5 else JOY); out["l"] = s["head"]
        sw = a2 * math.sin(i * .9); h = stick("h", "mop", (.62 + .12 * a2, .92 + .20 * sw, .0), (.14, 1.14 - .08 * sw, 1.60), 12 * sw); M = T3(-.20, .70, .03 * a2 * abs(w)) @ E(0, 0, -10); s = hold("r", pose(head=(-3 * a2, 6 * sw, -4), el=(.1, 1, -.4), er=(.1, -1, -.4)), M, CC_, h(.44), h(.64), WOW if a2 > .5 else JOY); out["r"] = s["head"]
        s = person("m", pose(head=(4, 5 * f, 42 * f * (1 - tp)), hl=(.30, .10, 1.34), hr=(.26, -.20, 1.02), el=(.1, 1, -.5), er=(.1, -1, -.4), gl=(0, -.3, 1), gr=(0, 1, .2)), CB_, (), T3(-.95, .04, .16)); face(s, nm="fm", **LK({**FACES["shock"], "mouth": "o"}, .024 * f)); out["m"] = s["head"]
        return dict(a=WP(**out, nz=nz), cam=mixc(CI, CI1, i / n))
    return loop(n, build, CI, sun=SUN, amb=.25, pow=3.2)

MIR = []
def mirror(f):
    """반사 샷: 바닥(fl…)과 발자국을 숨기고 카메라를 바닥 아래로 뒤집는다"""
    MIR.append(1); q = shot(f); an = q["anim"]; fl = lambda c: ((c[0][0], c[0][1], -c[0][2]), (c[1][0], c[1][1], -c[1][2]), c[2]); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith("fl")]
    def anim(i):
        o = an(i); o["cam"] = fl(o["cam"]); return o
    return dict(q, anim=anim, cam=fl(q["cam"]))
FN = dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i); SHOTS = {k: (lambda f=f: shot(f)) for k, f in FN.items()}; SHOTS.update({"r" + k: (lambda f=f: mirror(f)) for k, f in FN.items() if k != "c"})
if __name__ == "__main__": main(SHOTS)
