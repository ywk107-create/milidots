"""MD166 최악의 불침번 순번 3D(특정 부대가 아닌 개략 생활관. 근무 시간·인원·절차는 그리지 않는다). 앞=+X(카메라 쪽), 화면 오른쪽=+Y.
샷: a 침대 셋 위를 오가는 집게 / b 첫 번째(다들 자는데 혼자 선다) / c 한가운데(침대가 두 동강) / d 마지막(눕자마자 해가 뜬다) / e 수면 실험(늦게 재운 쪽·자꾸 깨운 쪽) / f 좋은 기분 병 둘 / g 집게가 여덟 번 콕콕 / h 세 사람이 한자리에
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_watch3.py <샷,…> px3/MD166 [장 번호,…]"""
from assets_px_birds import *
import assets_px_salute as SA
from assets_px_doll import reach
from assets_px_room import txt
from assets_px_face import face, FACES
import assets_px_face as AF
ss = lambda x, a, b: ease((x - a) / (b - a)); TAU = 2 * math.pi; SC_ = lambda k: Matrix.Scale(k, 4); A_ = lambda *v: np.array(v, float)
def mixf(a, b, u):
    """표정 a→b를 u(0~1)만큼 섞는다(눈꺼풀·눈동자·눈썹은 이어지고 입은 반에서 바뀐다)"""
    A, B = FACES[a], FACES[b]; m = lambda x, y: tuple(p + (q - p) * u for p, q in zip(x, y)); return dict(eL=m(A["eL"], B["eL"]), eR=m(A["eR"], B["eR"]), brow=tuple(m(x, y) for x, y in zip(A["brow"], B["brow"])), mouth=(A if u < .5 else B)["mouth"])
MOON = dict(sun=(.55, -.95, .85), amb=.13, pow=3.4)                                                       # 창으로 드는 달빛(왼쪽 앞)
def gobo(d, c, r=.34):
    """창살 빛: 공용 gobo 둘레에 큰 가림판을 더해 윗벽·바닥으로 빛이 새지 않게 한다"""
    AF.gobo(d, c, r); d = V(d).normalized(); M_ = Matrix.Translation(V(c) + d * 5) @ d.to_track_quat("X", "Z").to_matrix().to_4x4()
    for s in (-1, 1): bx(f"gc{s}", M_ @ T3(0, s * (r * 2 + 4.9), 0), (.02, 4, 8), "wood"); bx(f"gd{s}", M_ @ T3(0, 0, s * (r * 2.3 + 4.9)), (.02, 8, 4), "wood")
def fix():
    for o in list(bpy.data.objects): o["keep_"] = 1
def hop(x, a, b, k=1.9):
    """a~b에 튀어 오르며 자리 잡는 0~1"""
    u = max(0, min(1, (x - a) / (b - a))); return 1 + (k + 1) * (u - 1) ** 3 + k * (u - 1) ** 2

# ---------------- 방 ----------------
WX = -2.55                                                                                              # 뒷벽 앞면
MO = []
def room(wins=((0, .80),), sun=False, moon=True, x1=3.2, w=4.6):
    """마루·벽돌벽(아래는 청록 널)·창(가운데 y, 반폭)·천장 들보. 창밖은 판 하나(밤=남색, 아침=노랑)"""
    rn = random.Random(4); n = int((x1 - WX) / .30) + 1
    for i in range(n): bx(f"fl{i}", T3(WX + .15 + i * .30, 0, -.03 + rn.uniform(-.004, .004)), (.145, w, .03), ("wood", "khaki")[i % 5 == 2], .008)
    z0, z1 = 1.62, 2.72; SA.blocks("bw", WX, -w, w, 1.0, 4.3, .56, .27, ("wall",), 6, [(y - h, y + h, z0, z1) for y, h in wins], gap=.008, back="wall")
    bx("dd", T3(WX + .06, 0, .48), (.05, w, .48), "teal", .01); bx("dr", T3(WX + .11, 0, .98), (.07, w, .04), "cream", .01); [bx(f"dv{k}", T3(WX + .12, -w + .46 * k, .48), (.012, .016, .46), "cream", 0) for k in range(int(2 * w / .46) + 1)]
    for y, h in wins:
        if sun: bx(f"sk{y}", T3(WX - .55, y, 2.1), (.02, h + .7, 1.1), "winl", 0)
        else: MO.append((y, h))                                                                          # 밤 창밖은 비워 두고 2D에서 별하늘·달을 깐다
        for s in (-1, 1): bx(f"wv{y}{s}", T3(WX + .03, y + s * h, (z0 + z1) / 2), (.09, .05, (z1 - z0) / 2 + .05), "cream", .01)
        for z in (z0, z1): bx(f"wh{y}{z}", T3(WX + .03, y, z), (.10, h + .07, .05), "cream", .01)
        bx(f"wm{y}", T3(WX + .02, y, (z0 + z1) / 2), (.04, .025, (z1 - z0) / 2), "cream", .005); bx(f"wn{y}", T3(WX + .02, y, 2.17), (.035, h, .022), "cream", .005); bx(f"ws{y}", T3(WX + .16, y, z0 - .05), (.18, h + .12, .035), "wood", .01)
def cabinet(y, k=0, x=WX + .36):
    """관물대(뒷벽): 접은 옷·수통·상자"""
    bx(f"cb{k}", T3(x - .24, y, 1.0), (.02, .40, 1.0), "wood"); [bx(f"cs{k}{s}", T3(x, y + s * .40, 1.0), (.26, .022, 1.0), "wood") for s in (-1, 1)]; [bx(f"ch{k}{z}", T3(x, y, z), (.26, .40, .020), "wood") for z in (.05, .66, 1.30, 1.98)]; bx(f"cd{k}", T3(x + .25, y, .36), (.016, .37, .27), "khaki", .01); bx(f"cg{k}", T3(x + .275, y, .50), (.012, .08, .014), "steel", .003)
    for q, (dy, z, c, h) in enumerate(((-.19, 1.33, "uni", .09), (.17, 1.33, "uni2", .12), (-.16, 2.01, "blanket", .11), (.19, 2.01, "khaki", .08))): nets(f"cc{k}{q}", lambda p, dy=dy, z=z, h=h, q=q: rbox(p, T3(x + .02, y + dy, z + h), (.19, .155, h), .05) - .012 * vn(p / .05 + q), (x - .3, y - .42, z - .03), (x + .3, y + .42, z + .32), c, .020)
    for j in range(3): nets(f"cu{k}{j}", lambda p, j=j: rbox(p, T3(x, y - .24 + .24 * j, .98), (.17, .075, .24), .05) - .016 * vn(p / A_(.05, .05, .2) + j), (x - .24, y - .4, .7), (x + .24, y + .4, 1.28), ("uni", "uni2", "uni")[j], .022)
