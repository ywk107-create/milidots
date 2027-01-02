"""MD177 택시 타고 전쟁터에 갔다고? 3D(1914년 파리 택시와 시골길의 개략. 국기·휘장·번호판·차 회사 표지·무기·다친 모습은 그리지 않는다). 앞=+X(카메라 쪽), 화면 오른쪽=+Y.
샷: a 병사들이 삐져나온 택시(밤길) / b 돌아가는 미터기 / c 손들어 택시를 세우는 경찰(낮) / d 광장에 모인 택시들(밤) / e 한 대에 꾸역꾸역 / f 밤길의 불빛 행렬 / g 거대한 기차 옆 작은 택시 / h 끝없는 영수증 / i 동전 100개 가운데 27개 / j 미터기에 손을 얹은 기사
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_marne.py <샷,…> px3/MD177 [장 번호,…]"""
from assets_px_habit import *
import assets_px_habit as HB
DRV = dict(top="khaki", bot="gun", boot="boot", hat="cap", hatc="boot", cargo=False, face="none"); SLD = dict(top="blue", bot="red", boot="boot", hat="hair", nape=-.12, cargo=False, face="none"); COP = dict(top="denim", bot="gun", boot="boot", hat="hair", nape=-.16, hand="cream", cargo=False, face="none")
NITE = dict(sun=(.95, .42, .46), amb=.34, pow=3.1); DUSK = dict(sun=(.85, .70, .40), amb=.32, pow=3.3)
# ---------------- 모자 ----------------
def hats_():
    def kp(a, b):
        rod("b", (-.005, 0, .050), (-.008, 0, .155), .264, a, .256, 30); rod("c", (-.008, 0, .150), (-.022, 0, .285), .250, b, .222, 30); rod("t", (-.022, 0, .283), (-.022, 0, .295), .222, b, .205, 30); nets("v", lambda p: np.maximum(np.abs(p[..., 2] - .062 + .8 * np.clip(p[..., 0] - .18, 0, 1)) - .012, ell(p, T3(.16, 0, .06), (.22, .19, .2))), (.0, -.22, -.12), (.42, .22, .12), "gun", .009); tube("s", [(.262 * math.cos(x), .262 * math.sin(x), .066) for x in (-1.1 + 2.2 * k / 14 for k in range(15))], [.009] * 15, "mustard", 6)
    group("kepi", lambda: kp("blue", "red")); group("kepb", lambda: kp("denim", "denim"))
    def ms(): [nets(f"m{s}", lambda p, s=s: smin(ell(p, T3(.222, s * .034, -.108) @ E(s * 16, 0, 0), (.030, .044, .020)), ell(p, T3(.205, s * .082, -.100) @ E(-s * 28, 0, 0), (.022, .034, .012)), .02), (.14, -.15, -.16), (.28, .15, -.04), "hair", .006) for s in (1, -1)]
    group("must", ms)
def sold(nm, k, M, f="shock", cut=BUST, kep="kepi", tilt=-6, **kw):
    q = person(nm, k, SLD, (), M, cut=cut); S_ = q["Mh"] @ SC_(q["U"]); put(kep, S_ @ E(0, tilt, 0)); face(q, nm="f" + nm, **({**(FACES[f] if isinstance(f, str) else f), **kw})); return q
def driver(nm, k, M, f="tired", cut=BUST, **kw):
    q = person(nm, k, DRV, (), M, cut=cut); put("must", q["Mh"] @ SC_(q["U"])); face(q, nm="f" + nm, **({**(FACES[f] if isinstance(f, str) else f), **kw})); return q
# ---------------- 택시(길이 약 3.7, 너비 1.6, 높이 2.3. 바닥 z 0, 앞 +X, 운전대는 오른쪽=화면 왼쪽) ----------------
def wheel():
    c = lambda r, n=30: [(r * math.cos(a), 0, r * math.sin(a)) for a in (TAU * k / n for k in range(n + 1))]
    def tor(nm, r, w, col, n=30, m_=9): vs = [((r + w * math.cos(b)) * math.cos(a), w * math.sin(b), (r + w * math.cos(b)) * math.sin(a)) for a in (TAU * k / n for k in range(n)) for b in (TAU * j / m_ for j in range(m_))]; mesh(nm, vs, [(k * m_ + j, k * m_ + (j + 1) % m_, ((k + 1) % n) * m_ + (j + 1) % m_, ((k + 1) % n) * m_ + j) for k in range(n) for j in range(m_)], col, True)
    tor("ty", .370, .056, "asph"); tor("rm", .305, .026, "mustard"); [rod(f"s{k}", (0, 0, 0), (.30 * math.cos(a), 0, .30 * math.sin(a)), .022, "mustard", .016, 7) for k, a in enumerate(TAU * q / 10 for q in range(10))]; rod("hb", (0, -.07, 0), (0, .07, 0), .070, "mustard", None, 14); rod("hc", (0, -.09, 0), (0, .09, 0), .036, "steel", None, 10)
AX = (1.15, -1.12); WY = .70
def fender(nm, x, s):
    """바퀴 위 검은 흙받기"""
    vs = []; n = 16; A0, A1 = 8, 172
    for k in range(n + 1): a = R(A0 + (A1 - A0) * k / n); r = .515 + .03 * math.sin(a); vs += [(x + r * math.cos(a), s * y, .42 + r * math.sin(a) + dz) for y, dz in ((.56, 0), (.72, .02), (.88, -.01))]
    fs = [(3 * k + j, 3 * k + j + 1, 3 * k + j + 4, 3 * k + j + 3) for k in range(n) for j in (0, 1)]; mesh(nm, vs, fs + [f[::-1] for f in fs], "gun", True); tube(nm + "e", [vs[3 * k + 2] for k in range(n + 1)], [.020] * (n + 1), "gun", 7)
