"""MD131 참여형 3D: 생활관 책상 위 젖은 전투화 셋(신문지·드라이기·그냥)과 '신문지 구겨 넣던 사람' 장면. 군화는 assets_px_boots, 생활관은 assets_px_ramen 그대로. 상표·부대 표시 없음.
샷: k(젖은 군화 셋이 철퍽 놓이고 신문지 뭉치가 쏙, 드라이기가 흔들흔들 42) l(신문지를 꾹꾹 밀어 넣는데 옆 드라이기 바람에 종이가 펑 날아간다 90)
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_dryfun.py k,l px3/MD131 [장번호]"""
from assets_px_ramen import *
from assets_px_boots import boot, KOR
import assets_px_doll as DL
WETB = dict(KOR, up="boot", facing="gun", counter="gun", toe="gun")
def wad(name, c, r, seed, rot=0.0):
    """구긴 신문지: 모난 주름 덩이 + 글줄"""
    c = np.array(tuple(c)); f = lambda p: np.linalg.norm(p - c, axis=-1) - r + .55 * r * np.abs(vn((p - c) / (r * .62) + seed) - .5) * 1.5 + .16 * r * vn((p - c) / (r * .22) + seed * 2)
    nets(name, f, c - r * 1.2, c + r * 1.2, "paper", r * .11)
    rn = random.Random(int(seed * 10) + 3)
    for j in range(6):
        a, b = rn.uniform(-2.6, -.5), rn.uniform(-.5, .8); n = np.array((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))); u = np.cross(n, (0, 0, 1.)); u /= np.linalg.norm(u) + 1e-9; q = c + n * r * .80; rod(f"{name}w{j}", V(q - u * r * .26), V(q + u * r * .26), r * .045, "asph", verts=5)
def news(x, y, z, a=0, w=.17, h=.13, n=""):
    """펼친 신문지 한 장(가짜 글줄)"""
    M = T3(x, y, z) @ E(0, 0, a); bx(f"nw{n}", M, (w, h, .002), "paper", 0); bx(f"nt{n}", M @ T3(-.02, h * .72, .003), (w * .70, h * .10, .001), "asph", 0)
    for c in (-1, 1):
        for j in range(5): bx(f"nl{n}{c}{j}", M @ T3(c * w * .48, h * (.40 - j * .26), .003), (w * .38, h * .035, .001), "wall", 0)
def dryer(M):
    """드라이기: 앞 +X가 바람 나오는 쪽, 손잡이 아래"""
    P = lambda x, y, z: M @ V((x, y, z)); rod("dyb", P(-.085, 0, 0), P(.06, 0, 0), .062, "red", .050, 20); rod("dyn", P(.06, 0, 0), P(.135, 0, 0), .044, "gun", .036, 18); rod("dyr", P(-.098, 0, 0), P(-.085, 0, 0), .050, "gun", .062, 20); rod("dyh", P(-.045, 0, -.03), P(-.070, 0, -.20), .030, "red", .026, 14); rod("dys", P(-.046, -.030, -.10), P(-.052, -.030, -.13), .010, "cream", verts=8); rod("dyq", P(.052, 0, 0), P(.064, 0, 0), .054, "cream", .054, 20); return P(.135, 0, 0)