# ---------------- 침대·자는 사람 ----------------
HB = .58                                                                                                # 매트리스 윗면 높이
def bedx(nm, y, c="steel"):
    """머리를 뒷벽에 둔 철제 침대(발치가 카메라 쪽). x -2.0~.45"""
    for x, h in ((-2.02, 1.08), (.45, .76)):
        for s in (-1, 1): rod(f"{nm}l{x}{s}", (x, y + s * .43, 0), (x, y + s * .43, h), .032, c, None, 8)
        for z in (h, h - .24): rod(f"{nm}r{x}{z}", (x, y - .43, z), (x, y + .43, z), .026, c, None, 8)
        for q in range(4): rod(f"{nm}v{x}{q}", (x, y - .255 + .17 * q, h - .24), (x, y - .255 + .17 * q, h), .014, c, None, 6)
    bx(f"{nm}b", T3(-.78, y, .40), (1.22, .42, .035), c, .01); nets(f"{nm}m", lambda p: rbox(p, T3(-.78, y, .50), (1.19, .41, .085), .07) - .012 * vn(p / .09), (-2.05, y - .5, .36), (.48, y + .5, .64), "cream", .024)
    nets(f"{nm}p", lambda p: rbox(p, T3(-1.68, y, .70) @ E(0, 16, 0), (.26, .35, .085), .08) - .020 * vn(p / .09), (-2.05, y - .45, .52), (-1.34, y + .45, .92), "paper", .018)
def cover(nm, y, b=0.0, c="blanket", x0=-1.16, seed=3, flat=False):
    """덮은 이불: 가슴~발치. b=숨쉬기"""
    nets(nm, lambda p: smin(rbox(p, T3(-.35 if not flat else -.3, y, .655 + b * .5), (.80, .435, .075), .07), ell(p, T3(-.62, y, .68 + b), (.62, .30, .16 if not flat else .03)), .10) - .030 * np.abs(vn(p / A_(.20, .10, .12) + seed) - .5) - .010 * vn(p / .05), (-1.5, y - .52, .48), (.52, y + .52, .98), c, .022)
    bx(nm + "f", T3(x0 + .02, y, .755 + b * .8) @ E(0, 10, 0), (.10, .38, .022), "cream", .02)
SL = dict(top="cream", bot="uni2", hat="hair", nape=-.08, cargo=False)
def lie(nm, y, head=(0, 0, 0), up=0.0, face="none", dx=0.0, z=.0, top="cream", **kw):
    """머리를 벽 쪽에 두고 누운 사람. up=상체를 일으킨 각도°. 얼굴이 카메라를 보게 조금 세운다"""
    M = T3(-.98 + dx, y, .76 + z) @ E(0, -90 + 34 + up, 0) @ T3(0, 0, -.62)
    k = pose(head=(head[0] + 6, head[1], head[2]), hl=(.14, .25, .74), hr=(.14, -.25, .74), el=(.2, 1, -.3), er=(.2, -1, -.3), **kw); return person(nm, k, {**SL, "top": top, "face": face}, (), M, cut=())
def lids(q, j=0):
    """감은 눈 자리(2D에서 선을 그린다): e<번호>0~2"""
    return {f"e{j}{s}{k}": q["Mh"] @ (V((.240 - .010 * abs(k - 1), y + (k - 1) * .036, -.055 - .016 * (k == 1))) * q["U"]) for s, y in enumerate((.084, -.084)) for k in (0, 1, 2)}
# ---------------- 집게(불침번을 고르는 상상 속 기계) ----------------
def claw_kit():
    def hub(): rod("h0", (0, 0, .06), (0, 0, .30), .135, "red", .105, 20); rod("h1", (0, 0, .02), (0, 0, .08), .155, "mustard", None, 20); rod("h2", (0, 0, .30), (0, 0, .40), .05, "steel", None, 12); nets("h3", lambda p: np.linalg.norm(p - A_(0, 0, -.01), axis=-1) - .070, (-.09, -.09, -.1), (.09, .09, .09), "winl", .012); [rod(f"h4{k}", (.137 * math.cos(a), .137 * math.sin(a), .14), (.150 * math.cos(a), .150 * math.sin(a), .14), .018, "steel", None, 8) for k, a in enumerate(x * TAU / 8 for x in range(8))]
    group("hub", hub)
    def arm():
        P = [(.12, 0, .05), (.27, 0, -.03), (.33, 0, -.20), (.26, 0, -.36), (.15, 0, -.44)]
        for k, (a, b) in enumerate(zip(P, P[1:])): rod(f"a{k}", a, b, .034 - .003 * k, "steel", .031 - .003 * k, 10); nets(f"n{k}", lambda p, b=b, k=k: np.linalg.norm(p - A_(*b), axis=-1) - .038 + .003 * k, A_(*b) - .05, A_(*b) + .05, "steel", .012)
        rod("at", P[-1], (.10, 0, -.445), .026, "red", .020, 8)
    group("arm", arm)
def claw(x, y, z, op=0.0, sw=0.0, yaw=20, ztop=4.3):
    """op=벌림(0~1), sw=흔들림°"""
    M = T3(x, y, ztop) @ E(sw, 0, 0) @ T3(0, 0, z - ztop); put("hub", M @ E(0, 0, yaw)); rod("cb", M @ V((0, 0, .38)), M @ V((0, 0, ztop - z)), .020, "gun", None, 8)
    for k in range(3): put("arm", M @ E(0, 0, yaw + 120 * k) @ E(0, -24 * op, 0))
    return M.translation
def rail(): bx("rl", T3(-.75, 0, 3.9), (.06, 4, .06), "steel", .01)
def zzz(nm, p, t, k=1.0):
    """떠오르는 Z 셋"""
    for j in range(3):
        u = (t + j / 3) % 1; s = (.10 + .14 * u) * k; q = V(p) + V((.05, .22 * u + .05 * math.sin(6 * u + j), .06 + .58 * u)); txt("Z", Matrix.Translation(q) @ E(0, 0, 90 + 10 * math.sin(5 * u)), s * (1 if u < .85 else (1 - u) / .15 + .05), "screen", .02, f"{nm}z{j}")
