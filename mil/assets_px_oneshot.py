"""MD179 어뢰 한 발 3D(1999년 3월 훈련, 퇴역한 표적함). 배·잠수함·어뢰는 공개된 겉모습을 크게 단순화한 개략: 국기·함번·글자·실제 배치·내부 장치 없음. 1단위 = 약 10m(순양함 18.6, 잠수함 5.6으로 실제 길이 비율).
샷: a 물기둥 옆 순양함(낮은 눈높이) / b 물속에서 올려다본 배 밑과 작은 잠수함 / c 빈 바다의 표적함(높이) / d 뱃전을 훑는다 / e 물속 잠수함 / f 잠수함 안 두 사람 / g 어뢰 뒤를 따라간다 / h 두 동강 / i 가라앉는 두 쪽 / j 길이 비교 / k 환호 / l 구호 철판 셋 / m 해 뜨는 바다로 떠오른 잠수함
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_oneshot.py <샷,…> px3/MD179 [장 번호,…]"""
import assets_px_subair as SU
import bmesh
from assets_px_fleet import *
import assets_px_fleet as FL
from assets_px_watch3 import face, FACES, reach, txt, ss, TAU, SC_, hop, group, put, tube, KIT, mixf
S.M.update(seabed=(.10, .22, .26))
LK = lambda f, dx, dz=0.: {**f, "eL": (*f["eL"][:3], dx, dz, f["eL"][5]), "eR": (*f["eR"][:3], dx, dz, f["eR"][5])}
JOY = dict(eL=(1.14, .0, .14, .0, .006, .030), eR=(1.14, .0, .14, .0, .006, .030), brow=((-.22, .034), (-.22, .034)), mouth="smile")
lerp = lambda a, b, u: tuple(x + (y - x) * u for x, y in zip(a, b)); mixc = lambda a, b, u: (lerp(a[0], b[0], u), lerp(a[1], b[1], u), a[2] + (b[2] - a[2]) * u)
HZ = lambda cam: (lambda a, b: V((a.x + (b.x - a.x) * 9000, a.y + (b.y - a.y) * 9000, a.z)))(V(cam[0]), V(cam[1]))
def fix():
    for o in list(bpy.data.objects): o["keep_"] = 1
