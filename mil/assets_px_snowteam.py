"""MD116 참여형 장면 3D: 눈 오는 막사 앞길을 함께 쓰는 셋(team 24장 반복: 왼쪽 넉가래·가운데 빗자루·오른쪽 삽), 치우고 돌아보니 또 쌓인 길(back 42장: 돌아봄 → 고개 푹 → 30~41 반복). 길의 눈은 2D에서 덮는다. 특정 부대 아님.
사용: MIL_GPU=OPTIX <bpy python> mil/assets_px_snowteam.py <샷> px3/MD116 [장 번호,…]"""
from assets_px_snow import *
import assets_px_snow as SN
F_ = E(0, 0, -90); HW = 1.75
def g2(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float); z = (fb(x * .6, y * .6, 4) - .5) * .28 + (fb(x * 3, y * 3, 7, 2) - .5) * .06; w = HW + .16 * (fb(y * 1.3, y * 0 + 3, 5) - .5); e = np.clip((np.abs(x) - w) / .35, 0, 1); return z * e + .26 * e - .03 * (1 - e)
def yard2():
    ground(g2, (-24, 24), (-6, 40), "snow", 420, 240); barracks(8.5, -8.5, 6.0); lamp(3.1, 4.6)
    for i, (x, y, h) in enumerate(((-6.4, 5.6, 4.6), (5.6, 6.0, 5.2), (8.4, 5.0, 4.2), (-9.8, 7.5, 5.4))): pine(x, y, .1, h, 400 + i, "grass", True)
    bx("road", T3(0, 2.0, -.05), (HW + .3, 6.6, .055), "asph", 0)
    for i in range(18): s = (-1, 1)[i % 2]; stone(s * (HW + .25 + .12 * (i % 3)), -1.6 + i * .5, .16, .20 + .05 * (i * 7 % 4), 40 + i, "snow", (1, 1.5, .8))
def line(T_, B): T_, B = V(T_), V(B); return T_, B, lambda u: T_.lerp(B, u)
def broom(a, b, nm="br"):
    """싸리비: 나무 자루 + 벌어진 잔가지 다발"""
    a, b = V(a), V(b); d = (b - a).normalized(); j = b - d * .40; rod(nm + "h", a, j + d * .05, .017, "wood"); s = d.cross(V((0, 1, .2))).normalized(); w = d.cross(s); rn = random.Random(4)
    for k in range(40): q = rn.uniform(-1, 1); r = rn.uniform(-.5, .5); rod(f"{nm}{k}", j + s * q * .035 + w * r * .03, b + s * q * .17 + w * r * .09 + d * rn.uniform(-.06, .02), .010, ("wood", "khaki", "mustard")[k % 3], .006, 5)
    for z in (.02, .09): rod(f"{nm}t{z}", j + d * z, j + d * (z + .022), .052 + z * .22, "red", verts=12)
def spade(a, b, nm="sp", load=False):
    """삽: 나무 자루 + 손잡이 + 오목한 쇠날"""
    a, b = V(a), V(b); d = (b - a).normalized(); s = d.cross(V((0, 0, 1))).normalized(); up = s.cross(d); j = b - d * .30; rod(nm + "h", a, j + d * .06, .018, "wood"); rod(nm + "g", a - s * .065, a + s * .065, .017, "wood"); vs, fs = [], []; n = 7
    for i in range(n + 1):
        u = i / n; w = .135 * (1 if u < .6 else math.sqrt(max(.0, 1 - ((u - .6) / .42) ** 2)))
        for k in range(5): v = (k - 2) / 2; vs.append(j + d * (.30 * u) + s * (w * v) + up * (.05 * v * v - .02))
    for i in range(n):
        for k in range(4): q = i * 5 + k; fs.append((q, q + 1, q + 6, q + 5))
    mesh(nm + "b", vs, fs, "steel"); mesh(nm + "c", [v - up * .008 for v in vs], [f[::-1] for f in fs], "steel")
    if load: c = np.array(j + d * .15 + up * .05); nets(nm + "sn", lambda p: np.linalg.norm(p - c, axis=-1) - .11 * (.7 + .6 * vn(p / .07)), tuple(c - .2), tuple(c + .2), "snow", .016)
def key(i, K_): ts = [k[0] for k in K_]; return [tuple(float(np.interp(i, ts, [k[m][j] for k in K_])) for j in range(3)) for m in (1, 2)]
W3 = [WINTER, {**WINTER, "hat": "cap"}, {**WINTER, "hat": "beanie", "hatc": "blanket"}]; X3 = (-.90, .0, .84)
def who(j, x, k, a, b, ua, ub, wd=None, y=0.):
    """손 둘이 자루 선(a→b) 위 ua(오른손)·ub(왼손) 자리를 잡는다"""
    M = T3(x, y, .0) @ F_; a, b = V(a), V(b); k = reach(k, M, hl=a.lerp(b, ub), hr=a.lerp(b, ua)); return person(f"p{j}", k, W3[j], ("belt", "scarf") if j != 1 else ("belt",), M=M, res=.011, puff=.10)