Y3 = (-.98, 0, .98)

# a) 세 침대 위를 오가며 고르는 집게: 집게가 온 자리만 한쪽 눈을 뜬다
CA = ((4.5, 0, 4.25), (-1.0, 0, 1.13), 66)
def s_a(n=42):
    room(((-1.9, .55), (1.9, .55))); cabinet(0, 0); claw_kit(); rail(); [bedx(f"b{k}", y) for k, y in enumerate(Y3)]; gobo(MOON["sun"], (-.9, 0, 1.0), .72); fix()
    def build(p, i):
        PT = [(0, 0), (6, 0), (10, 1), (16, 1), (20, 2), (26, 2), (33, 1), (36, 1), (42, 0)]                 # (장, 침대): 머물렀다가 옮긴다
        for (a, u), (b, v) in zip(PT, PT[1:]):
            if a <= i <= b: f = u + (v - u) * ease((i - a) / (b - a)); vel = (v - u) * math.sin(math.pi * (i - a) / (b - a)) / (b - a); still = u == v; d = math.sin(math.pi * (i - a) / (b - a)) if still else 0; break
        y = -.98 + .98 * f; T = claw(-1.05, y, 2.05 - .24 * d, .25 + .75 * d, -vel * 60 + 1.5 * math.sin(i * .9), 20 + 3 * i); out = {}
        for k, yy in enumerate(Y3):
            near = max(0, 1 - abs(f - k) * 1.9); b = .012 * math.sin(TAU * p * 2 + k); wk = near > .35
            q = lie(f"s{k}", yy, (-4 * near, 0, (5 - 5 * k) + 7 * math.sin(i * 1.7) * near * wk), 5 * near, "none", 0, b); wk and face(q, nm=f"fx{k}", **mixf("sleepy", "shock", min(1, (near - .35) * 2.2))); cover(f"c{k}", yy, b, ("blanket", "teal", "blanket")[k], seed=k * 3 + 2); out[f"h{k}"] = q["head"]
            if not wk: out.update(lids(q, k))
        cy = y * .80; return dict(cam=((4.5, cy, 4.25), (-1.0, cy, 1.13), 66), a=dict(out, claw=T))
    return loop(n, build, CA, **MOON)

# b) 첫 번째: 다들 자는데 혼자 서서 꾸벅
CB, CB1 = ((5.6, -.60, 1.38), (.9, -.10, 1.02), 60), ((4.2, -.50, 1.28), (1.25, .0, 1.23), 60)                     # 앞에 크게 잘린 자는 사람 너머로 → 부러운 얼굴 확대
def torch(M): rod("t0", M @ V((0, 0, 0)), M @ V((0, 0, .20)), .034, "gun", None, 14); rod("t1", M @ V((0, 0, .20)), M @ V((0, 0, .27)), .036, "gun", .056, 16); rod("t2", M @ V((0, 0, .27)), M @ V((0, 0, .285)), .054, "winl", None, 16); rod("t3", M @ V((0, 0, .10)), M @ V((0, 0, .13)), .038, "red", None, 14)
def s_b(n=40):
    room(((0, .70),)); [cabinet(s * 1.95, k) for k, s in enumerate((-1, 1))]; [bedx(f"b{k}", y) for k, y in enumerate((-1.25, 1.05))]; gobo((.75, -.80, .55), (1.75, -.42, 1.0), .66)
    FZ = -.30; o0 = set(bpy.data.objects); bx("fb", T3(2.2, .1, .58), (.44, 1.25, .04), "wood", .01); nets("fm", lambda p: rbox(p, T3(2.2, .1, .69), (.43, 1.22, .08), .06) - .012 * vn(p / .09), (1.7, -1.2, .56), (2.7, 1.4, .84), "cream", .022); nets("fp", lambda p: rbox(p, T3(2.2, -.78, .84) @ E(6, 0, 0), (.33, .27, .08), .08) - .020 * vn(p / .09), (1.8, -1.15, .68), (2.62, -.42, 1.0), "paper", .016)
    nets("fk", lambda p: smin(rbox(p, T3(2.2, .55, .80), (.46, .78, .08), .08), ell(p, T3(2.2, .45, .84), (.36, .72, .13)), .10) - .032 * np.abs(vn(p / A_(.10, .22, .12) + 3) - .5) - .010 * vn(p / .05), (1.68, -.35, .62), (2.74, 1.45, 1.16), "teal", .018); bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - o0: o.matrix_world = T3(0, -.10, FZ) @ o.matrix_world
    fix()
    def build(p, i):
        out = {}; fq = person("fs", pose(head=(0, 0, 10), hl=(.20, .27, .84), hr=(.20, -.27, .84), el=(.1, 1, -.3), er=(.1, -1, -.3), grip=.3), {**SL, "face": "none"}, (), T3(2.2, .06, .97 + FZ + .012 * math.sin(TAU * p * 2)) @ E(90, 0, 0) @ T3(0, 0, -.62), cut=("legs", "boot0", "boot1")); face(fq, "sleep", nm="ff", mouth="smile", brow=((-.12, .05), (-.12, .05))); out["tgt"] = fq["head"]; cu = ss(i, 17, 26); dz = ss(i, 2, 10) - ss(i, 10, 12); jk = max(0, 1 - abs(i - 12) / 3)
        for k, yy in enumerate((-1.25, 1.05)):
            b = .016 * math.sin(TAU * p * 2 + k); q = lie(f"s{k}", yy, (0, 0, 6 - 12 * k), 0, "none", 0, b); cover(f"c{k}", yy, b, ("blanket", "teal")[k], seed=k * 3 + 2); out.update(lids(q, k)); zzz(f"z{k}", q["head"] + V((.15, -.12 if k else .0, .22)), p * 2 + k * .4, 1.25)
        M = T3(1.25, 0, .035 * jk); k = pose(hip=(2 + 4 * dz, 3 * math.sin(i * .25), 0), chest=(3 + 6 * dz, 0, 0), head=(2 + 30 * dz - 10 * jk, 7 * dz, 4 * math.sin(i * .3)), hr=(.30, -.56, 1.56 - .10 * dz + .05 * jk), er=(-.3, -1, -.9), gr=(.6, -.2, -.6), hl=(.06 + .05 * jk, .30 + .06 * jk, .84 + .10 * jk))
        q = person("g", k, dict(hat="hair", nape=-.1, face="none"), ("belt",), M); e = .40 + .56 * min(1, dz) - .40 * min(1, jk); lk = -.026 + .018 * ss(i, 30, 34); bl = max(0, 1 - abs(i - 30) / 2); face(q, "tired", eL=(1.18, e, .18 * (1 - jk * .8), 0, .004, .020), eR=(1.18, min(1, e + .10), .18 * (1 - jk * .8), 0, .004, .020), mouth="O" if jk > .4 else "wob") if i < 15 else face(q, **{**mixf("tired", "sad", ss(i, 15, 19)), "eL": (1.12, .12 + .8 * bl, .0, lk, -.016, .026), "eR": (1.12, .12 + .8 * bl, .0, lk, -.016, .026)})
        hv = (fq["head"] + V((.15, .0, .0)) - q["hr"]).normalized(); torch(Matrix.Translation(q["hr"]) @ hv.to_track_quat("Z", "Y").to_matrix().to_4x4() @ T3(0, 0, -.08)); m = lambda a, b: tuple(x + (y - x) * cu for x, y in zip(a, b)); return dict(cam=(m(CB[0], CB1[0]), m(CB[1], CB1[1]), 60), a=dict(out, head=q["head"], tor=q["hr"] + hv * .21))
    return loop(n, build, CB, sun=(.75, -.80, .55), amb=.14, pow=3.4)