CL, CB = 18.6, 2.05
# ---------------- 옛 순양함(개략) ----------------
def cruiser():
    """퇴역한 옛 순양함: 앞 포탑 둘, 높은 선루, 굴뚝 둘, 격자 돛대 둘. 녹 자국. 번호·깃발 없음"""
    M = SE._mats(); r = empty("cr", (0, 0, 0)); zf = SE.hull("chull", CL, CB, .92, .75, M, r, sheer=.42, bow_len=.30, bow_min=.02); H = m("hull"); D = m("asph"); f = FORM[(CL, CB)]
    def b(n, c, s, q=H, **k): return box(n, c, s, q, r, **{"bevel": .03, **k})
    for j, (x, up) in enumerate(((5.35, .0), (3.95, .30))):                                            # 앞 포탑
        z = zf(x) + up; cyl(f"tb{j}", (x, 0, z + .06), .56, .22 + 2 * up, m("steel"), "Z", r, verts=24); b(f"tu{j}", (x, 0, z + .36), (1.05, 1.05, .40), H, bevel=.08); b(f"tf{j}", (x + .46, 0, z + .34), (.30, .92, .30), H, rot=(0, R(24), 0))
        for s in (-1, 0, 1): cyl(f"tg{j}{s}", (x + 1.18, s * .27, z + .40), .050, 1.35, m("steel"), "X", r, verts=10); cyl(f"th{j}{s}", (x + .66, s * .27, z + .40), .085, .30, m("gun"), "X", r, verts=10)
    b("s1", (-.35, 0, 1.38), (7.2, 1.62, .92)); b("s2", (1.0, 0, 2.08), (3.4, 1.42, .56)); b("s3", (1.75, 0, 2.58), (1.5, 1.62, .46)); b("bw", (2.51, 0, 2.62), (.03, 1.46, .17), m("glass"), bevel=0); [b(f"bs{s}", (1.8, s * .82, 2.62), (1.2, .02, .16), m("glass"), bevel=0) for s in (-1, 1)]; b("s4", (1.55, 0, 2.96), (.9, .9, .34)); b("s5", (-2.6, 0, 2.02), (1.9, 1.36, .46))
    for s in (-1, 1):
        for q in range(9): b(f"wn{q}{s}", (-3.5 + .78 * q, s * .815, 1.55), (.20, .015, .15), m("glass"), bevel=0); b(f"wm{q}{s}", (-3.3 + .78 * q, s * .818, 1.18), (.34, .015, .05), m("steel"), bevel=0)
        b(f"cat{s}", (-.4, s * .93, 1.86), (6.6, .30, .04), m("steel"), bevel=0); b(f"bo{s}", (-.9, s * 1.02, 2.10), (1.25, .30, .24), m("snow"), bevel=.08); b(f"bt{s}", (-.9, s * 1.02, 2.23), (1.15, .26, .05), m("rust"), bevel=.02)
        for q in range(3): cyl(f"aa{q}{s}", (-4.3 - q * .7, s * .62, 1.12), .20, .30, m("steel"), "Z", r, verts=14); o = cyl(f"ab{q}{s}", (-4.3 - q * .7, s * .92, 1.34), .025, .62, m("gun"), "Y", r, verts=6)
    for j, x in enumerate((.10, -1.62)):                                                               # 굴뚝
        cyl(f"fn{j}", (x, 0, 2.80), .40, 1.50, H, "Z", r, verts=24); cyl(f"fc{j}", (x, 0, 3.56), .43, .22, m("gun"), "Z", r, verts=24); [cyl(f"fr{j}{q}", (x, 0, 2.35 + .36 * q), .415, .035, m("steel"), "Z", r, verts=24) for q in range(3)]
    def mast(nm, x, z0, h):
        for a in (-1, 1):
            for c in (-1, 1): o = rod(f"{nm}{a}{c}", (x + a * .30, c * .30, z0), (x + a * .09, c * .09, z0 + h), .032, "steel", verts=6); o.parent = r
        for q in range(6):
            u, v = q / 6, (q + 1) / 6; w0, w1 = .30 - .21 * u, .30 - .21 * v
            for c in (-1, 1): o = rod(f"{nm}x{q}{c}", (x - w0, c * w0, z0 + h * u), (x + w1, c * w1, z0 + h * v), .018, "steel", verts=5); o.parent = r; o = rod(f"{nm}y{q}{c}", (x + w0, c * w0, z0 + h * u), (x - w1, c * w1, z0 + h * v), .018, "steel", verts=5); o.parent = r
    mast("ma", 1.05, 3.0, 2.3); mast("mb", -2.75, 2.2, 2.4); b("rd", (1.05, 0, 5.48), (.12, 1.35, .42), m("steel")); [b(f"rs{q}", (1.13, -.50 + .25 * q, 5.48), (.02, .05, .40), m("gun"), bevel=0) for q in range(5)]; b("rd2", (-2.75, 0, 4.75), (.10, .95, .30), m("steel")); cyl("ty", (1.05, 0, 4.55), .025, 2.1, m("steel"), "Y", r, verts=6)
    b("dh", (-6.6, 0, 1.14), (1.7, 1.25, .46)); b("dc", (-8.0, 0, 1.30), (.13, .13, .80), m("mustard")); b("dj", (-8.35, 0, 1.68), (.95, .08, .08), m("mustard")); rn = random.Random(7)
    for k in range(26):                                                                                # 녹물 자국
        x = rn.uniform(-8.6, 6.6); s = rn.choice((-1, 1)); t0 = rn.uniform(.55, .92); h = rn.uniform(.12, .40); w = rn.uniform(.02, .055); P = [f.p(x + dx, tt, s, .012) for dx, tt in ((-w, t0), (w, t0), (w * .3, t0 - h), (-w * .3, t0 - h))]; o = mesh(f"ru{k}", P, [(0, 1, 2, 3), (3, 2, 1, 0)], "rust"); o.parent = r
    deco(r, CL, CB, zf, -9.0, 8.4, "c"); return r
def bake(r):
    """부모 아래 모든 부품을 세계 좌표 메시로 굳힌다"""
    bpy.context.view_layer.update(); Q = []; dg = bpy.context.evaluated_depsgraph_get()
    for o in [o for o in bpy.data.objects if o.parent == r and o.type == "MESH"]:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); q = bpy.data.objects.new("z" + o.name, me); bpy.context.collection.objects.link(q); Q.append(q)
    for o in [o for o in bpy.data.objects if o.parent == r]: bpy.data.objects.remove(o, do_unlink=True)
    return Q
