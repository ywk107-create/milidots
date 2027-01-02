"""큰 새 3D 부품: 에뮤(MD162)·임금펭귄(MD163). 한 번 만든 메시를 장마다 행렬로 찍어 낸다(사본이라 수십 마리도 가볍다). 앞=+X, 왼쪽=+Y.
  emu_kit() / emu(M, leg=φ|None, neck=(앞, 옆, 높이), look=(숙임°, 기울임°, 돌림°), lod=0)   키 약 1.8m. leg=0~1이면 달리기 박자, None이면 선 자세
  penguin_kit() / penguin(M, walk=φ|None, head=(숙임°, 기울임°, 돌림°), flap=(왼°, 오른°), medal=True)   키 약 .98m(크기는 M으로)
  둘 다 반환값: dict(head, eye, chest …)의 점. 준비(_kit)는 샷 함수 앞부분에서 한 번 부른다."""
from assets_px_people import *
KIT = {}
I4 = Matrix.Identity(4)
def keep(key, objs):
    """만든 물체들을 숨긴 원본으로 둔다"""
    bpy.context.view_layer.update(); KIT[key] = [(o.data, o.matrix_world.copy()) for o in objs if o]
    for o in objs:
        if o: o["keep_"] = 1; o.hide_render = True; o.hide_viewport = True
def group(key, fn):
    o0 = set(bpy.data.objects); fn(); keep(key, [o for o in bpy.data.objects if o not in o0])
_N = [0]
def put(key, M, only=None):
    for k, (me, W) in enumerate(KIT[key]):
        _N[0] += 1; o = bpy.data.objects.new(f"{key}{k}_{_N[0]:05d}", me); bpy.context.collection.objects.link(o); o.matrix_world = M @ W
def along(a, b, L_=None, up=(0, 1, 0)):
    """+Z가 a→b를 향하는 행렬. L_를 주면 그 길이에 맞춰 늘린다"""
    a, b = V(a), V(b); z = (b - a); n = z.length; z = z.normalized(); x = V(up).cross(z); x = x.normalized() if x.length > 1e-4 else V((1, 0, 0)); y = z.cross(x); R_ = Matrix((x, y, z)).transposed().to_4x4(); R_.translation = a; return R_ @ Matrix.Diagonal((1, 1, n / L_ if L_ else 1, 1))
def tube(name, P, rs, c, n=12):
    """점을 잇는 매끈한 관(목)"""
    P = [V(p) for p in P]; vs = []; u0 = V((0, 1, 0))
    for i, p in enumerate(P):
        d = (P[min(i + 1, len(P) - 1)] - P[max(0, i - 1)]).normalized(); w = d.cross(u0).normalized(); u = w.cross(d); vs += [p + (u * math.cos(a) + w * math.sin(a)) * rs[i] for a in (6.28318 * k / n for k in range(n))]
    fs = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(P) - 1) for k in range(n)]; return mesh(name, vs, fs + [tuple(range(n))[::-1], tuple(range(len(vs) - n, len(vs)))], c, True)
def shag(name, pts, c, L_=.20, w=.030, seed=1, jit=.35):
    """처진 깃: [(자리, 바깥 방향)]마다 뒤·아래로 늘어지는 뾰족한 잎"""
    rn = random.Random(seed); vs, fs = [], []
    for p, n in pts:
        p, n = V(p), V(n).normalized(); d = V((-.75, 0, -.75)); d = (d - n * d.dot(n) * .9 + V([rn.uniform(-jit, jit) for _ in range(3)])).normalized(); s = d.cross(n).normalized() * w * rn.uniform(.8, 1.3); l = L_ * rn.uniform(.7, 1.25); i = len(vs); q = p + n * .012
        vs += [q - s, q + s, q + d * l * .55 + s * .8 + n * .035, q + d * l * .55 - s * .8 + n * .035, q + d * l + n * .004]; fs += [(i, i + 1, i + 2, i + 3), (i + 3, i + 2, i + 4)]
    return mesh(name, vs, fs, c)