def bl(): return dict(hz=V((0, 90000, 1.05)))
CAM = ((.05, -6.1, 1.62), (.05, 0, 1.03), 44)
def s_team():
    yard2(); n = 24; SP = [(0, (0.84, -.16, .84), (0.88, -.92, .10)), (5, (0.84, -.26, .76), (0.86, -1.05, .05)), (9, (0.80, -.16, .76), (1.02, -.95, .50)), (13, (0.72, -.20, .84), (1.44, -.62, .86)), (16, (0.72, -.20, .84), (1.48, -.55, .80)), (24, (0.84, -.16, .84), (0.88, -.92, .10))]
    def b(f, i):
        c = math.cos(6.2832 * f); s = math.sin(6.2832 * f); yb = -1.06 - .13 * (.5 - .5 * c) * 2; x = X3[0]
        shovel(T3(x, yb, .0) @ F_ @ Matrix.Scale(.76, 4), "sv"); who(0, x, pose(hip=(10 - 5 * c, 0, 0), chest=(8 - 4 * c, 0, 8), head=(-14, 0, -4), fl=(.20, .13, .09), fr=(-.22, -.13, .09), tr=(16, 8), el=(-.3, 1, -.4), er=(-.8, -1, -.2)), (x, yb + .97, .775), (x, yb + .08, .12), .03, .32)
        nets("pile", lambda p: np.linalg.norm((p - np.array([x, yb - .27, .02])) / np.array([.42, .25, .15]), axis=-1) * .22 - .22 * (.72 + .55 * vn(p / .1 + i * .15)), (x - .7, yb - .6, -.1), (x + .7, yb + .2, .42), "snow", .020)
        a_, b_ = (.10 - .10 * s, -.20, 1.00), (-.06 + .40 * s, -.72, .05); broom(a_, b_); who(1, 0, pose(hip=(6, 0, 8 * s), chest=(8, 0, 12 * s), head=(0, 0, -8 * s), fl=(.10, .15, .09), fr=(-.06, -.15, .09), el=(-.3, 1, -.3), er=(-.3, -1, -.3)), a_, b_, .08, .34)
        for q in range(5): u = (f * 2 + q * .2) % 1; stone((.34 * s + .1 * q - .2) * 1.1, -.86 - .1 * (q % 2), .02 + .10 * math.sin(3.14 * u), .035, 200 + q, "snow")
        G, B = key(i, SP); spade(G, B, load=5 <= i < 13); low = 1 - min(1, abs(i - 5) / 8); who(2, X3[2], pose(hip=(6 + 8 * low, 0, 0), chest=(6 + 8 * low, 0, 0), head=(-8, 0, 6), fl=(.16, .14, .09), fr=(-.14, -.14, .09), el=(-.2, 1, -.5), er=(-.5, -1, -.2)), G, B, .04, .48)
        return dict(a=dict(hz=V((0, 90000, 1.05)), t0=V((X3[0], yb - .1, .15)), t1=V(b_), t2=V(B)))
    return loop(n, b, CAM)
def s_back():
    yard2(); n = 42
    def b(f, i):
        t = ease(i / 9) * (1 - ease((i - 17) / 7)); d = ease((i - 20) / 9); s = math.sin(6.2832 * (i % 12) / 12) if i >= 30 else 0; p = lambda y, k=1.: dict(head=(-4 + (26 + 1.5 * s) * d, 0, y * t), chest=(2 + (9 + s) * d, 0, y * .30 * t), hip=(1 + 3 * d, 0, y * .14 * t), fl=(.05, .14, .09), fr=(-.03, -.14, .09))
        shovel(T3(-.92, -.38, .0) @ F_ @ E(0, 49, 0) @ Matrix.Scale(.76, 4), "sv"); who(0, X3[0], pose(**p(50), el=(-.3, 1, -.2), er=(-.3, -1, -.2)), (-.92, -.36, .95), (-.92, -.38, .60), .0, .7)
        broom((.20, -.34, 1.16), (.22, -.40, .02)); who(1, 0, pose(**p(-52), el=(-.3, 1, -.2), er=(-.3, -1, -.3)), (.20, -.35, .88), (.21, -.37, .60), .0, .8)
        spade((.90, -.36, .98), (.88, -.44, .02)); who(2, X3[2], pose(**p(-48), el=(-.3, 1, -.2), er=(-.3, -1, -.2)), (.90, -.37, .88), (.89, -.40, .60), .0, .8)
        return dict(a=bl())
    return loop(n, b, CAM)
if __name__ == "__main__": main(dict(team=s_team, back=s_back))