# c) 한가운데: 꿈꾸다 말고 침대가 두 동강
CC2 = ((3.1, -.70, 1.75), (0, -.74, 1.00), 62)                                                          # 꿈꾸는 얼굴 확대에서 시작
CC, CC1 = ((7.0, 0, 3.5), (-.3, 0, 1.02), 62), ((4.35, -.42, 1.35), (-.1, -.60, 1.20), 62)
def halfbed(s):
    """가운데(y=0)에서 갈라지는 침대 반쪽. s=-1 머리 쪽, 1 발 쪽. 원점=바깥 다리 바닥. 부러진 면은 들쭉날쭉"""
    for x in (-.45, .45):
        rod(f"l{x}", (x, 0, 0), (x, 0, .98 if s < 0 else .74), .036, "steel", None, 10); rod(f"q{x}", (x, 0, .40), (x, -s * 1.24, .40), .030, "steel", .026, 8)
    for z in ((.96, .74) if s < 0 else (.72, .54)): rod(f"r{z}", (-.45, 0, z), (.45, 0, z), .028, "steel", None, 8)
    for q in range(3): rod(f"v{q}", (-.22 + .22 * q, 0, .42), (-.22 + .22 * q, 0, .95 if s < 0 else .71), .014, "steel", None, 6)
    bx("bd", T3(0, -s * .62, .44), (.44, .60, .035), "wood", .01); rn = random.Random(5 + s)
    for k in range(9): x = -.42 + .105 * k; L_ = rn.uniform(.05, .17); mesh(f"sp{k}", [(x - .05, -s * 1.21, .41), (x + .05, -s * 1.21, .41), (x + .05, -s * 1.21, .475), (x - .05, -s * 1.21, .475), (x + .02, -s * (1.21 + L_), .44)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (0, 3, 2, 1)], "khaki")
    nets("mt", lambda p: np.maximum(rbox(p, T3(0, -s * .60, .57), (.44, .66, .10), .07) - .012 * vn(p / .09), (-s * p[..., 1] - 1.21) + .05 * np.sin(p[..., 0] * 22) + .03 * np.sin(p[..., 0] * 51)), (-.55, min(0, -s * 1.3) - .1, .42), (.55, max(0, -s * 1.3) + .1, .74), "cream", .018); [rod(f"f{k}", (-.36 + .09 * k, -s * 1.19, .57 + .02 * (k % 3)), (-.36 + .09 * k, -s * (1.27 + .04 * (k % 2)), .56 + .05 * (k % 3)), .022, "snow", .008, 6) for k in range(9)]
def dream_kit():
    def cl(s):
        nets("cl", lambda p: np.maximum(smin(smin(ell(p, T3(0, -.38, .0), (.13, .34, .27)), ell(p, T3(0, .36, .02), (.13, .36, .28)), .06), smin(ell(p, T3(0, 0, .17), (.13, .36, .25)), ell(p, T3(0, .02, -.13), (.13, .42, .22)), .06), .06) - .006 * vn(p / .08), -s * p[..., 1] + .045 * np.sin(p[..., 2] * 26)), (-.18, -.8 if s < 0 else -.1, -.42), (.18, .1 if s < 0 else .8, .5), "snow", .020)
    group("dl", lambda: cl(-1)); group("dr", lambda: cl(1))
    def leg(): nets("m", lambda p: smin(ell(p, T3(0, 0, .12), (.13, .15, .17)), cone(p, A_(0, 0, .02), A_(0, 0, -.14), .07, .035), .05) - .012 * vn(p / .04), (-.2, -.2, -.25), (.2, .2, .34), "mustard", .012); rod("b", (0, 0, -.12), (0, 0, -.27), .024, "cream", None, 10); [nets(f"k{s}", lambda p, s=s: np.linalg.norm(p - A_(0, s * .026, -.29), axis=-1) - .036, (-.05, -.08, -.34), (.05, .08, -.24), "cream", .010) for s in (-1, 1)]
    group("leg", leg)