# ---------------- 에뮤 ----------------
HIP = .94
def emu_kit():
    A_ = lambda *v: np.array(v, float)
    def bodyf(p):
        d = ell(p, T3(.02, 0, 1.06) @ E(0, 8), (.43, .265, .275)); d = smin(d, ell(p, T3(-.33, 0, 1.00) @ E(0, -28), (.24, .185, .20)), .10); d = smin(d, cone(p, A_(.30, 0, 1.12), A_(.47, 0, 1.34), .165, .095), .09); return d
    def body():
        nets("eb", lambda p: bodyf(p) - .016 * vn(p / np.array([.10, .035, .06])), (-.75, -.42, .62), (.66, .42, 1.50), "wood", .020)
        rn = random.Random(3); P = []
        while len(P) < 620:
            a, b = rn.uniform(0, 6.283), math.acos(rn.uniform(-.85, 1)); n = V((math.sin(b) * math.cos(a), math.sin(b) * math.sin(a), math.cos(b))); q = np.array([(.0 + n.x * .9, n.y * .6, 1.05 + n.z * .6)], np.float32)
            for _ in range(14): g = np.array([(bodyf(q + np.eye(3)[k] * .01) - bodyf(q - np.eye(3)[k] * .01))[0] / .02 for k in range(3)]); q = (q - bodyf(q)[0] * g / max(1e-6, float(g @ g))).astype(np.float32)
            P.append((tuple(q[0]), tuple(g)))
        shag("es1", P[:360], "wood", .20, .030, 4); shag("es2", P[360:520], "khaki", .17, .024, 5); shag("es3", P[520:], "boot", .21, .028, 6)
    group("emu_body", body)
    def far(): nets("ef", lambda p: bodyf(p) - .03 * vn(p / np.array([.12, .05, .08])), (-.75, -.42, .62), (.66, .42, 1.50), "wood", .040)
    group("emu_far", far)
    def thigh():                                                                                       # 허벅지~발목: +Z 길이 .44
        nets("et", lambda p: smin(cone(p, A_(0, 0, -.02), A_(0, 0, .20), .135, .090), cone(p, A_(0, 0, .2), A_(0, 0, .40), .085, .040), .05) - .012 * vn(p / np.array([.03, .03, .08])), (-.2, -.2, -.2), (.2, .2, .5), "wood", .016)
    group("emu_thigh", thigh)
    def shank(): rod("ek", (0, 0, 0), (0, 0, .48), .034, "wall", .027, 9); nets("ekn", lambda p: ell(p, I4, (.046, .046, .050)), (-.07,) * 3, (.07,) * 3, "wall", .012); [rod(f"er{i}", (0, 0, .06 + i * .07), (0, 0, .075 + i * .07), .037, "wall", .034, 9) for i in range(6)]
    group("emu_shank", shank)
    def foot():
        for i, (a, l) in enumerate(((0, .22), (26, .17), (-26, .17))): c, s = math.cos(R(a)), math.sin(R(a)); nets(f"eo{i}", lambda p, c=c, s=s, l=l: cone(p, A_(0, 0, .012), A_(c * l, s * l, -.012), .034, .024), (-.06, -.15, -.06), (.28, .15, .07), "wall", .011); rod(f"ec{i}", (c * l, s * l, -.008), (c * (l + .05), s * (l + .05), -.022), .016, "gun", .004, 6)
    group("emu_foot", foot)
    def head():                                                                                        # 원점 = 뒤통수 아래(목 끝)
        sk = lambda p, g=0.: smin(ell(p, T3(.045, 0, .065), (.140 + g, .118 + g, .112 + g)), ell(p, T3(.13, 0, .035), (.090 + g, .070 + g, .060 + g)), .05)
        nets("eh", lambda p: sk(p) - .006 * vn(p / .03), (-.16, -.16, -.10), (.28, .16, .22), "blue", .010)
        bl = lambda p: smin(ell(p, T3(.215, 0, .030) @ E(0, 7), (.125, .056, .034)), ell(p, T3(.31, 0, .012), (.035, .036, .026)), .03)
        nets("ebl", lambda p: np.maximum(bl(p), .004 - p[..., 2] - .10 * (p[..., 0] - .2) + .012), (.08, -.1, -.05), (.37, .1, .09), "hair", .008); nets("ebu", lambda p: np.maximum(ell(p, T3(.20, 0, .012) @ E(0, 9), (.115, .050, .026)), p[..., 2] - .012), (.08, -.1, -.05), (.37, .1, .05), "gun", .008)
        for s in (1, -1):
            C = T3(.095, s * .088, .092); nets(f"ee{s}", lambda p, C=C: ell(p, C, (.050, .044, .052)), (.02, -.16, .02), (.17, .16, .17), "cream", .006); nets(f"ep{s}", lambda p, s=s: ell(p, T3(.122, s * .104, .088), (.027, .032, .032)), (.05, -.17, .03), (.18, .17, .15), "eye", .005); nets(f"eg{s}", lambda p, s=s: ell(p, T3(.142, s * .118 - .006, .101), (.010, .011, .010)), (.11, -.16, .07), (.17, .16, .13), "cream", .004)
            nets(f"el{s}", lambda p, C=C: np.maximum(ell(p, C, (.060, .054, .061)), .112 - p[..., 2] + .10 * (p[..., 0] - .09)), (.02, -.17, .07), (.18, .17, .18), "blue", .006)
        rn = random.Random(8); vs, fs = [], []
        for k in range(46):
            x, y = rn.uniform(-.09, .09), rn.uniform(-.055, .055); z_ = .065 + .112 * math.sqrt(max(0, 1 - ((x - .045) / .14) ** 2 - (y / .118) ** 2)); l = rn.uniform(.06, .13); i = len(vs); a = rn.uniform(0, 3.14); u, v = .010 * math.cos(a), .010 * math.sin(a); t = (x - .5 * l + rn.uniform(-.03, .03), y * 1.7 + rn.uniform(-.02, .02), z_ + l); vs += [(x - u, y - v, z_ - .02), (x + u, y + v, z_ - .02), t]; fs += [(i, i + 1, i + 2)]
        mesh("ehr", vs, fs, "hair")
    group("emu_head", head)