def pool(name, x, y, z, r, seed): a = np.linspace(0, 2 * pi, 40, endpoint=False); R_ = r * (1 + .16 * np.sin(a * 3 + seed) + .09 * np.sin(a * 5 + seed * 2)); mesh(name, [(x + q * math.cos(b) * 1.25, y + q * math.sin(b) * .62, z) for q, b in zip(R_, a)], [tuple(range(40))], "water")
BK = .29; XB = (-.335, .0, .345); BY = DY + .12
def bmat(x, y, z, a=-58, k=BK): return T3(x, y, z) @ E(0, 0, a) @ Matrix.Scale(k, 4)
CK2 = ((.0, -3.35, 1.66), (.0, -.95, 1.05), 47)
def s_k(n=42):
    room(); desk(.95, props=False); g = []; HOP0, HOPD = .95, .40; news(-.36, DY - .20, DZ + .003, 8, .15, .10, "a")
    for j in range(3):
        with Grp() as q: boot(f"bt{j}", bmat(0, 0, 0), WETB, 1, res=.013)
        g.append(q)
    with Grp() as w1: wad("wd", (0, 0, 0), .070, 1.3)
    with Grp() as w2: wad("we", (0, 0, 0), .062, 2.9)
    with Grp() as dr: dryer(I4)
    def b(p, i):
        t = i / 12; pos = []; look = 0; hops = []
        for j, q in enumerate(g):
            hit = .17 + .15 * j; f = max(0, (hit - t) / .32); e = max(0, t - hit); sq = .13 * math.sin(pi * min(1, e / .2)) if t > hit else 0; h = .30 * f * f
            for m in range(6):
                a = t - (HOP0 + HOPD * (m * 3 + j))
                if 0 <= a < .30: h += .06 * math.sin(pi * a / .30); look = (-1, 0, 1)[j]
                elif .30 <= a < .42: sq = max(sq, .07 * math.sin(pi * (a - .30) / .12)); look = (-1, 0, 1)[j]
            hops.append(h); q.set(T3(XB[j], BY, DZ + h) @ E(0, 6 * f, 0) @ Matrix.Diagonal((1 + sq * .5, 1 + sq * .5, 1 - sq, 1))); pos.append(V((XB[j], BY, DZ + h))); pool(f"po{j}", XB[j] + .01, BY - .05, DZ + .004, .10 + .075 * ease(e / 1.6), j * 1.9) if t > hit else None
        top = lambda j, dz: V((XB[j] - .035, BY + .055, DZ + hops[j] + BK * .80 + dz)); u = ease((t - .42) / .22); w1.set(T3(*(top(0, .035) + V((-.10 * (1 - u), 0, .34 * (1 - u))))) @ E(0, 90 * (1 - u), 0)); w2.set(T3(-.16, BY - .20, DZ + .05) @ E(20, 0, 30)); sw = math.sin(t * 7.5); M = T3(XB[1] + .135, BY - .01, DZ + .375 + .012 * sw) @ E(0, 0, 180 - 8 * sw) @ E(0, 40 + 5 * sw, 0); dr.set(M @ Matrix.Scale(.86, 4)); nz = M @ V((.13, 0, 0)); hd = M @ V((-.05, 0, -.13))
        M1 = T3(0, -.26, .27) @ E(0, 0, -90); q = person('s', DL.reach(pose(**seat(chest=(5, 2 * math.sin(t * 4), 0), head=(3, 3 * look, 16 - 16 * (look + 1) + 3 * math.sin(t * 5)))), M1, hl=hd, hr=V((-.17, BY + .03, DZ + .16 + .03 * math.sin(t * 5))), size=.90), dict(hat='hair', top='uni', bot='uni', size=.90, anchor='feet'), (), M=M1)
        return dict(a=dict(p0=top(0, .1), p1=pos[1] + V((0, 0, .3)), p2=pos[2] + V((0, 0, .3)), b0=V((XB[0], DY - .3, DZ)), b1=V((XB[1], DY - .3, DZ)), b2=V((XB[2], DY - .3, DZ)), nz=nz, t1=top(1, 0), d0=V((XB[0] + .1, BY - .1, DZ + .1)), d2=V((XB[2], BY - .1, DZ + .12)), head=q["head"]))
    return loop(n, b, CK2, a=dict(hz=HZR), sun=SUNR, amb=.24)