def body():
    bx("fr", T3(.02, 0, .52), (1.66, .36, .055), "asph", .01); [rod(f"ax{x}", (x, -WY, .42), (x, WY, .42), .035, "gun", None, 8) for x in AX]
    for s in (1, -1):
        [fender(f"fd{s}{j}", x, s) for j, x in enumerate(AX)]; bx(f"rb{s}", T3(.02, s * .72, .44), (.66, .16, .022), "gun", .006); [bx(f"rr{s}{k}", T3(-.5 + .2 * k, s * .72, .466), (.035, .14, .006), "steel", 0) for k in range(6)]; [tube(f"sp{s}{j}", [(x - .36, s * .48, .52), (x, s * .48, .40), (x + .36, s * .48, .52)], [.020, .034, .020], "steel", 7) for j, x in enumerate(AX)]
    nets("hd", lambda p: np.maximum(rbox(p, T3(1.16, 0, .86), (.50, .36, .40), .10), (p[..., 2] - 1.24 + .86 * np.maximum(p[..., 0] - .74, 0) ** 2) * .72), (.6, -.42, .4), (1.72, .42, 1.3), "red", .018)
    for s in (1, -1): [bx(f"lv{s}{k}", T3(.86 + .11 * k, s * .363, .84 - .02 * k), (.020, .008, .13 - .012 * k), "gun", .003) for k in range(6)]
    tube("hr", [(.735, -.37, .55), (.735, -.37, 1.10), (.735, -.27, 1.24), (.735, 0, 1.262), (.735, .27, 1.24), (.735, .37, 1.10), (.735, .37, .55)], [.026] * 7, "mustard", 8); bx("hs", T3(1.18, 0, 1.085) @ E(0, 20, 0), (.42, .014, .012), "mustard", .004)
    rod("ck", (1.62, 0, .56), (1.84, 0, .56), .020, "steel", None, 8); rod("ck1", (1.84, 0, .56), (1.84, .13, .47), .018, "steel", None, 8); rod("ck2", (1.84, .13, .47), (1.94, .13, .47), .020, "wood", None, 8); bx("fb", T3(1.66, 0, .55), (.03, .40, .05), "gun", .01)
    bx("da", T3(.68, 0, 1.02), (.035, .56, .30), "red", .02); bx("dt", T3(.68, 0, 1.33), (.045, .58, .022), "mustard", .006); bx("ff", T3(.32, 0, .61), (.38, .58, .03), "wood", .004)
    nets("st", lambda p: rbox(p, T3(.10, 0, .84), (.22, .58, .16), .07) - .006 * np.sin(p[..., 1] * 34), (-.2, -.68, .6), (.4, .68, 1.1), "boot", .018); nets("sb", lambda p: rbox(p, T3(-.05, 0, 1.14), (.06, .60, .24), .05) - .006 * np.sin(p[..., 1] * 34), (-.18, -.7, .85), (.08, .7, 1.45), "boot", .018)
    for s in (1, -1):
        bx(f"cs{s}", T3(-.74, s * .70, .93), (.63, .032, .37), "red", .02); bx(f"ct{s}", T3(-.74, s * .715, 1.305), (.64, .034, .022), "mustard", .006); bx(f"cl{s}", T3(-.74, s * .738, .70), (.60, .006, .012), "mustard", 0); [bx(f"cd{s}{k}", T3(x, s * .738, .98), (.010, .006, .28), "gun", 0) for k, x in enumerate((-.42, -1.06))]; rod(f"cn{s}", (-.52, s * .745, 1.14), (-.64, s * .745, 1.14), .016, "mustard", None, 7)
        [rod(f"pp{s}{k}", (x, s * .70, 1.30), (x, s * .70, 2.16), .030, "gun", None, 9) for k, x in enumerate((-.11, -.73, -1.36))]; rod(f"fp{s}", (.66, s * .60, 1.32), (.60, s * .62, 2.16), .022, "mustard", None, 8)
        y = s * .66; rod(f"la{s}", (.74, y, 1.08), (.74, y, 1.16), .030, "mustard", .050, 10); rod(f"lb{s}", (.74, y, 1.16), (.74, y, 1.34), .066, "winl", .070, 12); rod(f"lc{s}", (.74, y, 1.34), (.74, y, 1.40), .082, "mustard", .034, 12); rod(f"ld{s}", (.74, y, 1.40), (.74, y, 1.43), .022, "mustard", None, 8); [rod(f"le{s}{k}", (.74 + .068 * math.cos(a), y + .068 * math.sin(a), 1.15), (.74 + .070 * math.cos(a), y + .070 * math.sin(a), 1.35), .009, "mustard", None, 5) for k, a in enumerate((.8, 2.4, 3.9, 5.5))]
    bx("cb", T3(-1.36, 0, 1.0), (.032, .70, .44), "red", .02); bx("cf", T3(-.11, 0, .95), (.028, .69, .35), "red", .01); bx("fl", T3(-.74, 0, .60), (.62, .68, .025), "wood", 0); nets("rs", lambda p: rbox(p, T3(-1.14, 0, .88), (.20, .62, .16), .07), (-1.4, -.7, .65), (-.88, .7, 1.1), "boot", .022); bx("ub", T3(-1.37, 0, 1.78), (.026, .70, .38), "gun", .01)
    nets("rf", lambda p: np.maximum(np.abs(p[..., 2] - 2.235 + .10 * p[..., 1] ** 2 + .020 * np.cos(p[..., 0] * 9.5)) - .045, rbox(p, T3(-.37, 0, 2.2), (1.07, .80, .4), .12)), (-1.5, -.86, 2.05), (.76, .86, 2.34), "boot", .020); tube("re", [(.70, y, 2.215 - .10 * y * y) for y in np.linspace(-.78, .78, 13)], [.030] * 13, "gun", 8); [tube(f"rg{s}", [(x, s * .80, 2.165) for x in np.linspace(-1.42, .68, 8)], [.028] * 8, "gun", 8) for s in (1, -1)]
    tube("sw", [(.40 - .10 * math.sin(a), -.30 + .17 * math.cos(a), 1.30 + .15 * math.sin(a)) for a in (TAU * k / 22 for k in range(23))], [.018] * 23, "wood", 8); rod("sc", (.66, -.30, 1.00), (.40, -.30, 1.30), .020, "mustard", None, 8)
def meter():
    """택시미터: 원점=가운데, 앞 +X, 너비 .34. 숫자통·깃발은 따로"""
    for nm, y, z, h, w in (("t", 0, .135, .17, .035), ("b", 0, -.095, .17, .075), ("l", -.152, .035, .020, .07), ("r", .152, .035, .020, .07), ("m0", -.052, .035, .008, .07), ("m1", .052, .035, .008, .07)): bx("c" + nm, T3(.085, y, z), (.020, h, w), "mustard", .006)
    bx("bk", T3(-.03, 0, -.02), (.095, .165, .18), "gun", .012); tube("rim", [(.108, .165 * sx, .165 * sz) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], [.012] * 5, "copper", 6); rod("kn", (.10, .10, -.11), (.13, .10, -.11), .024, "steel", None, 12); rod("kn2", (.10, -.02, -.11), (.118, -.02, -.11), .045, "cream", None, 18); rod("kn3", (.118, -.02, -.11), (.124, -.02, -.085), .007, "gun", None, 5); [rod(f"sc{a}{b}", (.10, a * .145, b * .148), (.113, a * .145, b * .148), .012, "steel", None, 8) for a in (1, -1) for b in (1, -1)]
def drum():
    rod("d", (0, -.040, 0), (0, .040, 0), .082, "mayo", None, 30)
    for k in range(10): txt(f"n{k}", str(k), E(0, -36 * k, 0) @ T3(.0835, 0, 0) @ M_TX, .085, "gun")
def flag(): rod("r", (0, 0, 0), (0, 0, .15), .013, "steel", None, 8); bx("f", T3(0, 0, .195), (.012, .075, .045), "red", .012); tube("fe", [(.014, sx * .060, .195 + sz * .031) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], [.006] * 5, "cream", 5); rod("j", (-.02, 0, 0), (.02, 0, 0), .026, "mustard", None, 12)
M_TX = Matrix(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
def txt(nm, s, M, size, c):
    cu = bpy.data.curves.new(nm, "FONT"); cu.body = s; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.extrude = .002; cu.offset = .0035; o = bpy.data.objects.new(nm, cu); bpy.context.collection.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o, do_unlink=True); q = add(nm, me, c); q.matrix_world = M; return q
def put_meter(M, val, fl=0.0):
    """val=올라가는 값(소수면 숫자통이 도는 중), fl=깃발 각도(0 위, 90 옆)"""
    put("mtr", M)
    for j, d in enumerate((100, 10, 1)):
        v = val / d; f = v % 1; lo = val % d / d; w = math.floor(v) + (max(0, (lo - .9) * 10) if d > 1 else f); put("drum", M @ T3(.015, -.102 + .102 * j, .035) @ E(0, 36 * w, 0))
    put("flag", M @ T3(.02, .0, .18) @ E(fl, 0, 0))
def taxi_kit(): group("wh", wheel); group("tx", body); group("mtr", meter); group("drum", drum); group("flag", flag); hats_()
def taxi(M, roll=0.0, sink=0.0, splay=0.0, val=12.0, fl=90, pitch=0.0):
    """M=땅 위 자리. roll=바퀴 돈 각도, sink=내려앉은 깊이. 차체 행렬을 돌려준다"""
    for x in AX:
        for s in (1, -1): put("wh", M @ T3(x, s * (WY + .02), .42) @ E(s * splay, 0, 0) @ E(0, roll, 0))
    B = M @ T3(0, 0, -sink) @ E(0, pitch, 0); put("tx", B); put_meter(B @ T3(.60, .40, 1.50) @ SC_(.62), val, fl); return B
LAMPS = lambda B: dict(l0=B @ V((.80, -.66, 1.26)), l1=B @ V((.80, .66, 1.26)))
SITD = dict(pel=(0, 0, .60), fl=(.46, .12, .16), fr=(.46, -.12, .16), kl=(1, .2, .6), kr=(1, -.2, .6))
def drive(nm, B, f, head=(0, 0, 0), jig=0.0, **kw):
    M = B @ T3(.06, -.30, .40); k = reach(pose(**SITD, head=head, el=(-.2, 1, -.5), er=(-.2, -1, -.5), gl=(1, 0, 0), gr=(1, 0, 0)), M, hl=B @ V((.38, -.14, 1.34 + jig)), hr=B @ V((.38, -.47, 1.30 - jig))); q = person(nm, k, {**DRV, "anchor": "pel"}, (), M, cut=BUST); put("must", q["Mh"] @ SC_(q["U"])); face(q, nm="f" + nm, **{**(FACES[f] if isinstance(f, str) else f), **kw}); return q