def wet(Q, z1=.10):
    """물속 장면: 물 위로 나온 부분은 잘라 낸다(수면 위는 물속에서 보이지 않는다)"""
    R_ = []
    for o in Q:
        zs = [v.co.z for v in o.data.vertices]
        if min(zs) >= z1 or not o.name.startswith("zchull"): bpy.data.objects.remove(o); continue
        if max(zs) > z1: bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, z1), plane_no=(0, 0, 1), clear_outer=True); bm.to_mesh(o.data); bm.free()
        R_.append(o)
    f = FORM[(CL, CB)]; xs = f.xs(0); n = len(xs); R_.append(mesh("keel", [(x, s * f.w(x, 0) * .42, -.75 * min(1, .1 + 4 * (f.tip(0) - x) / CL)) for s in (-1, 1) for x in xs], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], "asph")); return R_
CUT = -.75
def halves(Q):
    """x=CUT에서 잘라 (앞쪽, 뒤쪽) 부품으로. 잘린 자리는 속이 보이고 가장자리가 들쭉날쭉"""
    out = {1: [], -1: []}; f = FORM[(CL, CB)]; rn = random.Random(3)
    for o in Q:
        xs = [v.co.x for v in o.data.vertices]
        if min(xs) >= CUT: out[1].append(o); continue
        if max(xs) <= CUT: out[-1].append(o); continue
        for s in (1, -1):
            bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(CUT, 0, 0), plane_no=(1, 0, 0), clear_inner=s > 0, clear_outer=s < 0); me = bpy.data.meshes.new(o.name); bm.to_mesh(me); bm.free(); [me.materials.append(x) for x in o.data.materials]; q = bpy.data.objects.new(f"{o.name}h{s}", me); bpy.context.collection.objects.link(q); out[s].append(q)
        bpy.data.objects.remove(o)
    for s in (1, -1):
        x = CUT + s * .05; o0 = set(bpy.data.objects); w = lambda z: (f.w(CUT, max(0, z / f.zd(CUT))) if z >= 0 else f.w(CUT, 0) * (1 - .6 * (-z / .75))) - .05
        zs = [-.75, -.45, -.15, .15, .45, .75, f.zd(CUT) - .02]; mesh(f"cw{s}", [(x, -w(z), z) for z in zs] + [(x, w(z), z) for z in zs], [(i, i + 1, i + 8, i + 7) for i in range(6)], "gun"); bx(f"cw2{s}", T3(x, 0, 1.38), (.02, .78, .44), "gun", 0)
        for z in (-.42, .02, .48, .92, 1.36, 1.80): bx(f"cd{s}{z}", T3(x - s * .05, 0, z), (.10, (w(z) if z < .9 else .78), .030), "mustard" if z in (.48, 1.36) else "rust", 0)
        for y in (-.55, 0, .5): bx(f"cy{s}{y}", T3(x - s * .03, y, .55), (.06, .028, 1.25), "steel", 0)
        for k in range(34):                                                                            # 찢긴 철판 조각
            a = k / 33; z = -.7 + 1.6 * abs(2 * a - 1) if k % 2 else rn.uniform(-.7, .9); y = (1 if a > .5 else -1) * w(z) * 1.02; l = rn.uniform(.10, .42); h = rn.uniform(.07, .18); mesh(f"cs{s}{k}", [(CUT + s * .06, y, z - h), (CUT + s * .06, y, z + h), (CUT - s * l, y * rn.uniform(.85, 1.15), z + rn.uniform(-.15, .15))], [(0, 1, 2), (2, 1, 0)], ("side", "rust", "asph")[k % 3])
        for k in range(9): y = -.75 + 1.5 * k / 8; l = rn.uniform(.12, .5); mesh(f"ck{s}{k}", [(CUT + s * .06, y - .1, .93), (CUT + s * .06, y + .1, .93), (CUT - s * l, y, .93 + rn.uniform(-.25, .3))], [(0, 1, 2), (2, 1, 0)], "asph")
        bpy.context.view_layer.update(); out[s] += [o for o in bpy.data.objects if o not in o0]
    return out