def s_c(n=44):
    room(((-1.75, .62), (1.75, .62))); cabinet(0, 0); dream_kit(); group("hl", lambda: halfbed(-1)); group("hr", lambda: halfbed(1)); gobo(MOON["sun"], (0, -.55, 1.0), .46); fix(); CR = 17
    def build(p, i):
        u = hop(i, CR, CR + 7, 2.4) if i >= CR else 0; wob = math.sin(i * 1.1) * max(0, 1 - (i - CR) / 20) * (i >= CR); a = 19 * u + 1.5 * wob; out = {}; pre = 1.2 * math.sin(i * 2.6) * ss(i, 11, 16) * (i < CR)
        put("hl", T3(0, -1.28, 0) @ E(-a + pre, 0, 0)); put("hr", T3(0, 1.28, 0) @ E(a - pre, 0, 0)); b = .014 * math.sin(i * .45) * (i < CR); dz = -.30 * u
        for k, (y, r, z) in enumerate(((-.98, 7, .70),)): W = T3(0, -1.28, 0) @ E(-a + pre, 0, 0) @ T3(0, 1.28, 0); nets("pw", lambda p: rbox(p, W @ T3(0, y, z) @ E(0, 0, r), (.34, .25, .085), .08) - .018 * vn(p / .09), W @ V((-.5, y - .35, .5)) - V((.05, .1, .1)), W @ V((.5, y + .35, .9)) + V((.05, .1, .1)), "paper", .018)
        up = hop(i, CR, CR + 6, 1.6) if i >= CR else 0                                                     # 자다가 → 벌떡 일으킨 상체. 머리 쪽=-Y
        M = T3(0, -.10, .84 + b + dz) @ E(90 - 62 * up, 0, 0) @ E(0, 0, 90 - 90 * 1) @ T3(0, 0, -.62)
        k = pose(head=(0, 0, 42 * up * 0 + (0 if i < CR else 5 * math.sin(i * 1.3) * max(0, 1 - (i - CR) / 18))), hip=(0, 0, 0), chest=(3, 0, 0), fl=(.05, .12 - .55 * up, .12 + .06 * up), fr=(.05, -.12 - .55 * up, .12), kl=(1, -.3, 0), kr=(1, -.3, 0), hl=(.20, .27 + .16 * up, .84 + .26 * up), hr=(.20, -.27 - .16 * up, .84 + .26 * up), el=(.1, 1, -.3), er=(.1, -1, -.3), gl=(0, .2, 1), gr=(0, -.2, 1), grip=.3)
        q = person("s", k, {**SL, "face": "none"}, (), M); face(q, "sleep", mouth="smile", brow=((-.12, .05), (-.12, .05))) if i < CR - 1 else face(q, **mixf("shock", "sad", ss(i, CR + 15, CR + 20)))
        for s in (-1, 1):                                                                                # 이불도 반으로 찢어진다
            W = T3(0, s * 1.28, 0) @ E(s * a - s * pre, 0, 0) @ T3(0, -s * 1.28, 0); y0, y1 = ((-.52, .02) if s < 0 else (.0, 1.18)); 
            if s < 0 and i >= CR: continue
            nets(f"bk{s}", lambda p: np.maximum(smin(rbox(p, W @ T3(0, .34, .76 + b), (.47, .88, .09), .08), np.minimum(ell(p, W @ T3(0, .04 + .2 * (i >= CR), .86 + b), (.40, .62, .25)), ell(p, W @ T3(0, .44, .88 + b), (.38, .24, .34)) if i < CR else 9.0), .10) - .032 * np.abs(vn(p / A_(.10, .22, .12) + 3) - .5) - .010 * vn(p / .05), (y0 - loc(p, W)[..., 1]) if s > 0 and i >= CR else -9.0) if s > 0 else loc(p, W)[..., 1] * 0 + 9.0, W @ V((-.55, -.62 if i < CR else -.05, .35)) - V((.05, .05, .25)), W @ V((.55, 1.24, 1.22)) + V((.05, .05, .25)), "teal", .020) if s > 0 else None
        g = .78 * (1.0 if i >= 3 else .3 + .23 * i); fl = .03 * math.sin(i * .5); DM = T3(.1, -.40, 1.80 + fl); sp = (i - CR) / 12 if i >= CR else 0                                       # 꿈 구름: 쩍 갈라져 떨어진다
        if sp < .95:
            for s, nm in ((-1, "dl"), (1, "dr")): put(nm, DM @ T3(0, s * (.0 + 1.3 * sp), -1.5 * sp * sp + .35 * sp) @ E(s * -70 * sp, 0, 0) @ SC_(g * (1 - .5 * max(0, sp - .4))))
            put("leg", DM @ T3(.20, 0 - .25 * sp, .02 + .6 * sp - 2.6 * sp * sp) @ E(20 * math.sin(i * .6) + 260 * sp, 0, 0) @ SC_(g))
            [nets(f"db{k}", lambda p, k=k: np.linalg.norm(p - A_(.1, -.66 - .05 * k, 1.50 - .11 * k + fl), axis=-1) - (.052 - .014 * k), (0, -1.0, 1.1), (.2, -.5, 1.66), "snow", .012) for k in range(2) if i < CR]
        v = ss(i, CR + 2, CR + 11); w = 1 - ss(i, 5, 13); cm = lambda k: tuple(x + (y - x) * v + (z - x) * w for x, y, z in zip(CC[k], CC1[k], CC2[k])); return dict(cam=(cm(0), cm(1), 62), a=dict(out, crk=V((.4, 0, .55)), head=q["head"], dream=DM.translation))
    return loop(n, build, CC, **MOON)

# d) 마지막: 베개에 닿자마자 해가 튀어나온다
CD0 = ((5.3, .10, 1.75), (-.3, .10, 1.40), 62)
CD, CD1 = ((7.4, 0, 2.05), (-.3, 0, 1.24), 62), ((5.3, -.50, 1.75), (-.3, -.50, 1.28), 62)
def sun_kit():
    def f():
        nets("sd", lambda p: ell(p, I4, (.12, .36, .36)) - .004 * vn(p / .05), (-.16, -.42, -.42), (.16, .42, .42), "mustard", .020)
        for k in range(12): a = k * TAU / 12; c, s = math.cos(a), math.sin(a); mesh(f"sr{k}", [(.0, .41 * c - .075 * s, .41 * s + .075 * c), (.0, .41 * c + .075 * s, .41 * s - .075 * c), (.0, .60 * c, .60 * s), (.06, .44 * c, .44 * s)], [(0, 1, 3), (1, 2, 3), (2, 0, 3), (0, 2, 1)], ("mustard", "lens")[k % 2])
        for s in (-1, 1): nets(f"se{s}", lambda p, s=s: ell(p, T3(.112, s * .12, .05), (.02, .028, .042)), (.08, s * .12 - .05, 0), (.15, s * .12 + .05, .11), "eye", .009); nets(f"sc{s}", lambda p, s=s: ell(p, T3(.105, s * .20, -.04), (.012, .045, .028)), (.08, s * .2 - .06, -.08), (.13, s * .2 + .06, .0), "red", .009)
        tube("sm", [(.122, -.07, -.06), (.126, -.035, -.10), (.127, 0, -.112), (.126, .035, -.10), (.122, .07, -.06)], [.010] * 5, "eye", 8)
    group("sun", f)