def lean(nm, B, s, x, f, out=.0, z=.40, yaw=24, head=(0, 0, 0), wave=None, **kw):
    """옆 창으로 몸을 내민 병사. s=+1 화면 오른쪽(차의 왼쪽)"""
    M = B @ T3(x, s * (.58 + out), z) @ E(-s * 15, 0, s * yaw); k = pose(head=head, el=(.1, 1, -.4), er=(.1, -1, -.4), gl=(.4, 0, -1), gr=(.4, 0, -1)); H_ = {1: V((x + .22, s * .76, 1.36)), -1: V((x - .18, s * .76, 1.36))}; hl, hr = (B @ H_[1], B @ H_[-1]) if s > 0 else (B @ H_[-1], B @ H_[1])
    if wave is not None: (hl, hr) = (M @ V((.10, .50, 1.42 + wave)), hr) if s > 0 else (hl, M @ V((.10, -.50, 1.42 + wave)))
    return sold(nm, reach(k, M, hl=hl, hr=hr), M, f, **kw)
def tiny():
    """멀리 보이는 택시(부품을 줄인 것)"""
    bx("h", T3(1.16, 0, .82), (.48, .36, .30), "red", .06); bx("c", T3(-.72, 0, .92), (.66, .70, .40), "red", .04); bx("g", T3(-.72, 0, 1.68), (.60, .62, .40), "boot", 0); bx("r", T3(-.36, 0, 2.20), (1.06, .80, .07), "gun", .03); bx("f", T3(0, 0, .48), (1.6, .84, .05), "gun", .02); [rod(f"w{x}{s}", (x, s * .64, .42), (x, s * .80, .42), .42, "mustard", None, 14) for x in AX for s in (1, -1)]; [rod(f"t{x}{s}", (x, s * .66, .42), (x, s * .76, .42), .47, "asph", None, 14) for x in AX for s in (1, -1)]; [rod(f"l{s}", (.78, s * .62, 1.10), (.78, s * .62, 1.40), .12, "winl", None, 8) for s in (1, -1)]; [rod(f"p{s}", (.62, s * .6, 1.1), (.62, s * .6, 2.2), .05, "mustard", None, 5) for s in (1, -1)]; nets("d", lambda p: np.linalg.norm(p - A_(.1, -.28, 1.66), axis=-1) - .30, (-.3, -.7, 1.3), (.5, .1, 2.05), "skind", .05)
# ---------------- 배경 ----------------
def poplar(): rod("t", (0, 0, 0), (0, 0, 1.3), .11, "wood", .07, 8); nets("l", lambda p: ell(p, T3(0, 0, 3.1), (.62, .62, 2.25)) - .30 * (vn(p / A_(.22, .22, .30)) - .5) - .12 * (vn(p / .10) - .5), (-.9, -.9, .7), (.9, .9, 5.6), "nlf2", .045)
def roadside(x0=-46, x1=18, seed=4):
    """밤 시골길: 바퀴 자국 난 흙길·풀·포플러"""
    h = lambda X, Y: .05 * (LD.fb(X * .9, Y * .9, 5) - .5) * 2 - .055 * (np.exp(-((np.abs(Y) - .70) / .16) ** 2)) + np.clip((np.abs(Y) - 1.7) / 1.2, 0, 1) * (.10 + .9 * LD.fb(X * .22, Y * .22, 9) ** 2) + np.clip((np.abs(Y) - 7) / 16, 0, 1) * 3.2 * LD.fb(X * .1, Y * .1, 3)
    LD.ground(h, (x0, x1), (-20, 20), (lambda X, Y: np.where(np.abs(Y) > 1.55 + .5 * (LD.fb(X * 1.3, Y * 1.3, 6) - .5), 1, np.where(np.abs(np.abs(Y) - .70) < .17, 2, 0)).astype(int), ["khaki", "nlf2", "soil"]), 420, 220, cx=2, cy=0); rn = random.Random(seed); P_ = [(rn.uniform(-24, x1), s * rn.uniform(1.7, 4.4)) for _ in range(900) for s in (1, -1)]
    for c in ("nlf2", "nlf"): LD.tufts("g" + c, [(x, y, float(h(A_(x), A_(y))[0])) for x, y in P_[c == "nlf"::2]], .26, c, 7, seed, (.1, .0), .016)
    [LD.stone(rn.uniform(-20, x1), s * rn.uniform(1.3, 1.8), .02, rn.uniform(.05, .13), 30 + k) for k, s in enumerate((1, -1) * 12)]
def street(far=True, sides=(1, -1)):
    """1914년 파리 거리의 개략(특정 거리 아님): 돌길·인도·5층 건물·검은 지붕·가로등"""
    LD.ground(lambda X, Y: .010 * (np.sin(X * 16) * np.sin(Y * 16 + np.floor(X * 2.55) * 1.6)) - .05 * (np.abs(Y) / 3) ** 2, (-40, 12), (-3.0, 3.0), (lambda X, Y: (S.noise2(np.floor(X * 2.6) + 40, np.floor(Y * 2.6) + 40, 4) > .52).astype(int), ["wall", "paper"]), 560, 160, cx=2); [bx(f"sw{s}", T3(-14, s * 3.5, .02), (26, .62, .09), "paper", .02) for s in sides]
    B = {}
    def q(c, *b): B.setdefault(c, []).append(b)
    for s in sides:
        for k in range(8):
            x = 5.5 - 4.2 * k; c = ("cream", "paper")[(k + (s > 0)) % 2]; H_ = 7.2 + .5 * ((k * 3 + (s > 0)) % 3); bx(f"b{s}{k}", T3(x, s * 5.2, H_ / 2), (2.06, 1.15, H_ / 2), c, .02); bx(f"m{s}{k}", T3(x, s * 5.35, H_ + .75) @ E(s * 14, 0, 0), (2.06, 1.0, .80), "gun", .05); [bx(f"ch{s}{k}{j}", T3(x - 1.5 + 2.8 * j, s * 5.4, H_ + 1.9), (.28, .35, .5), "rust", .03) for j in (0, 1)]
            for f in range(4):
                z = 1.15 + 1.78 * f; q("wall", x, s * 4.03, z + 1.0, 2.05, .07, .05)
                for j in range(3): wx = x - 1.3 + 1.3 * j; q("cream", wx, s * 4.03, z, .42, .04, .74); q(("winl" if (k * 5 + f * 3 + j) % 7 == 0 else "glass") if f else ("teal", "red", "wood")[k % 3], wx, s * 3.98, z, .32, .04, .64); q("gun", wx, s * 3.90, z - .42, .46, .05, .03); [q("gun", wx - .4 + .2 * r, s * 3.87, z - .58, .014, .014, .17) for r in range(5)] if f else None
                f == 0 and bx(f"aw{s}{k}", T3(x, s * 3.72, 2.02) @ E(s * 24, 0, 0), (1.8, .42, .03), ("red", "teal", "mustard")[k % 3], .01)
        for k in range(6): x = 3.0 - 5.2 * k; rod(f"lp{s}{k}", (x, s * 3.1, 0), (x, s * 3.1, 2.9), .07, "gun", .045, 10); rod(f"lq{s}{k}", (x, s * 3.1, 2.9), (x, s * 3.1, 3.3), .11, "glass", .17, 8); rod(f"lr{s}{k}", (x, s * 3.1, 3.3), (x, s * 3.1, 3.5), .20, "gun", .04, 8)
    for c, L_ in B.items(): SA.merged("bz" + c, L_, c)
    [(rod(f"tt{k}", (-27 - k % 2, y, 0), (-27 - k % 2, y, 2.2), .12, "wood", .08, 8), nets(f"tl{k}", lambda p, y=y, k=k: np.linalg.norm(p - A_(-27 - k % 2, y, 3.1), axis=-1) - 1.15 - .45 * (vn(p / .35) - .5), (-30, y - 1.7, 1.4), (-25, y + 1.7, 4.8), "leaf2", .08)) for k, y in enumerate((-2.6, -1.0, .7, 2.4))]