def carry(L_):
    """물건 묶음을 행렬 하나로 옮긴다"""
    bpy.context.view_layer.update(); B0 = [(o, o.matrix_world.copy()) for o in L_]
    def f(M):
        for o, B_ in B0: o.matrix_world = M @ B_
    return f
def wlA(M, side=-1, n=12):
    f = FORM[(CL, CB)]; q = {}
    for i in range(n): x = -CL / 2 + (f.tip(0) + CL / 2) * i / (n - 1); q[f"wl{i:02d}"] = M @ V((x, side * f.w(x, 0), 0))
    return q
def boat(): r, _, _ = sub(); [bpy.data.objects.remove(o, do_unlink=True) for o in list(bpy.data.objects) if o.name.startswith("water")]; props(r); return carry(bake(r))
def props(r):
    for a in range(7): t = a * TAU / 7; o = bx(f"bl{a}", T3(-4.42, math.cos(t) * .24, math.sin(t) * .24) @ E(R(0), 0, 0), (.02, .06, .18), "copper", 0); o.rotation_euler = (t - 1.57, .5, 0); o.parent = r
KS = 5.6 / 8.4                                                                                         # 잠수함 모형 → 실제 길이 비율
def torp(nm, M, k=1.0):
    """단순한 어뢰(특정 종류 아님): 앞 = +X"""
    X = M @ SC_(k); rod(nm + "b", X @ V((-.28, 0, 0)), X @ V((.22, 0, 0)), .042 * k, "leaf" if "leaf" in S.M else "uni", None, 20); nets(nm + "n", lambda p: ell(p, X @ T3(.22, 0, 0), (.085 * k, .042 * k, .042 * k)), X.translation + X.to_3x3() @ V((.22, 0, 0)) - V((.13, .13, .13)) * k, X.translation + X.to_3x3() @ V((.22, 0, 0)) + V((.13, .13, .13)) * k, "red", .006 * k); rod(nm + "t", X @ V((-.28, 0, 0)), X @ V((-.36, 0, 0)), .042 * k, "gun", .018 * k, 20)
    for x in (.12, -.05, -.20): rod(f"{nm}r{x}", X @ V((x - .006, 0, 0)), X @ V((x + .006, 0, 0)), .0445 * k, "steel", None, 20)
    for a in range(4): bx(f"{nm}f{a}", X @ E(45 + 90 * a, 0, 0) @ T3(-.325, 0, .050), (.030, .003, .032), "steel", 0)

LOW = V((.82, -.55, .42)).normalized()
# a) 맞은 순간: 물 위에서
CA, CA1 = ((9.6, -11.0, .75), (1.0, 0, 2.0), 30), ((8.3, -9.0, .62), (.8, 0, 2.25), 30)
def s_a(n=22):
    mv = carry(bake(cruiser())); sea(); fix()
    def an(p, i): u = i / 11; z = .34 * math.sin(math.pi * min(1, max(0, u))) ** .8; M = T3(0, 0, z) @ E(2.0 * math.sin(i * .9) * (1 - p), 1.2 * math.sin(i * .6), -24); mv(M); return dict(a=dict(wlA(M), hit=M @ V((CUT, -CB / 2, 0)), top=M @ V((1, 0, 5.4))), cam=mixc(CA, CA1, ease(p)))
    return loop(n, an, CA, a=dict(hz=HZ(CA)), sun=LOW, amb=.22, pow=3.2)
# b) 물속에서 올려다보기
CB_, CB1 = ((-5.5, -13.5, -8.2), (.0, .6, -2.9), 27), ((-3.6, -14.0, -8.8), (.6, .6, -3.0), 27)
def s_b(n=22):
    mc = carry(wet(bake(cruiser()))); ms = boat(); fix()
    def an(p, i): mc(T3(.8, 2.0, .05 * math.sin(i * .5)) @ E(1.5 * math.sin(i * .4), 0, -14)); M = T3(-1.0 + .9 * p, -2.6, -5.6 + .03 * math.sin(i * .4)) @ E(0, -3, 8) @ SC_(KS); ms(M); return dict(a=dict(sub=M @ V((0, 0, .6)), keel=V((.5, 1.4, -.7)), prop=M @ V((-4.5, 0, 0)), surf=V((0, 30, 0))), cam=mixc(CB_, CB1, p))
    return loop(n, an, CB_, sun=(.25, -.55, .55), amb=.34, pow=2.6)