CL2 = ((.07, -3.95, 1.74), (.07, -.80, 1.17), 47)
def s_l(n=90):
    """왼쪽 사람이 신문지를 꾹꾹 밀어 넣는다 → 옆 사람 드라이기가 돌아오며 종이가 펑 → 둘 다 바라보고, 다시 넣는다"""
    room(); desk(.95, props=False); news(-.66, DY - .20, DZ + .003, 12, .13, .10, "a"); news(.02, DY - .26, DZ + .003, -9, .13, .09, "b"); TP = 1.55; X1, X2 = -.28, .42
    with Grp() as b1: boot("b1", bmat(X1, BY - .06, DZ, -66, .33), WETB, 1, res=.013)
    with Grp() as b2: boot("b2", bmat(X2, BY - .06, DZ, -118, .33), WETB, -1, res=.013)
    W = []
    for j in range(4):
        with Grp() as q: wad(f"w{j}", (0, 0, 0), (.062, .055, .058, .050)[j], 1.1 + j * 1.7)
        W.append(q)
    with Grp() as dr: dryer(I4)
    top = V((X1 - .022, BY - .012, DZ + .33 * .80))
    def b(p, i):
        t = i / 12; aft = t - TP; push = abs(math.sin(t * 6.5)) * (t < TP) + abs(math.sin(t * 5.2)) * sg(t, 3.3, 3.7); sur = ease((t - TP) / .15) * (1 - ease((t - 3.1) / .4)); swg = ease((t - 1.05) / .45) * (1 - ease((t - 2.5) / .5))
        b1.set(T3(0, 0, -.004 * push)); b2.set(I4); hp = top + V((-.075, -.02, .115 - .05 * push)); hq = top + V((.085, -.03, .11 - .045 * push)); lift = .16 * sur; o = .05 * math.sin(pi * sg(t, TP, TP + .3))
        M1 = T3(-.30, -.38, .30 + o) @ E(0, 0, -90); ps = seat(chest=(9 + 3 * push - 10 * sur, 2 * math.sin(t * 3), 0), head=(0 + 3 * push - 10 * sur, 5 * math.sin(t * 2), 22 * ease((t - 1.9) / .25) * (1 - ease((t - 3.1) / .4)) + 2 * math.sin(t * 2.3))); q = person("s", DL.reach(pose(**ps), M1, hr=hp + V((-.06 * sur, 0, lift)), hl=hq + V((.05 * sur, 0, lift)), size=.88), dict(hat="hair", top="uni", bot="uni", size=.88, anchor="feet"), (), M=M1)
        a2 = t * 7; yaw = 180 - 9 * math.sin(a2) * (1 - swg); nzt = V((X2 + .15, BY - .05, DZ + .44)).lerp(V((X2 - .04, BY - .05, DZ + .41)), swg); MD = T3(*nzt) @ E(0, 0, yaw) @ E(0, 50 - 42 * swg + 4 * math.sin(a2), 0); dr.set(MD); hd = MD @ V((-.06, 0, -.12)); nod = ease((t - 2.0) / .3) * (1 - ease((t - 3.2) / .4))
        M2 = T3(.45, -.38, .29) @ E(0, 0, -90); ps2 = seat(chest=(6, 2 * math.sin(t * 2.6), 0), head=(4 - 6 * nod, 4 * math.sin(t * 2.2), (20 * (1 - swg) - 26 * max(swg, nod)) + 2 * math.sin(t * 3)), hr=(.30, -.34, .90)); f = person("f", DL.reach(pose(**ps2), M2, hl=hd, hr=V((X2 - .10, BY - .16, DZ + .22)) if nod < .01 else V((X2 - .10, BY - .18, DZ + .22 + .25 * nod)), size=.88), dict(hat="hair", hatc="rust", top="khaki", bot="uni", size=.88, anchor="feet"), (), M=M2)
        for j, w in enumerate(W):                                                        # 0·1 신발 속에서 날아감, 2·3 책상 위 대기
            if j < 2:
                if aft < 0: w.set(T3(*(top + V((.012 * (-1) ** j, .01 * j, .045 + .055 * j - .05 * push)))))
                else: vx, vz = (-1.15, 1.9) if j else (-.62, 2.35); s = aft; w.set(T3(top.x + vx * s * .55, top.y - .10 * s, top.z + .08 + vz * s - 2.1 * s * s) @ E(0, -400 * s, 90 * s)); w.show(top.z + vz * s - 2.1 * s * s > DZ - .5)
            elif j == 2: u = ease((t - 2.9) / .45); w.set(T3(*(V((-.70, BY - .16, DZ + .05)).lerp(top + V((0, 0, .06 - .05 * push)), u) + V((0, 0, .22 * math.sin(pi * u)))))) 
            else: w.set(T3(-.06, BY - .24, DZ + .045))
        pool("p1", X1 + .02, BY - .11, DZ + .004, .15, 1.2); pool("p2", X2, BY - .11, DZ + .004, .15, 3.3)
        return dict(a=dict(a=q["head"], b=f["head"], nz=MD @ V((.15, 0, 0)), t2=V((X2, BY - .03, DZ + .28)), top=top, paper=V((-.70, BY - .16, DZ + .05))))
    return loop(n, b, CL2, a=dict(hz=HZR), sun=SUNR, amb=.24)
sg = lambda t, a, b: max(0.0, min(1.0, (t - a) / (b - a)))
if __name__ == "__main__": main(dict(k=s_k, l=s_l))
