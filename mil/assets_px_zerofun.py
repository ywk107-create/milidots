"""MD135 참여형 3D: 사선에서 본 표적지 셋, 그리고 구멍 숭숭 난 표적지를 들고 걸어오다 고개를 떨구고 또 돌아가는 병사. 사격장은 assets_px_zero 그대로(개략, 특정 부대 시설 아님).
샷: f(뒤에서 본 사수와 표적 셋, 쏠 때마다 들썩 48) w(표적지 들고 걸어와 보고 고개 떨굼 → 돌아서 또 감, 옆에 앉은 동기가 쳐다봄 84)
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_zerofun.py f,w px3/MD135 [장번호]"""
from assets_px_zero import *
import assets_px_doll as DL
SHOT = (.10, .32, .54, .80, 1.02, 1.24, 1.70, 2.20, 2.80, 3.20)          # px_md135.py의 SHOT과 같게
sg = lambda t, a, b: max(0.0, min(1.0, (t - a) / (b - a)))
def bank(tx, n=46):
    rn = random.Random(5)
    for i in range(n): S.rock(tx + 1.9 + rn.uniform(-.4, .6), -8 + i * .36, rn.uniform(.45, .95), 200 + i, rn.uniform(-.1, .2), "bag")
    for i in range(30):
        x, y = tx + rn.uniform(4.5, 12), rn.uniform(-12, 12); h = rn.uniform(1.8, 3.4); rod(f"tr{i}", (x, y, 0), (x, y, h * .4), .10, "wood")
        for q in range(3): cyl(f"tl{i}{q}", (x, y, h * (.40 + q * .22)), h * (.30 - q * .07), h * .34, m("uni2" if q % 2 else "uni"), "Z", None, verts=9, r2=.03)
YB = (1.0, 0, -1.0)
def bold(k=2.6):
    """멀리서도 표적 눈금이 끊기지 않게 줄을 굵게"""
    for o in list(bpy.data.objects):
        if o.name.startswith("tg") and o.name[3:4] in "vh": o.matrix_world = o.matrix_world @ Matrix.Diagonal((1, k, 1, 1) if o.name[3:4] == "v" else (1, 1, k, 1))
def nape(q, U=DL.U0):
    """철모 아래 뒷머리(뒷모습이 맨살로 보이지 않게)"""
    M = q["Mh"]; c = np.array(tuple(M.translation)); nets("nph", lambda p: np.maximum(ell(p, M @ T3(.012 * U, 0, -.065 * U), (.246 * U, .252 * U, .196 * U)), np.maximum(loc(p, M)[..., 0] + .05 * U, -.185 * U - loc(p, M)[..., 2])), c - .42, c + .42, "hair", .012)
def s_f(n=48):
    S.terrain(flat=14, seed=21); tx = 4.2; tg = [target(tx, y, 1.0, f"tg{i}") for i, y in enumerate(YB)]; bold(); bank(tx); rn = random.Random(3)
    for i in range(40): tufts_(rn.uniform(-3.0, tx), rn.uniform(-3, 3), rn.uniform(.08, .18), 500 + i)
    for y in (-.80, .80): rod(f"st{y}", (-.1, y, 0), (-.1, y, .30), .03, "cream"); cyl(f"sc{y}", (-.1, y, .30), .04, .035, m("red"), "Z", None, verts=10)
    bx("mat", T3(-.55, 0, .012), (.95, .50, .012), "khaki", .006)
    def b(p, i):
        t = i / 12; k = max([0.0] + [math.exp(-9 * (t - s)) for s in SHOT if t >= s]); mz, sg_, r = shooter(T3(-.55 - .07 * k, 0, .02 * k) @ E(0, -3.5 * k, 1.5 * math.sin(t * 2)))
        return dict(a=dict(muz=mz, top=r["top"], **{f"c{j}": q for j, q in enumerate(tg)}, **{f"u{j}": q + V((0, -.24, 0)) for j, q in enumerate(tg)}, **{f"d{j}": q + V((0, 0, -.24)) for j, q in enumerate(tg)}))
    return loop(n, b, ((-4.9, -.12, 2.15), (0, -.12, 1.17), 46), a=dict(hz=V((90000, 0, 2.15))), sun=(-.35, -.75, .7))
HO = ((-.30, .27), (.24, .31), (.05, -.33), (-.25, -.12), (.33, -.05), (-.05, .14), (.20, -.26), (-.36, -.34), (.12, .05))
def sheet(M, k=.56):
    """손에 든 표적지(M: +X가 보이는 면)"""
    bx("sh", M, (.006, .46 * k, .46 * k), "cream", .003); bx("shc", M @ T3(.008, 0, 0), (.003, .09 * k, .09 * k), "eye", 0)
    for q in (-3, -2, -1, 1, 2, 3): bx(f"shv{q}", M @ T3(.007, q * .12 * k, 0), (.001, .008 * k, .40 * k), "web", 0); bx(f"shh{q}", M @ T3(.007, 0, q * .12 * k), (.001, .40 * k, .008 * k), "web", 0)
    for j, (y, z) in enumerate(HO): o = cyl(f"ho{j}", (0, 0, 0), .030 * k, .004, m("red"), "X", None, verts=12); o.matrix_world = M @ T3(.011, y * k, z * k) @ o.matrix_world