def foot_path(f, st=.42, S_=.40, lift=.34):
    """달리기 발 자리: (앞뒤, 높이, 발목 꺾임°)"""
    f %= 1
    if f < st: u = f / st; return S_ * (1 - 2 * u), 0.0, 0
    u = (f - st) / (1 - st); return -S_ + 2 * S_ * (u * u * (3 - 2 * u)), lift * math.sin(math.pi * u) ** .8 * (1.15 - .4 * u), 62 * math.sin(math.pi * min(1, u * 1.25))
def emu(M, leg=None, neck=(0, 0, 0), look=(0, 0, 0), lean=0.0, lod=0, stance=.12, nm="n"):
    """neck=(머리를 앞으로 내민 m, 옆 m, 높이 더하기 m). lean=몸 앞기울기°"""
    bob = 0 if leg is None else .045 * math.sin(4 * math.pi * leg + .6); B = M @ T3(0, 0, bob) @ T3(0, 0, HIP) @ E(0, lean) @ T3(0, 0, -HIP); put("emu_far" if lod else "emu_body", B)
    for s in (1, -1):
        hp = V((-.02, s * .125, HIP + .02 + bob))
        if leg is None: fx, fz, an = (.05 + s * stance * .5, 0, 0)
        else: fx, fz, an = foot_path(leg + (0 if s > 0 else .5))
        ft = V((fx, s * .10, .055 + fz)); kn, _ = bend(hp, ft, .44, .50, (-1, 0, .1)); kn = V(kn); put("emu_thigh", M @ along(hp, kn, .42)); put("emu_shank", M @ along(ft, kn, .48)); put("emu_foot", M @ Matrix.Translation(ft) @ E(0, an))
    b = V((.40, 0, 1.27)); h = V((.50 + neck[0], neck[1], 1.72 + neck[2])); c = V((.62 + .35 * neck[0], neck[1] * .25, 1.42 + .25 * neck[2])); Q_ = [b * (1 - u) ** 2 + c * 2 * u * (1 - u) + h * u * u for u in (k / 10 for k in range(11))]; Bi = T3(0, 0, bob); Bl = B
    W = [Bl @ q for q in Q_]; k = M.to_3x3().col[0].length; r = lambda u: (.105 - .050 * u) * k
    tube("nk1" + nm, W[:6], [r(i / 10) * (1.05 if i % 2 else .96) for i in range(6)], "wood"); tube("nk2" + nm, W[5:], [r(i / 10) * .98 for i in range(5, 11)], "blue")
    H = Matrix.Translation(W[-1]) @ (M.to_3x3() @ E(look[1], look[0], look[2]).to_3x3()).to_4x4() @ T3(-.02, 0, -.03); put("emu_head", H)
    return dict(head=H @ V((.06, 0, .07)), top=H @ V((.03, 0, .26)), bill=H @ V((.33, 0, .01)), body=M @ V((0, 0, 1.05)), H=H)