# c) 빈 바다에 홀로 선 표적함
CC, CC1 = ((21.0, -28.0, 9.0), (.2, 0, 2.6), 30), ((16.0, -28.5, 6.6), (.2, 0, 2.6), 31)
def s_c(n=42):
    mv = carry(bake(cruiser())); sea(); fix()
    def an(p, i): M = T3(0, 0, .04 * math.sin(i * .3)) @ E(1.0 * math.sin(i * .25), .5 * math.sin(i * .17), 38); mv(M); return dict(a=dict(wlA(M), top=M @ V((1, 0, 5.6)), mid=M @ V((0, -1, 1))), cam=mixc(CC, CC1, p))
    return loop(n, an, CC, a=dict(hz=HZ(CC)), sun=V((.9, -.35, .5)), amb=.25, pow=3.0)
# d) 뱃머리 아래에서 올려다보며 훑기
CD, CD1 = ((11.6, -3.9, .55), (4.6, -.1, 2.1), 25), ((7.6, -7.4, .85), (1.2, 0, 2.35), 25)
def s_d(n=42):
    mv = carry(bake(cruiser())); sea(); fix()
    def an(p, i): M = T3(0, 0, .03 * math.sin(i * .3)) @ E(.8 * math.sin(i * .25), .4 * math.sin(i * .2), 0); mv(M); return dict(a=dict(wlA(M), bow=M @ V((8.9, 0, 1.3))), cam=mixc(CD, CD1, ease(p)))
    return loop(n, an, CD, a=dict(hz=HZ(CD)), sun=V((.75, -.75, .40)), amb=.21, pow=3.3)
# e) 물속 잠수함
CE, CE1 = ((10.6, -8.8, -.7), (.35, 0, 1.15), 33), ((7.6, -10.4, 1.9), (.1, 0, 1.15), 33)
def s_e(n=42):
    ms = boat(); fix()
    def an(p, i): M = T3(.25 * p, 0, .06 * math.sin(i * .22)) @ E(1.2 * math.sin(i * .2), 1.5 * math.sin(i * .15), 0); ms(M); return dict(a=dict(sail=M @ V((1.5, 0, 1.3)), bow=M @ V((3.9, 0, .1)), prop=M @ V((-4.5, 0, 0)), mid=M @ V((0, -.4, 0))), cam=mixc(CE, CE1, ease(p)))
    return loop(n, an, CE, sun=(.35, -.55, .85), amb=.24, pow=3.0)
# f) 잠수함 안: 숨죽인 두 사람
FACE = SU.FACE; crew = lambda nm, M, k, hat="hair", **w: person(nm, k, dict(hat=hat, hatc="xbl", top="xbl", bot="xbl", boot="boot", face="none", nape=-.1, cargo=False, **w), (), M)
CF, CF1 = ((-.55, -5.9, 1.52), (.0, 0, 1.36), 60), ((.25, -4.7, 1.42), (.02, 0, 1.38), 60)
def s_f(n=42):
    SU.cabin(-2.6, 2.6, 1.35, lamps=(0,)); SU.gauge("g1", -1.05, 1.27, 1.55, .17, 20); SU.gauge("g2", 1.10, 1.27, 1.62, .14, -50); SU.gauge("g3", .05, 1.27, 1.95, .11, 70); fix()
    def an(p, i):
        out = {}; sw = ss(i, 24, 28); br = .010 * math.sin(i * .45)
        M = T3(-.40, .05, br) @ FACE @ E(0, 0, 8 - 16 * sw); k = pose(head=(4, 3 * math.sin(i * .3), 10 * (1 - sw)), chest=(5, 0, 0), el=(.1, 1, -.4), er=(.1, -1, -.4), gl=(0, 0, 1), gr=(0, 0, 1)); q = crew("a", M, reach(k, M, hl=M @ V((.34, .15, 1.00)), hr=M @ V((.34, -.14, 1.00 + .01 * math.sin(i * 1.7)))), "cap"); face(q, nm="fa", **LK({**FACES["glare"], "mouth": "grit"} if i < 24 else {**FACES["shock"], "mouth": "o"}, .030 * (1 if i < 12 else -1 if i < 24 else .9), .0)); out["ha"] = q["head"]
        M = T3(.42, .0, -br) @ FACE @ E(0, 0, -8 + 14 * sw); k = pose(head=(2, -3 * math.sin(i * .27), -10 + 4 * sw), el=(.1, 1, -.4), er=(.1, -1, -.3), gl=(0, 0, 1), gr=(0, 0, 1)); q = crew("b", M, reach(k, M, hl=M @ V((.22, .35, 1.02)), hr=M @ V((.28, -.23, 1.24)))); face(q, nm="fb", **LK({**FACES["shock"], "mouth": "wob"}, -.030 if i < 14 else .028 if i < 24 else -.028, .004)); out["hb"] = q["head"]
        return dict(a=out, cam=mixc(CF, CF1, ease(p)))
    return loop(n, an, CF, a={}, sun=(-.55, -1, .55), amb=.17, pow=3.2)