def s_d(n=42):
    o0 = set(bpy.data.objects); room(((0, 1.05),)); [cabinet(s * 1.95, k) for k, s in enumerate((-1, 1))]; sun_kit(); bx("sk2", T3(WX - .50, 0, 2.1), (.02, 1.75, 1.1), "winl", 0); SK = bpy.data.objects["sk2"]; NT = [o for o in bpy.data.objects if o.name.startswith(("mo", "st"))]; HT = 15
    for x, h in ((-1.25, 1.02),): pass
    for s in (-1, 1):
        for x in (-.42, .42): rod(f"bl{s}{x}", (x + .2, s * 1.22, 0), (x + .2, s * 1.22, .98 if s < 0 else .74), .034, "steel", None, 8)
        for z in ((.96, .76) if s < 0 else (.72, .54)): rod(f"br{s}{z}", (-.22, s * 1.22, z), (.62, s * 1.22, z), .026, "steel", None, 8)
    bx("bs", T3(.2, 0, .40), (.44, 1.22, .04), "steel", .01); nets("mt", lambda p: rbox(p, T3(.2, 0, .52), (.43, 1.18, .09), .07) - .012 * vn(p / .09), (-.3, -1.25, .38), (.7, 1.25, .66), "cream", .022); nets("bk", lambda p: rbox(p, T3(.2, .72, .68), (.45, .44, .09), .08) - .05 * np.abs(vn(p / A_(.10, .14, .10) + 3) - .5) - .012 * vn(p / .05), (-.35, .2, .5), (.75, 1.25, .9), "blanket", .020); nets("pw", lambda p: rbox(p, T3(.2, -.80, .70), (.33, .26, .085), .08) - .020 * vn(p / .09), (-.2, -1.2, .55), (.6, -.5, .86), "paper", .018); o1 = set(bpy.data.objects); gobo((.8, -.75, .8), (.1, -.35, 1.0), .48); GB = [o for o in bpy.data.objects if o not in o1]; fix()
    def build(p, i):
        [setattr(o, "hide_render", i >= HT) for o in GB]; d = ease(max(0, min(1, (i - 4) / (HT - 4))) ** 1.6) if i < HT else 1; SK.hide_render = i < HT; [setattr(o, "hide_render", i >= HT) for o in NT]; out = {}; b = .05 * max(0, 1 - abs(i - HT - 1) / 2)
        r = -64 * d + 3 * math.sin(i * 1.5) * max(0, 1 - (i - HT) / 7) * (i >= HT); M = T3(.22, .12 - .12 * d, .62 + .06 * d - b) @ E(-r, 0, 0)
        k = pose(pel=(0, 0, .12), head=(6 * (1 - d) * 2, 0, 0), chest=(6 * (1 - d), 0, 0), fl=(.36, .15 + .55 * d, .02 - .36 * (1 - d)), fr=(.36, -.10 + .55 * d, .02 - .36 * (1 - d)), kl=(1, .1, .6), kr=(1, -.1, .6), hl=(.26, .22, .16), hr=(.26, -.22, .16), el=(-.2, 1, -.3), er=(-.2, -1, -.3))
        cl = HT - 5 <= i < HT + 2; q = person("s", k, {**SL, "anchor": "pel", "face": "none"}, (), M); out.update(lids(q, 0)) if cl else face(q, "smug") if i < HT else face(q, **mixf("shock", "tired", ss(i, HT + 9, HT + 15)))
        if i >= HT:
            u = hop(i, HT, HT + 7, 2.6); put("sun", T3(WX + .55, .12, .75 + .90 * u) @ E(6 * math.sin(i * .5) + 2 * i, 0, 0) @ E(-2 * i, 0, 0) @ SC_(.95))
            for s in (-1, 1):                                                                            # 옆 동기들은 벌떡 일어나 기지개
                v = hop(i, HT + 2 + (s > 0), HT + 9, 2.2); z = -1.25 + 1.25 * v; w = math.sin(i * .5 + s); person(f"m{s}", pose(head=(-10, 6 * w, 0), hl=(.02, .52, 1.52), hr=(.02, -.52, 1.52), el=(0, 1, .2), er=(0, -1, .2), gl=(0, .2, 1), gr=(0, -.2, 1), hip=(0, 5 * w, 0)), {**SL, "top": ("khaki", "teal")[s > 0]}, (), T3(-1.35, s * 1.06, z + .42))
        return dict(a=dict(out, head=q["head"], sun=V((WX, 0, 2.15))), cam=tuple(tuple(x + (y - x) * ss(i, HT + 5, HT + 14) + (z - x) * (1 - ss(i, 5, HT - 1)) for x, y, z in zip(CD[k], CD1[k], CD0[k])) for k in (0, 1)) + (62,))
    return loop(n, build, CD, sun=(.8, -.75, .8), amb=.15, pow=3.3)

# e) 수면 실험: 왼쪽 늦게 재운 쪽, 오른쪽 자꾸 깨운 쪽
CE = ((3.3, .05, 5.3), (-.95, .05, 1.30), 55)
def s_e(n=44):
    room(((0, .62),)); claw_kit(); [cabinet(s * 1.75, k) for k, s in enumerate((-1, 1))]; [bedx(f"b{k}", y) for k, y in enumerate((-.68, .68))]; bx("dv", T3(-.7, 0, .72), (1.25, .025, .70), "paper", .01); [rod(f"dp{x}", (x, 0, 0), (x, 0, 1.46), .035, "steel", None, 10) for x in (-1.95, .55)]; bx("dt", T3(-.7, 0, 1.44), (1.27, .04, .03), "steel", .01)
    def book(): [bx(f"k{s}", T3(0, s * .125, .02) @ E(-14 * s, 0, 0), (.15, .12, .016), "red", .006) for s in (-1, 1)]; [bx(f"g{s}", T3(0, s * .12, .045) @ E(-14 * s, 0, 0), (.135, .108, .012), "cream", .004) for s in (-1, 1)]; [bx(f"n{s}{j}", T3(-.09 + .045 * j, s * .12, .060) @ E(-14 * s, 0, 0), (.006, .08, .002), "gun", 0) for s in (-1, 1) for j in range(5)]
    group("book", book); gobo(MOON["sun"], (-.9, 0, 1.0), .62); fix()
    def build(p, i):
        out = {}; d = ss(i, 24, 31); y = -.68                                                             # 왼쪽: 책을 보며 버티다가 늦게 눕는다
        q = lie("l", y, (-4 * (1 - d), 0, 4 * math.sin(i * .3) * (1 - d)), 10 + 14 * (1 - d), "none", .0, .02 * (1 - d)); d < .6 and face(q, "sleepy", nm="fl", look=(.02 * math.sin(i * .5), -.02)); cover("cl", y, .012 * math.sin(i * .4), "blanket", seed=2); d >= .6 and out.update(lids(q, 0)); out["hl"] = q["head"]
        bk = T3(-.22, y, .98 + .01 * math.sin(i)) @ E(0, 30, 0) @ SC_(1.25) if d < .3 else T3(.10, y + .1, .80) @ E(0, 0, 30); put("book", bk); d >= .6 and zzz("zl", q["head"] + V((.1, -.05, .25)), p * 2)
        ph = (i % 11) / 11; pk = max(0, math.sin(math.pi * min(1, ph / .55))) ** 2; wk = .18 < ph < .62; q = lie("r", -y, (-6 * wk, 0, 6 * math.sin(i * 2) * wk), 9 * pk, "none"); wk and face(q, "shock", nm="fr"); cover("cr", -y, .02 * pk, "teal", seed=5); out["hr"] = q["head"]      # 오른쪽: 집게가 자꾸 콕
        if not wk: out.update(lids(q, 1))
        out["claw"] = claw(-1.36, -y, 2.14 - .26 * pk, .1, 2 * math.sin(i), 20 + 4 * i); return dict(a=out)
    return loop(n, build, CE, **MOON)