# ---------------- 임금펭귄 ----------------
def penguin_kit():
    A_ = lambda *v: np.array(v, float)
    def bf(p, g=0.0):
        d = ell(p, T3(.015, 0, .36), (.205 + g, .215 + g, .320 + g)); d = smin(d, ell(p, T3(.0, 0, .60), (.135 + g, .150 + g, .200 + g)), .09); return smin(d, cone(p, A_(-.10, 0, .14), A_(-.235, 0, .030), .085 + g, .020 + g), .06)
    def wv(z): return np.interp(z, (.02, .12, .30, .50, .64, .74), (.10, .165, .185, .165, .105, .0))
    def body():
        nets("pb", lambda p: bf(p) - .004 * vn(p / .03), (-.28, -.25, .0), (.26, .25, .84), "denim", .010)
        sf = lambda p, k, g: np.maximum(bf(p, g), np.maximum(np.abs(p[..., 1]) - wv(p[..., 2]) * k, .0 - p[..., 0]))
        nets("pw", lambda p: np.maximum(sf(p, 1.0, .010), p[..., 2] - .635 + .22 * np.abs(p[..., 1])), (-.02, -.25, .02), (.27, .25, .74), "snow", .009)
        nets("pk", lambda p: np.maximum(bf(p, .009), np.maximum(np.abs(np.abs(p[..., 1]) - wv(p[..., 2]) * 1.06) - .016, np.maximum(-p[..., 0] - .02, p[..., 2] - .60))), (-.03, -.25, .02), (.27, .25, .64), "hair", .008)   # 흰 배와 등 사이 검은 띠
        nets("py", lambda p: np.maximum(bf(p, .013), np.maximum(np.abs(p[..., 1]) - .115 + .25 * np.abs(p[..., 2] - .64), np.maximum(np.abs(p[..., 2] - .635) - .085 + .10 * np.sin(p[..., 1] * 60) * .12, -p[..., 0]))), (-.02, -.2, .50), (.24, .2, .76), "mustard", .008)
    group("pg_body", body)
    def head():                                                                                        # 원점 = 목 관절(z .76)
        hf = lambda p, g=0.: smin(ell(p, T3(.012, 0, .115), (.132 + g, .122 + g, .118 + g)), cone(p, A_(0, 0, -.06), A_(.005, 0, .05), .115 + g, .108 + g), .05)
        nets("ph", hf, (-.17, -.17, -.19), (.17, .17, .26), "hair", .009)
        for s in (1, -1):
            f = lambda p, s=s: np.sqrt(((p[..., 0] + .020 - .25 * (.07 - p[..., 2])) / .052) ** 2 + ((p[..., 2] - .055) / .098) ** 2) * .05 - .05
            nets(f"po{s}", lambda p, s=s: np.maximum(np.maximum(hf(p, .010), f(p)), .02 - s * p[..., 1]), (-.16, -.17, -.10), (.16, .17, .20), "mustard", .008)
            C = T3(.088, s * .070, .140); nets(f"pe{s}", lambda p, C=C: ell(p, C, (.036, .034, .038)), (.02, -.14, .07), (.16, .14, .21), "cream", .005); nets(f"pp{s}", lambda p, s=s: ell(p, T3(.108, s * .080, .138), (.021, .023, .025)), (.05, -.14, .08), (.17, .14, .20), "eye", .004); nets(f"pq{s}", lambda p, s=s: ell(p, T3(.124, s * .088 - .005, .149), (.008, .009, .008)), (.10, -.14, .12), (.16, .14, .18), "cream", .0035)
            nets(f"pl{s}", lambda p, s=s: np.maximum(cone(p, A_(.115, s * .014, .086), A_(.245, s * .004, .064), .020, .008), s * -p[..., 1]), (.08, -.05, .03), (.28, .05, .12), "copper", .005)
        nets("pbk", lambda p: smin(cone(p, A_(.10, 0, .105), A_(.235, 0, .082), .032, .014), cone(p, A_(.235, 0, .082), A_(.300, 0, .054), .014, .006), .012), (.05, -.05, .03), (.33, .05, .16), "gun", .006)
    group("pg_head", head)
    def flip(c, x): nets("pf", lambda p: smin(ell(p, T3(-.012, x, -.20) @ E(0, -4), (.070, .019, .205)), ell(p, T3(0, x * .5, -.02), (.055, .030, .055)), .03), (-.12, -.06, -.45), (.10, .06, .07), c, .009)
    group("pg_flip", lambda: flip("denim", 0))
    def foot():
        for i, a in enumerate((0, 24, -24)): c, s = math.cos(R(a)), math.sin(R(a)); nets(f"pt{i}", lambda p, c=c, s=s: cone(p, A_(-.02, 0, .020), A_(c * .125, s * .125, .002), .034, .020), (-.08, -.11, -.04), (.17, .11, .07), "gun", .009); rod(f"pc{i}", (c * .13, s * .13, .004), (c * .165, s * .165, -.008), .011, "steel", .003, 6)
    group("pg_foot", foot)
    def medal(): rod("pm0", (0, 0, 0), (0, .016, 0), .052, "mustard", None, 18); rod("pm1", (0, .014, 0), (0, .024, 0), .030, "cream", None, 14); bx("pm2", T3(0, .004, .060), (.026, .007, .034), "red", .004)
    group("pg_medal", medal)