# g) 어뢰 뒤를 따라 배 밑으로
CG, CG1 = ((-15.6, -.95, -1.55), (-9.0, .1, -1.25), 30), ((-4.35, -.62, -2.35), (-2.6, .05, -1.35), 26)
def s_g(n=21):
    mc = carry(wet(bake(cruiser()))); mc(T3(1.5, 0, 0) @ E(0, 0, 90)); fix()
    def an(p, i): u = p ** 1.25; x = -13.9 + 10.6 * u; P_ = V((x, -.02 + .05 * math.sin(i * .5), -1.62 + .04 * math.sin(i * .7))); torp("t", Matrix.Translation(P_) @ E(40 * i, -3, 0), 1.0); c = (x - 1.45 - .2 * p, -.50, P_.z + .30 - .26 * p); return dict(a=dict(nose=P_ + V((.3, 0, 0)), tail=P_ - V((.37, 0, 0)), keel=V((1.5, 0, -.6))), cam=(c, (x + 1.1, .06, P_.z + .26 + .14 * p), 36))
    return loop(n, an, CG, sun=(-.35, -.55, .75), amb=.30, pow=2.9)
# h) 두 동강
CH, CH1 = ((5.6, -15.8, 2.0), (-.6, 0, 1.75), 28), ((3.4, -14.6, 1.25), (-.7, 0, 1.55), 27)
def s_h(n=42):
    hv = halves(bake(cruiser())); mf, mb = carry(hv[1]), carry(hv[-1]); sea(); fix(); YW = 27
    def an(p, i):
        t = i / 12; k = ease(t / .30); up = .55 * math.sin(math.pi * min(1, t / .75)); a = 15 * k * .55 + 17 * ease((t - .25) / 2.6); sk = 1.55 * ease((t - .8) / 2.9); g = .10 * k + .55 * ease(t / 2.8); B_ = E(0, 0, YW); pv = T3(CUT, 0, -.3); pi = T3(-CUT, 0, .3); rl = 5 * ease((t - .5) / 2.5)
        MF = B_ @ T3(g, 0, up - sk) @ pv @ E(rl, -a, 0) @ pi; MB = B_ @ T3(-g, 0, up - sk) @ pv @ E(-rl, a * 1.06, 0) @ pi; mf(MF); mb(MB); return dict(a=dict(gap=B_ @ V((CUT, -CB / 2, 0)), bow=MF @ V((8.6, 0, 1.2)), st=MB @ V((-9, 0, .9)), cf=MF @ V((CUT, 0, 1)), cb=MB @ V((CUT, 0, 1)), w0=B_ @ V((5.5, -1.1, 0)), w1=B_ @ V((-6.5, -1.1, 0))), cam=mixc(CH, CH1, ease(t / 3.3)))
    return loop(n, an, CH, a=dict(hz=HZ(CH)), sun=V((.85, -.60, .42)), amb=.22, pow=3.3)