# f) 좋은 기분 병 둘: 둘째 밤 뒤 줄어든 만큼만 정확히 내려간다
CF = ((6.9, .11, 1.62), (0, .11, 1.30), 58); JH = .95
def s_f(n=78):
    room(((0, .62),), sun=True); [cabinet(s * 1.75, k) for k, s in enumerate((-1, 1))]; bx("tb", T3(.75, 0, .30), (.42, 1.30, .05), "wood", .02); bx("tc", T3(.75, 0, .14), (.36, 1.20, .12), "khaki", .02); [bx(f"tl{k}", T3(1.175, -1.0 + .5 * k, .22), (.012, .012, .13), "gun", 0) for k in range(5)]
    for s in (-1, 1):                                                                                    # 병: 뒤쪽 반은 유리 띠, 앞은 비워 속이 보인다
        y = s * .66; rod(f"jb{s}", (.75, y, .35), (.75, y, .39), .36, "glass", None, 32); rod(f"jt{s}", (.75, y, .39 + JH), (.75, y, .43 + JH), .375, "glass", None, 32); bx(f"jl{s}", T3(.75, y, .47 + JH), (.30, .30, .035), "red", .02)
        for a in (80, 100, 260, 280): c, d_ = math.cos(R(a)), math.sin(R(a)); rod(f"jv{s}{a}", (.75 + .355 * c, y + .355 * d_, .39), (.75 + .355 * c, y + .355 * d_, .39 + JH), .014, "glass", None, 6)
        for k in range(11): z = .39 + JH * k / 10; rod(f"jm{s}{k}", (1.09, y + s * .20, z), (1.05, y + s * (.33 if k % 5 == 0 else .28), z), .009, "gun", None, 6) if 0 < k < 10 else None
    def ball(): nets("bl", lambda p: np.linalg.norm(p, axis=-1) - .070, (-.09,) * 3, (.09,) * 3, "mustard", .012); [nets(f"be{s}", lambda p, s=s: ell(p, T3(.064, s * .024, .012), (.010, .010, .014)), (.04, s * .024 - .02, -.01), (.09, s * .024 + .02, .035), "eye", .006) for s in (-1, 1)]; tube("bm", [(.066, -.022, -.016), (.069, 0, -.027), (.066, .022, -.016)], [.005] * 3, "eye", 6)
    group("ball", ball); fix(); R_ = .070; lay = [[(r * math.cos(a), r * math.sin(a)) for r, m_ in ((.285, 12), (.145, 6), (0, 1)) for a in ((j + .5 * (q % 2)) * TAU / m_ for j in range(m_))] for q in range(2)]; DZ = (JH - 2 * R_) / 10; NB = 11
    PTS = [(x, y, k * DZ + R_ + .003) for k in range(NB) for x, y in lay[k % 2] if x > -.06 or k == NB - 1]
    def build(p, i):
        out = {}; u = ease((i - 31) / 20)
        for s, drop_, col in ((-1, .12, "khaki"), (1, .31, "teal")):
            y = s * .66; lv = JH * (1 - drop_ * u); wob = math.sin(i * .9) * (31 <= i < 55) * .006
            for j, (bx_, by, bz) in enumerate(PTS):                                                     # 윗알부터 병 밑으로 빠진다: 전체가 함께 내려가고 바닥 아래는 사라진다
                z = bz - JH * drop_ * u
                if z < R_ * .6: continue
                put("ball", T3(.75 + bx_, y + by + wob, .39 + z) @ E(25 * math.sin(j * 1.7), 0, 18 * math.sin(j * 2.3) + 3 * math.sin(i * .35 + j)))
            rod(f"lv{s}", (1.12, y - .34, .39 + lv), (1.12, y + .34, .39 + lv), .012, "red", None, 8); sad = .5 + .5 * ss(i, 34, 52) * (1 if s > 0 else .25); w = math.sin(i * .22 + s)
            q = person(f"p{s}", pose(head=(4 + 15 * sad + 3 * w, 5 * w, -s * 8), chest=(4 + 7 * sad, 0, 0), hl=(.06, .26, .82), hr=(.06, -.26, .82)), {**SL, "top": col, "face": "none"}, (), T3(-.10, s * .66, .56)); face(q, nm=f"fx{s}", **mixf("sleepy", "sad", ss(i, 33, 48) * (1 if s > 0 else .45))); out[f"h{s > 0:d}"] = q["head"]; out[f"lv{s > 0:d}"] = V((1.12, y - s * .0, .39 + lv)); out[f"top{s > 0:d}"] = V((1.12, y, .39 + JH))
        return dict(a=out)
    return loop(n, build, CF, sun=(.7, .9, .7), amb=.16, pow=3.2)