def penguin(M, walk=None, head=(0, 0, 0), flap=(10, 10), medal=True, lean=0.0, hop=0.0, squash=1.0, bow=0.0):
    """flap=날개 벌림°(몸 옆 0 ~ 90). hop=뛴 높이 m, squash<1 납작. medal=오른 날개의 금색 표(실제 훈장·휘장 아님)"""
    w = 0 if walk is None else math.sin(2 * math.pi * walk); ro, yw = 7.5 * w, 7 * math.cos(2 * math.pi * walk) if walk is not None else 0; up = .018 * abs(w)
    B = M @ T3(0, .030 * w, hop + up) @ E(-ro, lean, yw) @ Matrix.Diagonal((1 / math.sqrt(squash), 1 / math.sqrt(squash), squash, 1)); put("pg_body", B)
    for s in (1, -1):
        l = 0 if walk is None else max(0, math.sin(2 * math.pi * walk + (0 if s < 0 else math.pi))); x = 0 if walk is None else .075 * math.cos(2 * math.pi * walk + (0 if s < 0 else math.pi)); put("pg_foot", M @ T3(.055 + x, s * .095, .022 + .065 * l + hop) @ E(0, 22 * l + (26 if hop > .02 else 0), s * 12))
        F = B @ T3(.0, s * .158, .665) @ E(s * flap[0 if s > 0 else 1], 0, 0) @ E(0, 0, 0) @ T3(0, s * .012, 0); put("pg_flip", F)
        if s < 0 and medal: put("pg_medal", F @ T3(.0, -.014, -.13) @ E(0, 0, 180) @ T3(0, .008, 0))
    H = B @ T3(.008, 0, .745) @ E(head[1] + ro * .9, head[0] - lean * .8, head[2] - yw * .9); put("pg_head", H)
    return dict(head=H @ V((0, 0, .12)), top=H @ V((0, 0, .25)), bill=H @ V((.30, 0, .05)), chest=B @ V((.2, 0, .45)), medal=B @ V((.0, -.24, .52)), H=H, B=B)

def s_test():
    S.terrain(); emu_kit(); penguin_kit()
    emu(T3(0, .75, 0) @ E(0, 0, -12)); emu(T3(-.6, -.1, 0) @ E(0, 0, -75), leg=.12, neck=(.12, 0, -.06), lean=6, look=(0, 0, 0)); penguin(T3(1.0, -.72, 0) @ E(0, 0, -8) @ Matrix.Scale(1.25, 4), flap=(14, 22)); cam = ((8.2, 0, 1.5), (0, .0, 1.05), 62); return dict(cam=cam, a=dict(hz=V((-90000, 0, 1.5))))
def s_zoom():
    S.terrain(); emu_kit(); penguin_kit(); emu(T3(0, .42, -.72) @ E(0, 0, -18)); penguin(T3(.9, -.34, .22) @ E(0, 0, 24) @ Matrix.Scale(1.1, 4), walk=.2); return dict(cam=((4.2, 0, 1.1), (0, 0, .85), 62), a=dict(hz=V((-90000, 0, 1.2))))
if __name__ == "__main__": main(dict(test=s_test, zoom=s_zoom))