# i) 물속으로 내려가는 두 쪽
CI, CI1 = ((6.5, -21.5, -4.6), (.4, 0, -3.6), 28), ((-3.5, -21.0, -6.2), (.4, 0, -5.4), 28)
def s_i(n=42):
    hv = halves(bake(cruiser())); mf, mb = carry(hv[1]), carry(hv[-1]); ms = boat(); fix()
    def an(p, i):
        z = -2.4 - 4.2 * p; MF = T3(2.7 + .7 * p, -.4, z + .7) @ E(7 + 8 * p, -40 - 14 * p, 18) @ T3(-3.6, 0, 0); MB = T3(-2.3 - .7 * p, .9, z - .9) @ E(-9 - 6 * p, 36 + 17 * p, 10) @ T3(4.2, 0, 0); mf(MF); mb(MB); M = T3(2.2 - 1.6 * p, -4.6, -8.5 - 1.9 * p) @ E(0, 3, 168) @ SC_(KS * .62); ms(M); return dict(a=dict(cf=MF @ V((CUT, 0, .5)), cb=MB @ V((CUT, 0, .5)), bf=MF @ V((7, 0, 1)), sub=M @ V((0, 0, .5))), cam=mixc(CI, CI1, ease(p)))
    return loop(n, an, CI, sun=(.30, -.60, .80), amb=.27, pow=2.9)
# j) 길이 비교: 위는 순양함, 아래는 잠수함(같은 배율, 위에서 비스듬히)
CJ, CJ1 = ((9.0, -24.5, 15.0), (.0, -2.1, .3), 30), ((3.5, -25.5, 13.5), (.0, -2.1, .3), 30)
def s_j(n=21):
    mc = carry(bake(cruiser())); ms = boat(); sea(); fix()
    def an(p, i): u = hop(i, 2, 8, 1.2) if i >= 2 else 0; M = T3(0, .8, 0) @ E(0, 0, 62); mc(M); M2 = T3(1.9 - .5 * (1 - u), -4.2, .16) @ E(0, 0, 62) @ SC_(KS); ms(M2); return dict(a=dict(wlA(M), cb=M @ V((9.2, 0, .9)), cs=M @ V((-9.3, 0, .9)), sb=M2 @ V((4, 0, 0)), ss=M2 @ V((-4.4, 0, 0)), s0=M2 @ V((-3.6, -.35, -.2)), s1=M2 @ V((3.9, -.3, -.2))), cam=mixc(CJ, CJ1, p))
    return loop(n, an, CJ, a=dict(hz=HZ(CJ)), sun=V((.8, -.6, .62)), amb=.25, pow=3.1)
# k) 환호
CK, CK1 = ((.35, -4.9, .92), (.0, 0, 1.36), 58), ((-.15, -4.5, .98), (.0, 0, 1.38), 58)
def s_k(n=21):
    SU.cabin(-2.6, 2.6, 1.35, lamps=(0,), seed=4); SU.gauge("g1", -.98, 1.27, 1.9, .16, 60); SU.gauge("g2", 1.05, 1.27, 1.85, .14, 10); fix()
    def an(p, i):
        out = {}; a = abs(math.sin(i * .55))
        for j, (x, y, hat, s) in enumerate(((-.42, 0, "cap", 1), (.42, .02, "hair", -1), (.0, .75, "hair", 1))):
            b = abs(math.sin(i * .55 + j * .5)); M = T3(x, y, .10 * b + (.16 if j == 2 else 0)) @ FACE @ E(0, 0, 6 * s); k = pose(head=(-6, 7 * math.sin(i * .55 + j), 0), el=(0, 1, .0), er=(0, -1, .0), gl=(0, 0, 1), gr=(0, 0, 1)); L_, R_ = V((.12, .36, 1.48 + .10 * b)), V((.12, -.36, 1.48 + .10 * b)); q = crew(f"c{j}", M, reach(k, M, hl=M @ L_, hr=M @ R_), hat); face(q, nm=f"f{j}", **{**JOY, "mouth": ("O", "smile", "O")[j]}); out[f"h{j}"] = q["head"]
        return dict(a=out, cam=mixc(CK, CK1, p))
    return loop(n, an, CK, a={}, sun=(.55, -1, .70), amb=.27, pow=3.1)