# g) 집게가 하룻밤 여덟 번 콕콕(실험 이야기)
CG = ((4.3, .10, 2.35), (-1.0, .10, 1.31), 92)
def s_g(n=42):
    room(((-1.25, .55), (1.25, .55))); cabinet(0, 0); claw_kit(); bedx("b", 0); gobo((.9, -.75, .9), (-.9, .05, 1.15), .34); fix()
    def build(p, i):
        out = {}; ph = (i % 4) / 4 if i < 32 else 1; pk = (0, .75, 1, .4)[i % 4] if i < 32 else 0; wk = i >= 2; yw = 11 * math.sin(i * 1.9) * (i < 33); q = lie("s", 0, (-5, 7 * pk * (1 if (i // 4) % 2 else -1), yw), 8 + 12 * pk + 10 * ss(i, 32, 36), "none"); wk and (face(q, "shock") if pk > .5 else face(q, "glare", look=(0, .03)) if i < 33 else face(q, "tired")); cover("c", 0, .025 * pk, "teal", seed=5); not wk and out.update(lids(q, 0))
        out["claw"] = claw(-1.06, .0, 2.17 - .22 * pk + .25 * ss(i, 32, 38), .05, 3 * math.sin(i * 1.3), 20 + 5 * i); return dict(a=dict(out, head=q["head"]))
    return loop(n, build, CG, sun=(.9, -.75, .9), amb=.14, pow=3.4)

# h) 세 사람이 한자리에: 못 누운 사람·두 동강 난 침대·햇빛을 맞은 사람, 그 위를 도는 집게
CH = ((8.9, 0, 3.3), (-.75, 0, 1.38), 60)
def s_h(n=86):
    room(((1.16, .60), (-1.45, .50))); claw_kit(); rail(); sun_kit(); bx("sk3", T3(WX - .42, 1.16, 2.1), (.02, .80, .75), "winl", 0); Y = (-1.22, 0, 1.22); bedx("b0", Y[0]); bedx("b2", Y[2])
    def hb(s):                                                                                          # 길이대로 갈라진 가운데 침대 반쪽. 원점=바깥 다리 바닥(y), 안쪽 모서리가 바닥으로 떨어진다
        for x, h in ((-2.02, 1.08), (.45, .76)):
            rod(f"l{x}", (x, 0, 0), (x, 0, h), .032, "steel", None, 8)
            for z in (h, h - .24): rod(f"r{x}{z}", (x, 0, z), (x, -s * .46, z), .026, "steel", .018, 8)
            for q in range(3): rod(f"v{x}{q}", (x, -s * (.12 + .14 * q), h - .24), (x, -s * (.12 + .14 * q), h), .014, "steel", None, 6)
        bx("bd", T3(-.78, -s * .22, .40), (1.20, .22, .035), "wood", .01)
        for k in range(14): x = -1.9 + .172 * k; L_ = .05 + .10 * ((k * 5) % 3) / 2; mesh(f"sp{k}", [(x - .08, -s * .43, .37), (x + .08, -s * .43, .37), (x + .08, -s * .43, .435), (x - .08, -s * .43, .435), (x, -s * (.43 + L_), .40)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (0, 3, 2, 1)], "khaki")
        cut = lambda p: -s * p[..., 1] - .42 + .05 * np.sin(p[..., 0] * 24) + .03 * np.sin(p[..., 0] * 53); y0, y1 = sorted((s * .08, -s * .56))
        nets("mt", lambda p: np.maximum(rbox(p, T3(-.78, -s * .41, .50), (1.19, .41, .085), .07) - .012 * vn(p / .09), cut(p)), (-2.05, y0, .36), (.48, y1, .64), "cream", .020); nets("bk", lambda p: np.maximum(rbox(p, T3(-.25, -s * .41, .64), (.62, .45, .08), .07) - .03 * np.abs(vn(p / A_(.2, .1, .12) + 3) - .5) - .01 * vn(p / .05), cut(p) + .04), (-1.0, y0, .5), (.46, y1, .80), "teal", .020)
    group("h0", lambda: hb(-1)); group("h1", lambda: hb(1)); fix()
    def build(p, i):
        out = {}; a = 24 + .8 * math.sin(i * .5); f = .5 - .5 * math.cos(TAU * i / 43); y = Y[0] + (Y[2] - Y[0]) * f; out["claw"] = claw(-.85, y, 2.16 + .05 * math.sin(i * .6), .5 + .4 * math.sin(i * .4), -9 * math.sin(TAU * i / 43), 20 + 4 * i); near = [max(0, 1 - abs(f * 2 - k) * 1.6) for k in range(3)]
        put("h0", T3(0, -.56, 0) @ E(-a, 0, 0)); put("h1", T3(0, .56, 0) @ E(a, 0, 0))
        M = T3(.85, Y[0] + .24, 0); q = person("s0", pose(head=(8 + 8 * math.sin(i * .25) - 16 * near[0], 4 * math.sin(i * .2), 6 * near[1]), hr=(.36, -.15, 1.13), er=(-.3, -1, -.6), gr=(1, .3, .3)), dict(hat="hair", nape=-.1, face="none"), ("belt",), M); face(q, "tired", nm="f0"); torch(Matrix.Translation(q["hr"]) @ E(0, 38, 12) @ T3(0, 0, -.08)); out["h0"] = q["head"]; cover("c0", Y[0], 0, "blanket", seed=2, flat=True)
        q = person("s1", pose(head=(-4 * near[1], 0, 10 * math.sin(i * .35)), chest=(-4, 0, 0), fl=(.62, .13, .62), fr=(.62, -.13, .62), kl=(.3, .1, 1), kr=(.3, -.1, 1), hl=(.24, .40, .98), hr=(.24, -.40, .98), el=(0, 1, -.2), er=(0, -1, -.2), gl=(0, .2, 1), gr=(0, -.2, 1)), {**SL, "face": "none"}, (), T3(-.75, 0, -.22 + .012 * math.sin(i * .5)) @ E(0, -8, 0)); out["h1"] = q["head"]; face(q, "sad", nm="f1")
        q = lie("s2", Y[2], (-6 * near[2], 0, 5 * math.sin(i * .3)), 16, "none", 0, .01 * math.sin(i * .4)); cover("c2", Y[2], .008 * math.sin(i * .4), "blanket", seed=7); out["h2"] = q["head"]; face(q, "shock", nm="f2", mouth="wob"); put("sun", T3(WX + .20, 1.16, 2.16 + .02 * math.sin(i * .4)) @ E(6 * math.sin(i * .25), 0, 0) @ SC_(.82)); return dict(a=out)
    return loop(n, build, CH, sun=(.9, -.6, .8), amb=.15, pow=3.3)
def shot(f):
    KIT.clear(); MO.clear(); q = f(); an = q["anim"]; W_ = list(MO)
    def anim(i):
        o = an(i); W_ and o["a"].update(moon=V((WX - .5, W_[0][0] + .30 * W_[0][1], 2.36))); return o
    return dict(q, anim=anim)
SHOTS = {k: (lambda f=f: shot(f)) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h).items()}
if __name__ == "__main__": main(SHOTS)