def s_w(n=84):
    """카메라 쪽(+X)으로 걸어오며 표적지를 들고 → 멈춰 본다 → 고개 떨굼 → 돌아서 멀어진다"""
    S.terrain(flat=14, seed=21); tg = [target(-6.2, y, .9, f"tg{i}") for i, y in enumerate((-1.9, .2, 2.3))]; bold(2)
    for o in [o for o in bpy.data.objects if o.name.startswith("tg")]: o.matrix_world = T3(-6.2, 0, 0) @ E(0, 0, 180) @ T3(6.2, 0, 0) @ o.matrix_world
    rn = random.Random(5)
    for i in range(50): S.rock(-8.3 + rn.uniform(-.5, .5), -9 + i * .36, rn.uniform(.45, .95), 200 + i, rn.uniform(-.1, .2), "bag")
    for i in range(34):
        x, y = -rn.uniform(10.5, 18), rn.uniform(-10, 10); h = rn.uniform(1.8, 3.4); rod(f"tr{i}", (x, y, 0), (x, y, h * .4), .10, "wood")
        for q in range(3): cyl(f"tl{i}{q}", (x, y, h * (.40 + q * .22)), h * (.30 - q * .07), h * .34, m("uni2" if q % 2 else "uni"), "Z", None, verts=9, r2=.03)
    for i in range(50): tufts_(rn.uniform(-6, 1.6), rn.uniform(-3.5, 3.5), rn.uniform(.08, .18), 500 + i)
    bx("crt", T3(-1.0, 1.06, .15), (.20, .24, .15), "wood", .012)
    def b(p, i):
        t = i / 12; A1, A2, TN = 1.35, 2.75, .50
        if t < A1: x, yaw, f, mv = -2.3 + 2.3 * sg(t, 0, A1), 0, t / .62, 1
        elif t < A2: x, yaw, f, mv = 0, 0, A1 / .62, 0
        elif t < A2 + TN: x, yaw, f, mv = 0, 180 * ease((t - A2) / TN), t / .5, .5
        else: x, yaw, f, mv = -.72 * (t - A2 - TN), 180, t / .78, 1
        dn = ease((t - 1.85) / .35); M = T3(x, -.16, 0) @ E(0, 0, yaw); k = walk(f, st=.30 if yaw < 90 else .24, hands=False) if mv else pose()
        k["head"] = (4 + 26 * dn, 7 * math.sin(t * 9) * (1 - ease((t - 1.8) / .2)) * (t > 1.4), 0); k["chest"] = (k["chest"][0] + 9 * dn, k["chest"][1], k["chest"][2])
        lo = ease((t - 1.9) / .4); P = M @ T3(.27, 0, .58 - .13 * lo) @ E(0, -12 - 10 * lo + 3 * math.sin(t * 8) * mv, 0); hl, hr = P @ V((-.02, .25, -.05)), P @ V((-.02, -.25, -.05)); q = person("s", DL.reach(k, M, hl=hl, hr=hr), dict(hat="helm", hatc="helm"), ("belt",), M=M); sheet(P); nape(q)
        px_, py_ = q["head"].x, q["head"].y; M2 = T3(-1.0, 1.06, .0) @ E(0, 0, -38); a = math.degrees(math.atan2(py_ - 1.06, px_ + 1.0)) + 38; a = max(-70, min(70, (a + 180) % 360 - 180))
        r = person("f", pose(pel=(0, 0, .40), hip=(-4, 0, 0), chest=(8 + 1.5 * math.sin(t * 2.4), 0, 0), head=(0, 4 * math.sin(t * 2.1), a), fl=(.34, .15, .09), fr=(.34, -.15, .09), hl=(.30, .15, .56), hr=(.30, -.15, .56), el=(0, 1, 0), er=(0, -1, 0)), dict(hat="helm", hatc="helm", anchor="pel"), ("belt",), M=M2)
        return dict(a=dict(head=q["head"], pap=P @ V((0, 0, 0)), pal=r["head"], foot=V((x, -.16, 0))))
    return loop(n, b, ((4.3, .30, 1.35), (0, .30, .78), 50), a=dict(hz=V((-90000, .3, 1.35))), sun=(.75, .55, .7))
if __name__ == "__main__": main(dict(f=s_f, w=s_w))