def bounce(i, k=1.0): return k * (.045 * abs(math.sin(i * 1.05)) + .020 * math.sin(i * 2.7)), k * 1.6 * math.sin(i * 1.05 + .6), k * 1.5 * math.sin(i * .83)

# a) 병사들이 삐져나온 택시
CA, CA1 = ((8.3, -1.35, 1.00), (0, .0, 1.38), 58), ((7.1, -.55, .85), (0, .0, 1.44), 58)
def s_a(n=41):
    taxi_kit(); group("pop", poplar); roadside(); rn = random.Random(3); TR = [(x + rn.uniform(-.5, .5), s * rn.uniform(3.3, 3.9), rn.uniform(.8, 1.15), rn.uniform(0, 360)) for x in np.arange(-34, 18, 3.6) for s in (1, -1)]; fix(); MV = [o for o in bpy.data.objects if o.type == "MESH" and not o.hide_render]; B0 = {o.name: o.matrix_world.copy() for o in MV}
    def build(p, i):
        dx = -.27 * i
        for o in MV: o.matrix_world = T3(dx, 0, 0) @ B0[o.name]
        [put("pop", T3(x + dx, y, .1) @ E(0, 0, a) @ SC_(k)) for x, y, k, a in TR]; z, pt, ro = bounce(i); B = taxi(T3(0, .05 * math.sin(i * .4), 0), -38 * i, .06 - z, 0, 20 + i * .55, -96, pt) @ E(ro, 0, 0); bb = 9 * math.sin(i * 1.05 + 1.2); o_ = (i // 3) % 2
        d = drive("d", B, LK(FACES["shock"], .026 * math.sin(i * .5), -.012), (-4, 2 * ro, 8 * math.sin(i * .35)), .02 * math.sin(i * 1.3), mouth="wob" if i % 14 > 6 else "O")
        M1 = B @ T3(.04, .33, .42); s1 = sold("s1", reach(pose(**SITD, head=(bb * .5, 6, 8), el=(.1, 1, .2), er=(0, -1, -.5), gl=(0, 0, 1)), M1, hl=M1 @ V((.06, .36, 1.42)), hr=M1 @ V((.34, -.05, .86))), M1, JOY)
        lean("s2", B, 1, -.42, "shock", .10, .40, 20, (bb, 0, 0), .10 * math.sin(i * .9), mouth="O" if o_ else "smile"); lean("s3", B, -1, -.42, "sleepy", .10, .36, 22, (bb * 1.3, 4, 0)); lean("s4", B, -1, -1.06, "shock", .34, .62, 30, (-bb, 0, 0), None, mouth="o"); lean("s5", B, 1, -1.06, "smug", .34, .66, 30, (-bb, 0, 0))
        return dict(a=dict(LAMPS(B), moon=V((-60, 13, 24)), head=d["head"], w0=B @ V((-1.5, -.8, .1)), w1=B @ V((-1.5, .8, .1))), cam=mixc(CA, CA1, ss(i, 2, 36)))
    return loop(n, build, CA, **{**NITE, "sun": (.95, .22, .62)})

# b) 미터기가 돈다
CB, CB1 = ((4.75, -.10, 1.66), (.45, .08, 1.66), 62), ((4.25, .22, 1.60), (.45, .07, 1.64), 62)
def s_b(n=37):
    taxi_kit(); group("pop", poplar); roadside(-46, 8); [put("pop", T3(x, s * 3.4, .1) @ E(0, 0, 70 * x)) for x in np.arange(-30, -2, 3.4) for s in (1, -1)]; fix()
    def build(p, i):
        z, pt, ro = bounce(i, .5); B = T3(0, 0, z - .03) @ E(ro, pt, 0); put("tx", B); fd = 90 * (1 - (1 - min(1, max(0, (i - 1) / 4))) ** 2) + 9 * math.sin(i * 1.5) * max(0, 1 - i / 12) * (i > 4); v = 0 if i < 4 else .26 * (i - 4) ** 1.55; put_meter(B @ T3(1.02, .22, 1.30) @ SC_(1.15), 37 + v, fd); up = ss(i, 14, 18)
        d = drive("d", B, LK(FACES["smug"] if i < 22 else FACES["shock"], .034, -.030 if i < 22 else (0 if i > 28 else -.03)), (4, -4, 16 - 10 * ss(i, 27, 31)), 0, mouth="smile" if i < 22 else "o"); M1 = B @ T3(-.42, .44, .50 + .04 * math.sin(i * .6)); s1 = sold("s1", pose(head=(4, 8, -8)), M1, LK(FACES["shock"], -.030, -.034), mouth="O" if i % 8 < 4 else "o"); return dict(a=dict(head=d["head"], mt=B @ V((1.15, .22, 1.34)), **LAMPS(B), moon=V((-60, 9, 20))), cam=mixc(CB, CB1, ss(i, 0, 34)))
    return loop(n, build, CB, **NITE)

# c) 낮, 파리 거리: 경찰이 손을 들어 택시를 세운다
CC, CC1 = ((8.4, .45, 1.95), (0, .04, 1.58), 58), ((7.4, -.05, 1.75), (0, .04, 1.50), 58)
def s_c(n=41):
    taxi_kit(); street(); fix()
    def build(p, i):
        u = 1 - (1 - min(1, i / 15)) ** 2.4; x = -12 + 9.9 * u; br = math.sin(math.pi * min(1, max(0, (i - 11) / 7))); B = taxi(T3(x, .50, 0) @ E(0, 0, -3), -150 * u * 9, .03 * br, 0, 0, 0, 5 * br); d = drive("d", B, LK(FACES["shock"], -.02, .004), (-5 - 8 * br, 0, -8), 0, mouth="O" if i < 24 else "wob")
        M1 = B @ T3(-.42, .70, .40) @ E(-14, 0, 14); g = person("g", reach(pose(head=(-4, 0, 6 * math.sin(i * .5)), el=(0, 1, 0), er=(0, -1, -.4)), M1, hl=M1 @ V((.12, .46, 1.25 + .10 * math.sin(i * .8) * (i > 16))), hr=B @ V((-.20, .76, 1.36))), dict(top="plum", bot="gun", hat="bucket", hatc="cream", cargo=False, face="none"), (), M1, cut=BUST); face(g, nm="fg", **LK({**FACES["glare" if 18 < i < 34 else "shock"], "mouth": "O" if (i // 4) % 2 else "grit"}, -.02, 0))
        M2 = T3(1.7, -.62, 0) @ E(0, 0, 168); up = hop(i, 0, 5, 1.2); c = person("c", reach(pose(chest=(-4 * up, 0, 0), head=(-4, 0, 0), fl=(.16, .14, .09), fr=(-.12, -.14, .09), el=(0, 1, -.3), er=(.4, -1, .2), gr=(0, 0, 1), gl=(0, 0, -1)), M2, hr=M2 @ V((.10, -.52, .84 + .52 * up)), hl=M2 @ V((.20, .34, 1.02))), COP, ("belt",), M2); put("kepb", c["Mh"] @ SC_(c["U"])); bt = (M2.to_3x3() @ V((.20, .42, 1))).normalized(); rod("bt", c["hr"] - bt * .08, c["hr"] + bt * .50, .030, "mayo", .024, 12); return dict(a=dict(head=d["head"], cop=c["head"], w0=B @ V((1.1, -.7, .05)), w1=B @ V((1.1, .7, .05))), cam=mixc(CC, CC1, ss(i, 0, 34)))
    return loop(n, build, CC, a=dict(hz=HZ(CC)), sun=(.95, .30, .62), amb=.36, pow=3.2)

# d) 밤의 광장: 줄지어 들어오는 택시
CD, CD1 = ((22, -2.6, 9.6), (0, .0, 3.9), 60), ((19, 1.2, 8.6), (-1, .0, 3.3), 60)
def s_d(n=42):
    group("tn", tiny); group("lp", lambda: (rod("p", (0, 0, 0), (0, 0, 1.5), .04, "gun", .03, 8), rod("g", (0, 0, 1.5), (0, 0, 1.72), .06, "winl", .10, 8), rod("h", (0, 0, 1.72), (0, 0, 1.82), .12, "gun", .02, 8))); LD.ground(lambda X, Y: .006 * np.sin(X * 9) * np.sin(Y * 9), (-34, 14), (-20, 20), (lambda X, Y: ((np.abs(np.mod(Y + .55, 2.2) - 1.1) < .05) | (S.noise2(np.floor(X * 1.5) + 40, np.floor(Y * 1.5) + 40, 5) > .62)).astype(int), ["wall", "paper"]), 300, 260)
    B = {}; q = lambda c, *b: B.setdefault(c, []).append(b); bx("iv", T3(-24, 0, 1.25), (1.4, 12, 1.25), "cream", .03); bx("ir", T3(-24, 0, 2.75) @ E(0, 0, 0), (1.1, 12, .30), "gun", .15); bx("ic", T3(-23.3, 0, 1.55), (1.3, 2.1, 1.55), "cream", .03); nets("ig", lambda p: np.maximum(np.maximum(np.abs(p[..., 0] + 23.3) - 1.32, np.hypot(p[..., 1], (p[..., 2] - 3.05) * 1.25) - 2.1), 3.05 - p[..., 2]), (-24.8, -2.3, 2.9), (-21.8, 2.3, 4.9), "paper", .06)
    for k in range(-11, 12):
        for f in range(3): abs(k) > 1 and q("winl" if (k * 7 + f * 3) % 4 == 0 else "glass", -22.58, k * 1.02, .45 + .78 * f, .04, .20, .27)
    for k in range(-3, 4): q("wall", -21.98, k * .6, 1.5, .05, .10, 1.45); q("glass", -21.98, k * .6 + .3, 1.2, .03, .16, .8)
    for c, L_ in B.items(): SA.merged("w" + c, L_, c)
    rod("dd", (-26, 0, 2.5), (-26, 0, 4.9), 1.55, "cream", 1.5, 30); [rod(f"dc{k}", (-26 + 1.62 * math.cos(a), 1.62 * math.sin(a), 2.9), (-26 + 1.62 * math.cos(a), 1.62 * math.sin(a), 4.7), .10, "paper", None, 8) for k, a in enumerate(TAU * j / 16 for j in range(16))]; nets("do", lambda p: np.maximum(ell(p, T3(-26, 0, 4.9), (1.6, 1.6, 1.75)) - .035 * np.cos(np.arctan2(p[..., 1], p[..., 0] + 26) * 12), 4.9 - p[..., 2]), (-27.8, -1.8, 4.8), (-24.2, 1.8, 6.8), "mustard", .05); rod("dl", (-26, 0, 6.6), (-26, 0, 7.2), .30, "mustard", .22, 12); rod("dm", (-26, 0, 7.2), (-26, 0, 8.0), .16, "mustard", .01, 8)
    [put("lp", T3(x, s * 8.3, 0)) for x in range(-20, 10, 4) for s in (1, -1)]; fix(); RW = [(-19.5 + 1.95 * r, -6.7 + 1.12 * c, r, c) for r in range(13) for c in range(13)]; rn = random.Random(8); J = [(rn.uniform(-.10, .10), rn.uniform(-.05, .05), rn.uniform(-4, 4), rn.uniform(0, 3)) for _ in RW]
    def build(p, i):
        out = dict(moon=V((-90, 22, 16)))
        for (x, y, r, c), (jx, jy, a, dl) in zip(RW, J):
            u = ease((i + 7 - r * 1.15 - dl) / 9) if r > 3 else 1
            if u <= 0: continue
            X = x + jx + 11 * (1 - u); M = T3(X, y + jy, .0) @ E(0, 0, 180 + a) if False else T3(X, y + jy, .012 * abs(math.sin(i * 1.3 + c + r))) @ E(0, 0, a); put("tn", M @ SC_(.44)); out[f"l{r}_{c}"] = M @ V((.36, 0, .55))
        return dict(a=out, cam=mixc(CD, CD1, ss(i, 0, 40)))
    return loop(n, build, CD, **{**NITE, "sun": (.5, .75, .60)})

# e) 한 대에 다섯 명: 넷이 튀어나오고 다섯째가 밀고 들어간다. 차는 내려앉는다
CE, CE1 = ((7.9, 7.2, 2.45), (-.30, .20, 1.42), 60), ((6.9, 7.3, 2.05), (-.42, .26, 1.50), 60)
PP_ = (4, 10, 16, 22, 29)
def s_e(n=43):
    taxi_kit(); street(sides=(-1,)); bx("swn", T3(-2, 6.0, .02), (20, 3.1, .09), "paper", .02); [bx(f"swj{k}", T3(-6 + .9 * k, 6.0, .112), (.02, 3.05, .004), "khaki", 0) for k in range(18)]; [bx(f"swi{k}", T3(-2, 3.25 + .9 * k, .112), (20, .02, .004), "khaki", 0) for k in range(5)]; fix()
    def build(p, i):
        N_ = [hop(i, t, t + 5, 2.0) if i >= t else 0 for t in PP_]; sk = sum(min(1, max(0, v)) for v in N_); jl = sum(math.sin((i - t) * 1.9) * max(0, 1 - (i - t) / 7) for t in PP_ if i >= t); sq = max(0, 1 - sk / 5); B = taxi(T3(0, 0, 0), 0, .028 * sk + .018 * jl, 2.0 * sk, 0, 0, -.5 * sk + .8 * jl) @ E(1.2 * jl, 0, 0)
        d = drive("d", B, LK(FACES["smug"] if i < 10 else FACES["shock"] if i < 24 else FACES["tired"], .030, .0), (0, 0, 34), 0, mouth="smile" if i < 10 else "o" if i < 24 else "frown"); W_ = []
        if N_[0]: W_.append(lean("s0", B, 1, -.42, JOY, -.42 + .52 * N_[0], .36, 24, (0, 0, 0)))
        if N_[1]: W_.append(lean("s1", B, 1, -1.07, "shock", -.42 + .52 * N_[1], .36, 24, (0, 0, 0), None, mouth="O" if i < 20 else "wob"))
        if N_[2]: M1 = B @ T3(.04, .36, .40 - .5 * (1 - N_[2])) @ E(0, 0, 26); W_.append(sold("s2", pose(**SITD, head=(0, 4, 6)), M1, "smug"))
        if N_[3]: W_.append(lean("s3", B, 1, -.76, "glare", -.50 + .50 * N_[3], .66, 24, (6, 10, 0)))
        M9 = T3(-1.75, 1.05, 0) @ E(0, 0, -62); ps = .05 * math.sin(i * 1.2); W9 = person("z", reach(pose(hip=(14, 0, 0), chest=(10, 0, 0), head=(-14, 0, 24), fl=(.16, .12, .09), fr=(-.30, -.12, .09), el=(0, 1, -.3), er=(0, -1, -.3), gl=(1, 0, .2), gr=(1, 0, .2)), M9, hl=B @ V((-1.42, .80, 1.20 + ps)), hr=B @ V((-1.46, .60, 1.05 - ps))), {**SLD, "face": "dot"}, ("belt",), M9) if i < 99 else None; put("kepi", W9["Mh"] @ SC_(W9["U"]))
        out = {f"h{k}": q["head"] for k, q in enumerate(W_)}; out.update(head=d["head"], **LAMPS(B)); return dict(a=out, cam=mixc(CE, CE1, ss(i, 0, 40)))
    return loop(n, build, CE, a=dict(hz=HZ(CE)), **DUSK)

# f) 밤 시골길의 불빛 행렬(높은 곳에서)
CF, CF1 = ((16, -3.0, 13.2), (-9, .0, 1.9), 56), ((13.5, 1.4, 12.0), (-10, .3, 1.5), 56)
def s_f(n=38):
    group("tn", tiny); group("pop", poplar); ry = lambda x: 3.9 * math.sin(x * .20 + .6) + .8 * math.sin(x * .47); RY = lambda X: 3.9 * np.sin(X * .20 + .6) + .8 * np.sin(X * .47); h = lambda X, Y: (.15 + np.clip((np.abs(Y - RY(X)) - 1.2) / 3, 0, 1) * 1.5) * LD.fb(X * .16, Y * .16, 4) + np.clip((-X - 36) / 20, 0, 1) * 5 * LD.fb(X * .09, Y * .09, 8); hz = lambda x, y: float(h(A_(float(x)), A_(float(y)))[0])
    def col(X, Y): d = np.abs(Y - RY(X)); f = (S.noise2(X * .09 + 30, Y * .09 + 30, 6) * 3).astype(int); return np.where(d < 1.25, 0, np.where(f == 0, 1, np.where(f == 1, 2, 3))).astype(int)
    LD.ground(h, (-62, 8), (-26, 26), (col, ["khaki", "nlf2", "nlf", "dry_" if "dry_" in S.M else "leaf"]), 420, 300, cx=-8); rn = random.Random(5)
    for k in range(15): x = 1 - 4.1 * k; s = 1 if k % 2 else -1; y = ry(x) + s * rn.uniform(2.2, 2.9); put("pop", T3(x, y, hz(x, y) - .05) @ E(0, 0, 50 * k) @ SC_(rn.uniform(.42, .62)))
    for k in range(20): x, y = rn.uniform(-44, -6), rn.choice((-1, 1)) * rn.uniform(8, 15); abs(y - ry(x)) > 3 and put("pop", T3(x, y, hz(x, y)) @ E(0, 0, 40 * k) @ Matrix.Diagonal((.9, .9, .34, 1)))
    for k, (x, y) in enumerate(((-13, 5.6), (-15, 7.4), (-25, -5.8))): z = hz(x, y); bx(f"hs{k}", T3(x, y, z + .6), (.9, .7, .7), "paper", .02); [bx(f"hr{k}{s}", T3(x, y + s * .42, z + 1.55) @ E(-s * 38, 0, 0), (1.0, .62, .05), "rust", .01) for s in (1, -1)]; bx(f"hw{k}", T3(x + .91, y + .2, z + .7), (.02, .16, .20), "winl", 0)
    LD.tufts("gr", [(x, y, hz(x, y)) for x, y in ((rn.uniform(-22, 7), rn.uniform(-9, 9)) for _ in range(2600)) if abs(y - ry(x)) > 1.45], .22, "nlf2", 6, 3, (.1, 0), .022); fix()
    def build(p, i):
        out = dict(moon=V((-90, 20, 12)))
        for k in range(17): x = -42 + (2.75 * k + .17 * i) % 46.7; y = ry(x); a = math.degrees(math.atan2(ry(x + .2) - ry(x - .2), .4)); M = T3(x, y, hz(x, y) + .03 * abs(math.sin(i * 1.4 + k))) @ E(0, 0, a) @ E(0, 1.6 * math.sin(i * 1.4 + k), 0); put("tn", M @ SC_(.66)); out[f"l{k}"] = M @ V((.56, 0, .82))
        return dict(a=out, cam=mixc(CF, CF1, ss(i, 0, 37)))
    return loop(n, build, CF, **{**NITE, "sun": (.35, .85, .55)})

# g) 거대한 기차 옆의 작은 택시
CG, CG1 = ((9.0, 2.2, 1.15), (0, 1.75, 1.20), 56), ((16.5, 3.0, 1.45), (0, .15, 2.55), 54)
def loco():
    """증기 기관차의 개략(특정 기종 아님). 앞 +X, 폭 약 2.5"""
    rod("bo", (-4.2, 0, 2.15), (1.2, 0, 2.15), .82, "gun", None, 36); rod("sm", (1.1, 0, 2.15), (2.0, 0, 2.15), .88, "asph", None, 36); rod("sd", (2.0, 0, 2.15), (2.10, 0, 2.15), .80, "gun", .66, 32); rod("sr", (2.0, 0, 2.15), (2.04, 0, 2.15), .86, "steel", None, 32); rod("sh", (2.1, 0, 2.15), (2.2, 0, 2.15), .09, "steel", None, 12); [rod(f"sb{k}", (2.06, .76 * math.cos(a), 2.15 + .76 * math.sin(a)), (2.12, .76 * math.cos(a), 2.15 + .76 * math.sin(a)), .045, "steel", None, 8) for k, a in enumerate(TAU * j / 12 for j in range(12))]; [rod(f"bn{k}", (x, 0, 2.15), (x + .07, 0, 2.15), .845, "mustard", None, 36) for k, x in enumerate((-3.2, -1.8, -.4, .95))]
    rod("cm", (1.5, 0, 2.95), (1.5, 0, 3.75), .24, "gun", .30, 20); rod("cn", (1.5, 0, 3.70), (1.5, 0, 3.84), .37, "mustard", .37, 20); nets("dm", lambda p: ell(p, T3(-.9, 0, 3.0), (.42, .36, .46)), (-1.4, -.5, 2.6), (-.4, .5, 3.6), "mustard", .03); nets("d2", lambda p: ell(p, T3(-2.6, 0, 3.0), (.34, .30, .36)), (-3.1, -.5, 2.6), (-2.2, .5, 3.5), "gun", .03)
    bx("fr", T3(-1, 0, 1.15), (3.2, .62, .16), "gun", .02); bx("bb", T3(2.2, 0, 1.10), (.09, 1.25, .24), "red", .03); [(rod(f"bf{s}", (2.28, s * .80, 1.10), (2.62, s * .80, 1.10), .09, "steel", None, 12), rod(f"bg{s}", (2.62, s * .80, 1.10), (2.70, s * .80, 1.10), .25, "steel", .23, 20), rod(f"hl{s}", (2.0, s * .88, 1.46), (2.22, s * .88, 1.46), .14, "mustard", .18, 16), rod(f"hm{s}", (2.22, s * .88, 1.46), (2.25, s * .88, 1.46), .155, "winl", None, 16)) for s in (1, -1)]; rod("hk", (2.28, 0, 1.08), (2.5, 0, 1.02), .05, "steel", None, 8)
    for s in (1, -1):
        bx(f"rb{s}", T3(-1.2, s * 1.05, 1.72), (2.9, .20, .03), "steel", .01); bx(f"cy{s}", T3(1.35, s * .98, .95), (.48, .22, .26), "gun", .08); rod(f"cz{s}", (1.84, s * .98, .95), (1.88, s * .98, .95), .22, "steel", None, 16); tube(f"hrl{s}", [(x, s * .88, 2.45) for x in (-4, -2, 0, 1.9)], [.028] * 4, "mustard", 7)
        for k, x in enumerate((.1, -1.65, -3.4)): rod(f"wt{s}{k}", (x, s * .72, .80), (x, s * .86, .80), .80, "steel", None, 32); rod(f"wr{s}{k}", (x, s * .80, .80), (x, s * .875, .80), .70, "red", None, 30); rod(f"wh{s}{k}", (x, s * .80, .80), (x, s * .95, .80), .15, "steel", None, 14); [bx(f"ws{s}{k}{j}", T3(x, s * .885, .80) @ E(0, 30 * j, 0), (.68, .012, .035), "rust", 0) for j in range(6)]
        rod(f"cr{s}", (.1 - .0, s * .98, .52), (-3.4, s * .98, .52), .055, "steel", None, 8); rod(f"pr{s}", (1.0, s * .98, .95), (-1.65, s * 1.0, .52), .05, "steel", None, 8); rod(f"lw{s}", (1.75, s * .62, .42), (1.75, s * .80, .42), .42, "steel", None, 22)
    bx("cbx", T3(-4.9, 0, 2.3), (.75, 1.18, 1.1), "gun", .03); bx("cbr", T3(-4.9, 0, 3.5), (1.0, 1.30, .09), "asph", .05); [bx(f"cw{s}", T3(-4.13, s * .98, 2.95), (.02, .15, .22), "winl", 0) for s in (1, -1)]
def s_g(n=47):
    taxi_kit(); group("lo", loco); group("puf", lambda: nets("p", lambda p: np.linalg.norm(p, axis=-1) - .78 - .34 * (vn(p / .36) - .5), (-1.1,) * 3, (1.1,) * 3, "snow", .06)); rn = random.Random(4)
    LD.ground(lambda X, Y: .05 * (LD.fb(X * 1.2, Y * 1.2, 5) - .5) + .14 * np.exp(-((Y + 1.9) / 2.0) ** 6) + np.clip((-X - 14) / 30, 0, 1) * 6 * LD.fb(X * .09, Y * .09, 6), (-60, 15), (-22, 22), (lambda X, Y: np.where(np.abs(Y + 1.9) < 1.95 + .4 * (LD.fb(X * 2, Y * 2, 3) - .5), 0, np.where(np.abs(Y - 1.75) < 1.25, 1, 2)).astype(int), ["rock", "khaki", "nlf2"]), 360, 260, cx=3)
    [bx(f"tie{k}", T3(13 - .95 * k, -1.9, .17), (.17, 1.75, .07), "wood", .02) for k in range(50)]; [bx(f"rl{s}", T3(-15, -1.9 + s * 1.24, .30), (28, .05, .08), "steel", .01) for s in (1, -1)]; LD.tufts("gr", [(x, y, .03) for x, y in ((rn.uniform(-14, 12), rn.choice((rn.uniform(3.1, 6), rn.uniform(-7, -4)))) for _ in range(700))], .30, "nlf2", 7, 2, (.1, 0), .018); fix()
    def wagon(M):
        bx("wa", M @ T3(0, 0, 2.5), (4.2, 2.0, 1.55), "wood", .04); bx("wb", M @ T3(0, 0, 4.2), (4.3, 2.15, .14), "gun", .08); [bx(f"wc{k}", M @ T3(0, 2.02, 1.3 + .42 * k), (4.2, .02, .018), "boot", 0) for k in range(7)]; bx("wd", M @ T3(0, 2.03, 2.95), (3.6, .03, .62), "eye", 0)
    def build(p, i):
        tx = -30 + 29 * (1 - (1 - min(1, max(0, (i - 7) / 17))) ** 2.2) + .012 * max(0, i - 24); L_ = T3(tx, -1.9, .30 + .010 * math.sin(i * 2.1)); put("lo", L_ @ SC_(1.56)); [wagon_(k, T3(tx - 13.4 - 9.2 * k, -1.9, .35), wagon) for k in range(1)]
        for k in range(9): t = ((i + 3 * k) % 27) / 27; put("puf", T3(tx + 2.34 - 5.5 * t, -1.9 - .9 * t, 6.7 + 3.0 * t) @ E(40 * k + 50 * t, 30 * k, 20) @ SC_(.35 + 1.15 * t))
        sh = ss(i, 9, 13); qk = sh * (1 - ss(i, 30, 40)); z, pt, ro = bounce(i, .35 + .9 * qk); B = taxi(T3(.6, 1.75, 0) @ E(0, 0, 2), 0 if i > 12 else -24 * i, -.25 * z, 0, 0, 90, .5 * pt) @ E(ro * .6, 0, 0)
        d = drive("d", B, LK(FACES["smug"], 0, 0) if i < 11 else LK(FACES["shock"], -.034, .030), (-16 * sh, 0, -30 * sh), 0, mouth="smile" if i < 11 else "O" if i < 34 else "wob"); s1 = lean("s1", B, -1, -.42, JOY if i < 11 else "shock", .10, .40, 20, (-16 * sh, 0, -14 * sh), None); s2 = lean("s2", B, 1, -.42, "smug" if i < 12 else "shock", .10, .40, 10 - 16 * sh, (-14 * sh, 0, -12 * sh), None); return dict(a=dict(LAMPS(B), head=d["head"], ch=V((tx + 2.34, -1.9, 6.3)), lo=V((tx + 3.3, -1.9, 3.6))), cam=mixc(CG, CG1, ss(i, 8, 24)))
    return loop(n, build, CG, a=dict(hz=HZ(CG)), **DUSK)
def wagon_(k, M, f): f(M)

# h) 끝없이 나오는 영수증
CH, CH1 = ((8.6, .75, 2.5), (1.0, .05, 1.50), 58), ((9.6, -.35, 3.0), (1.3, .05, 1.42), 58)
def coin_kit(): group("cn", lambda: (rod("c", (0, 0, 0), (0, 0, .026), .075, "mustard", None, 20), rod("d", (0, 0, .026), (0, 0, .030), .056, "winl", None, 18)))
def s_h(n=45):
    taxi_kit(); coin_kit(); street(); fix(); rn = random.Random(9); PL = []
    for k in range(150): r = .62 * math.sqrt(rn.random()); a = rn.uniform(0, TAU); PL.append((2.75 + r * math.cos(a), .88 + r * .62 * math.sin(a), .02 + .50 * max(0, 1 - r / .62) * rn.random() ** .5, rn.uniform(-26, 26), rn.uniform(-26, 26)))
    KN = [(.80, .36, 1.46), (1.06, .33, 1.52), (1.36, .28, 1.28), (1.72, .22, .92), (1.98, .18, .42), (2.20, .10, .10), (2.60, -.10, .16), (2.95, -.34, .06), (3.30, -.15, .22), (3.60, .22, .06), (3.95, .40, .22), (4.30, .08, .07), (4.70, -.35, .24), (5.10, -.20, .08), (5.60, .25, .25), (6.2, .5, .1), (7.0, .1, .2)]
    def at(u):
        u = max(0, min(len(KN) - 1.001, u)); k = int(u); f = u - k; g = lambda j: V(KN[max(0, min(len(KN) - 1, j))]); a, b, c, d = g(k - 1), g(k), g(k + 1), g(k + 2); return .5 * ((2 * b) + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3)
    def build(p, i):
        B = taxi(T3(-.25, 0, 0), 0, .015 * abs(math.sin(i * 1.4)), 0, 120 + i * 9.3, 90, .6 * math.sin(i * 1.4)); gl = 1.5 + 13.5 * ease(i / 30); m_ = int(gl * 9); vs = []
        for k in range(m_ + 1):
            u = gl * k / m_; q = at(u); t = (at(u + .05) - at(u - .05)); sd = V((-t.y, t.x, 0)); sd = sd.normalized() if sd.length > 1e-4 else V((0, 1, 0)); sd = V((0, 1, 0)).lerp(sd, min(1, max(0, (u - 3) / 3))).normalized(); sd = sd if sd.y > 0 else -sd; q = q + V((0, 0, .025 * math.sin(u * 3.1 - i * .8) * (u > 1))); vs += [q - sd * .17, q + sd * .17]
        mesh("rc", vs, [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(m_)] + [(2 * k + 2, 2 * k + 3, 2 * k + 1, 2 * k) for k in range(m_)], "mayo", True); sh = (i * .33) % 1
        for k in range(1, int(gl * 4)):                                                                       # 글자 대신 줄무늬
            u = k / 4 + sh / 4; u = u if u < gl - .1 else None
            if u is None: continue
            a, b = at(u), at(u + .07); t = (b - a).normalized(); sd = V((-t.y, t.x, 0)); sd = V((0, 1, 0)).lerp(sd.normalized() if sd.length > 1e-4 else V((0, 1, 0)), min(1, max(0, (u - 3) / 3))).normalized(); sd = sd if sd.y > 0 else -sd; nn = t.cross(sd); nn = nn if nn.z > 0 or abs(nn.z) < .2 and nn.x > 0 else -nn; w = .025 * math.sin(u * 3.1 - i * .8) * (u > 1); o = nn * .008 + V((0, 0, w)); mesh(f"rl{k}", [a + o - sd * .12, a + o + sd * (.02 + .03 * (k % 3)), b + o + sd * (.02 + .03 * (k % 3)), b + o - sd * .12], [(0, 1, 2, 3), (3, 2, 1, 0)], "n1" if k % 5 else "red"); mesh(f"rm{k}", [a + o + sd * .09, a + o + sd * .135, b + o + sd * .135, b + o + sd * .09], [(0, 1, 2, 3), (3, 2, 1, 0)], "n1" if k % 5 else "red")
        d = drive("d", B, LK(FACES["smug"], .01, 0) if i < 26 else LK(JOY, 0, 0), (-3, 5 * math.sin(i * .5), 4), 0)
        M2 = T3(2.15, -.72, 0) @ E(0, 0, 10); wb = math.sin(i * 1.3); w = person("o", reach(pose(chest=(-5, 0, 0), head=(0 - 8 * ss(i, 20, 24), 3 * wb, 12 - 14 * ss(i, 20, 24)), el=(0, 1, -.3), er=(0, -1, -.3)), M2, hl=M2 @ V((.16, .32, 1.06 + .02 * wb)), hr=M2 @ V((.16, -.32, 1.06 - .02 * wb))), SLD, ("belt",), M2); put("kepi", w["Mh"] @ SC_(w["U"]) @ T3(0, 0, .05 * hop(i, 20, 24, 2) if i > 20 else 0)); face(w, nm="fo", **LK({**FACES["shock"], "mouth": "o" if i < 20 else "O" if i % 6 < 4 else "wob"}, .030 if i < 20 else 0, -.030 if i < 20 else 0))
        for k, (x, y, z, a, b) in enumerate(PL):
            t = (i - 6 - k * .20) / 12
            if t < 0: continue
            zz = 3.3 - 4.9 * t * t - .5 * t; put("cn", T3(x, y, max(z, zz)) @ E(a + (400 * t if zz > z else 0), b + (300 * t if zz > z else 0), 0))
        return dict(a=dict(head=w["head"], dr=d["head"], pile=V((2.75, .88, .5))), cam=mixc(CH, CH1, ss(i, 2, 40)))
    return loop(n, build, CH, a=dict(hz=HZ(CH)), sun=(.95, .30, .62), amb=.36, pow=3.2)

# i) 동전 100개 가운데 기사 몫은 27개
CI_, CI1_ = ((5.6, -.30, 2.85), (.5, .0, 1.24), 60), ((5.2, .25, 2.55), (.5, .0, 1.24), 60)
def s_i(n=53):
    taxi_kit(); coin_kit(); living((.55, 1.65, 1.5, 2.8)) if False else None; bx("fl", T3(0, 0, -.03), (4, 4, .03), "wood", 0); [bx(f"fg{k}", T3(0, -3.2 + .36 * k, .001), (4, .008, .003), "boot", 0) for k in range(19)]; SA.blocks("wl", -1.7, -2.6, 2.6, .0, 3.4, .5, .25, ("brickw", "rust", "brickw"), 4, [], gap=.012, back="wall"); bx("wn", T3(-1.62, .95, 2.15), (.03, .52, .62), "winl", .01); [bx(f"wo{k}", T3(-1.58, .95 + d, 2.15), (.04, .03, .66), "wood", .01) for k, d in enumerate((-.52, 0, .52))]; [bx(f"wp{k}", T3(-1.58, .95, 2.15 + d), (.04, .55, .03), "wood", .01) for k, d in enumerate((-.62, 0, .62))]
    nets("tb", lambda p: rbox(p, T3(1.05, 0, .74), (.82, 1.25, .05), .04), (.1, -1.4, .6), (2.0, 1.4, .86), "khaki", .03); [bx(f"tg{k}", T3(1.05, -1.0 + .5 * k, .791), (.82, .006, .0015), "boot", 0) for k in range(5)]; rod("lmp", (.45, 1.02, .79), (.45, 1.02, .95), .10, "mustard", .06, 14); rod("lm2", (.45, 1.02, .95), (.45, 1.02, 1.17), .075, "winl", .055, 14); rod("lm3", (.45, 1.02, 1.17), (.45, 1.02, 1.21), .07, "gun", .03, 12); fix(); rn = random.Random(3); ID = list(range(100)); rn.shuffle(ID); G0 = [(.66 + .155 * (k // 10), -.74 + .155 * (k % 10), .792) for k in range(100)]; TG = {}
    for j, k in enumerate(ID):
        if j < 27: c = j // 7; TG[k] = (.62 + .19 * (c % 2) + rn.uniform(-.01, .01), -.62 + .19 * (c // 2) + rn.uniform(-.01, .01), .792 + .031 * (j % 7), 2 + j * .16)
        else: q = j - 27; c = q // 13; TG[k] = (.72 + .21 * (c % 3) + rn.uniform(-.008, .008), .17 + .21 * (c // 3) + rn.uniform(-.008, .008), .792 + .031 * (q % 13), 5 + q * .15)
    def build(p, i):
        for k, (x, y, z) in enumerate(G0):
            a, b, c, t0 = TG[k]; u = ease((i - 8 - t0) / 7); ht = .42 * math.sin(math.pi * u); put("cn", T3(x + (a - x) * u, y + (b - y) * u, z + (c - z) * u + ht + (.05 * abs(math.sin(i * .9 + k * .3)) if i < 8 else 0)) @ E(360 * u if 0 < u < 1 else 0, 0, 30 * k))
        M = T3(-.05, -.10, .04); q_ = ss(i, 24, 29); wb = math.sin(i * .9); k_ = reach(pose(head=(3 - 4 * q_, 7 * q_, 16 * ss(i, 12, 18) - 30 * q_), el=(0, 1, -.3), er=(0, -1, -.3), gl=(1, 0, 0), gr=(1, 0, 0)), M, hl=V((.34, .20, .86)), hr=V((.34, -.52, .86))); d = driver("d", k_, M, LK(JOY, 0, -.012) if i < 12 else LK(FACES["shock"], .034, -.030) if i < 25 else LK({**FACES["sad"], "mouth": "wob" if i % 8 < 4 else "frown"}, -.030, -.034))
        return dict(a=dict(head=d["head"], p27=V((.7, -.55, 1.0)), p73=V((.9, .5, 1.2))), cam=mixc(CI_, CI1_, ss(i, 2, 40)))
    return loop(n, build, CI_, sun=(.80, .70, .80), amb=.20, pow=3.2)

# j) 미터기에 손을 얹은 기사
CJ, CJ1 = ((6.1, .30, 1.72), (.1, .05, 1.50), 60), ((5.7, -.25, 1.62), (.1, .05, 1.49), 60)
def s_j(n=74):
    taxi_kit(); group("pop", poplar); roadside(-46, 10); [put("pop", T3(x, s * 3.5, .1) @ E(0, 0, 70 * x)) for x in np.arange(-30, -2, 3.4) for s in (1, -1)]; fix()
    def build(p, i):
        z, pt, ro = bounce(i, .28); B = T3(0, 0, .25 * z - .03) @ E(ro * .5, pt * .5, 0); put("tx", B); c = (i % 37) / 37; g = ease(c * 4) * (1 - ease((c - .5) * 5)); fl = 46 + 40 * g * math.cos(i * .1) ** 2 - 30 * (1 - g); MT = B @ T3(.70, .44, 1.30) @ SC_(.86); put_meter(MT, 348 + i * .12, fl); tip = MT @ T3(.02, 0, .18) @ E(fl, 0, 0) @ V((.03, 0, .17)); M = B @ T3(.10, -.24, .40); lk = .032 if c < .34 else -.0 if c < .78 else -.032
        k = reach(pose(**SITD, head=(0, 7 * math.sin(i * TAU / 37), 12 * (1 if c < .34 else 0 if c < .78 else -1)), el=(0, 1, -.1), er=(-.2, -1, -.5)), M, hl=tip, hr=B @ V((.38, -.47, 1.30))); d = person("d", k, {**DRV, "anchor": "pel"}, (), M, cut=BUST); put("must", d["Mh"] @ SC_(d["U"])); face(d, nm="fd", **LK({**(FACES["smug"] if c < .34 else FACES["sad"] if c < .78 else FACES["shock"]), "mouth": "smile" if c < .34 else "wob" if c < .78 else "o"}, lk, 0))
        f = lambda s, j: LK({**FACES["sad" if (i + 9 * j) % 37 < 20 else "shock"], "mouth": ("frown", "o", "wob")[j % 3]}, -.026 * s, -.006); s1 = lean("s1", B, 1, -.42, f(1, 0), .0, .40, -6, (0, 6 * math.sin(i * .5), 0)); s2 = lean("s2", B, -1, -.42, f(-1, 1), .0, .40, -6, (0, -6 * math.sin(i * .45 + 1), 0)); M3 = B @ T3(-.40, .38, .62); s3 = sold("s3", pose(head=(12, 5 * math.sin(i * .4), 0)), M3, f(.4, 2)); return dict(a=dict(head=d["head"], mt=MT @ V((.1, 0, .1)), **LAMPS(B), moon=V((-60, 10, 21))), cam=mixc(CJ, CJ1, ss(i, 0, 72)))
    return loop(n, build, CJ, **NITE)

def shot(f): KIT.clear(); RD.KIT.clear(); HB.KIT.clear(); return f()
SHOTS = {k: (lambda f=f: shot(f)) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i, j=s_j).items()}
if __name__ == "__main__": main(SHOTS)