# l) 구호 철판 셋이 박자에 맞춰 내려와 걸린다
CL_, CL1 = ((1.15, -9.3, 1.30), (.10, 0, 1.52), 50), ((-.75, -8.8, 1.48), (.10, 0, 1.52), 50)
def s_l(n=42):
    for a in range(9):
        for b in range(9): bx(f"wp{a}{b}", T3(-2.6 + .65 * a, .42, -.9 + .65 * b), (.318, .05, .318), ("hall", "hall", "xgr")[(a * 5 + b * 3) % 3], .02); SU.dots(f"wr{a}{b}", [(-2.6 + .65 * a + sx * .27, .36, -.9 + .65 * b + sz * .27) for sx in (-1, 1) for sz in (-1, 1)], .018, "steel", 6, 4)
    for s in (-1, 1): tube(f"pi{s}", [(s * 1.52, .22, -1), (s * 1.52, .22, 5)], [.085, .085], "blue" if s < 0 else "red", 14)
    for k, w in enumerate(("SHOT", "HIT", "SINK")):
        def g(w=w):
            bx("p", T3(0, 0, 0), (1.18, .06, .36), "gun", .05); bx("q", T3(0, -.055, 0), (1.10, .02, .29), "xbl", .02); [rod(f"r{sx}{sz}", (sx * 1.06, -.07, sz * .25), (sx * 1.06, -.10, sz * .25), .035, "brass", None, 10) for sx in (-1, 1) for sz in (-1, 1)]; txt("ONE " + w, T3(0, -.11, -.01), .47, "mustard", .035, "tx"); [rod(f"c{s}", (s * .8, 0, .34), (s * .8, 0, 3.6), .018, "steel", None, 6) for s in (-1, 1)]
        group(f"pl{k}", g)
    fix(); T0 = (0, 10.3, 20.6)
    def an(p, i):
        out = {}
        for k, t0 in enumerate(T0):
            d = i - t0 + 2.0; z = 1.97 - .84 * k; h = 2.6 * max(0, 1 - d / 2.0) ** 1.6 if d > 0 else 2.6; sw = 7 * math.exp(-max(0, d - 2) / 5) * math.sin((d - 2) * 1.0) if d > 2 else 0
            if d > 0: put(f"pl{k}", T3(0, -.05 - .25 * k * 0, z + h) @ E(sw, 0, 0))
            out[f"p{k}"] = V((0, -.2, z)); out[f"l{k}"] = V((-1.1, -.2, z + .25)); out[f"r{k}"] = V((1.1, -.2, z - .25))
        return dict(a=out, cam=mixc(CL_, CL1, ease(p)))
    return loop(n, an, CL_, a={}, sun=(.65, -1, .95), amb=.24, pow=3.2)
# m) 해 뜨는 바다
CM, CM1 = ((8.4, -3.7, .55), (1.0, .05, 1.12), 32), ((7.0, -4.6, .75), (1.0, .05, 1.16), 32)
def s_m(n=42):
    ms = boat(); sea(); fix(); PS = .21
    def an(p, i):
        M = T3(0, 0, .02 + .05 * math.sin(i * .22)) @ E(1.2 * math.sin(i * .2), 1.6 * math.sin(i * .16) - 1, 0); ms(M); out = {}
        for j, (x, y) in enumerate(((1.72, -.06), (1.38, .05), (1.06, -.05))):
            w = math.sin(i * .8 + j * 1.3); Mp = M @ T3(x, y, 1.315) @ E(0, 0, -24) @ SC_(PS); k = pose(head=(-4, 5 * w, 0), hl=(.06, .36, 1.10), hr=(.06, -.40, 1.72 + .06 * w), el=(0, 1, -.3), er=(0, -1, .1), gr=(0, 0, 1)); k["hr"] = (.06, -.42 + .14 * w, 1.75); q = crew(f"s{j}", Mp, k, ("cap", "hair", "cap")[j]); face(q, nm=f"f{j}", **JOY) if False else None; out[f"h{j}"] = q["head"]
        for k in range(12): out[f"wl{k:02d}"] = M @ V((-4.2 + 7.9 * k / 11, -.47 * (1 - max(0, (k - 8) / 3.2) ** 2) ** .5, 0))
        return dict(a=dict(out, sail=M @ V((1.5, 0, 1.3)), bow=M @ V((3.9, 0, 0))), cam=mixc(CM, CM1, p))
    return loop(n, an, CM, a=dict(hz=HZ(CM)), sun=V((.75, .35, .34)), amb=.33, pow=3.4)
def shot(f): KIT.clear(); FORM.clear(); return f()
SHOTS = {k: (lambda f=f: shot(f)) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i, j=s_j, k=s_k, l=s_l, m=s_m).items()}
if __name__ == "__main__": main(SHOTS)
