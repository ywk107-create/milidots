"""MD178 휴가 주머니 속 열쇠 3D(경험담 각색. 특정 부대 아닌 개략 생활관, 열쇠 보관 자리·관리 절차·무기고는 그리지 않는다. 계급·부대 표지 없음). 앞=+X(카메라 쪽), 화면 오른쪽=+Y.
샷: a 버스 맨 뒷자리에서 열쇠를 꺼내고 얼어붙는다 / b 뒤집힌 생활관(위에서) / c 전화 든 손·열쇠 든 손(아래에서) / d 이불 더미에서 혼자 우는 전화기 / e 버스를 등지고 전력 질주 / f 문 열고 등장(친구들 어깨 너머) / g 같이 찾던 사람의 수건에서 열쇠가 또 / h 열쇠 두 개와 얼굴 다섯 / i 탁자 위에 쏟아진 주머니 속 물건 / j 노을 버스, 이번엔 리모컨
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_keytrip.py <샷,…> px3/MD178 [장 번호,…]"""
from assets_px_habit import *
import assets_px_habit as HB
import assets_px_brush as BR
from assets_px_redream import kits
ME = dict(top="uni", bot="uni2", boot="boot", hat="cap", hatc="uni2", nape=-.1, face="none")                          # 휴가 나온 나
TE = lambda top, **k: dict(top=top, bot="uni2", boot="boot", hat="hair", nape=-.1, cargo=False, face="none", **k)
HP, P2, P3, P4 = TE("khaki"), TE("mustard"), TE("cream"), TE("blue")                                                   # 같이 찾던 사람·친구들
ST = dict(pel=(0, 0, .60), fl=(.50, .12, .12), fr=(.50, -.12, .12), kl=(1, .2, .6), kr=(1, -.2, .6)); WB = lambda f, m="wob": {**f, "mouth": m}
# ---------------- 소품 ----------------
def key_kit():
    """크게 그린 열쇠: 원점=쥔 손, 아래로 고리·열쇠·빨간 꼬리표가 매달린다(글자 없음)"""
    def g():
        tube("r", [(0, .036 * math.cos(a), -.045 + .036 * math.sin(a)) for a in (TAU * k / 18 for k in range(19))], [.0065] * 19, "steel", 7)
        nets("b", lambda p: np.maximum(np.abs(np.hypot(p[..., 1], p[..., 2] + .135) - .046) - .019, np.abs(p[..., 0]) - .013), (-.03, -.08, -.21), (.03, .08, -.06), "mustard", .006)
        rod("s", (0, 0, -.185), (0, 0, -.365), .0155, "mustard", None, 12); rod("c", (0, 0, -.195), (0, 0, -.215), .024, "mustard", None, 14)
        for k, (z, w) in enumerate(((-.350, .034), (-.318, .024), (-.288, .032))): bx(f"t{k}", T3(0, .012 + w, z), (.011, w, .0105), "mustard", .003)
        M = T3(.016, -.030, -.05) @ E(-24, 0, 0); tube("w", [tuple(M @ V(q)) for q in ((0, 0, 0), (.004, -.01, -.03), (0, 0, -.06))], [.006] * 3, "cream", 6); bx("g", M @ T3(0, 0, -.125), (.008, .040, .066), "red", .010); bx("g1", M @ T3(.0085, 0, -.140), (.002, .027, .034), "cream", .003); rod("g2", tuple(M @ V((-.01, 0, -.078))), tuple(M @ V((.011, 0, -.078))), .010, "steel", None, 10)
    group("key", g)
def key(h, sw=0.0, k=1.0, yaw=0.0): put("key", Matrix.Translation(V(h)) @ E(0, 0, yaw) @ E(sw, 0, 0) @ SC_(k)); return V(h) + (E(sw, 0, 0) @ V((0, 0, -.17))) * k
def remote_kit():
    def g():
        nets("b", lambda p: rbox(p, T3(0, 0, 0), (.022, .046, .150), .016), (-.04, -.07, -.18), (.04, .07, .18), "gun", .008); bx("s", T3(.0225, 0, .0), (.002, .036, .136), "asph", .004)
        for r in range(5):
            for c in range(3): rod(f"k{r}{c}", (.022, -.022 + .022 * c, .05 - .032 * r), (.030, -.022 + .022 * c, .05 - .032 * r), .0082, "cream" if r else ("blue", "leaf2", "mustard")[c], None, 10)
        rod("p", (.022, -.022, .108), (.031, -.022, .108), .013, "red", None, 12)
    group("rem", g)
def bus(shade=False):
    """시외버스 맨 뒷자리: 옆 창·뒤 창은 비워 두고 2D 하늘, 뒤로 멀어지는 길과 나무"""
    bx("bf", T3(1.5, 0, -.03), (3.2, 1.5, .03), "rust", 0); bx("ba", T3(2.0, 0, .004), (2.6, .27, .006), "asph", 0)
    for s in (-1, 1):
        bx(f"bw{s}", T3(1.5, s * 1.42, .44), (2.9, .05, .46), "cream", .01); bx(f"bt{s}", T3(1.5, s * 1.42, 2.28), (2.9, .05, .30), "cream", .01); bx(f"bb{s}", T3(1.5, s * 1.36, .92), (2.9, .05, .035), "teal", .01); [bx(f"bp{s}{k}", T3(-.55 + 1.3 * k, s * 1.40, 1.45), (.06, .06, .58), "cream", .01) for k in range(4)]
        rod(f"bh{s}", (-.6, s * .78, 2.13), (4.0, s * .78, 2.13), .022, "steel", None, 8)
        for k in range(6): x = .15 + .55 * k; tube(f"hs{s}{k}", [(x, s * .78, 2.12), (x, s * .78, 1.98)], [.012] * 2, "cream", 6); tube(f"hr{s}{k}", [(x, s * .78 + .06 * math.cos(a), 1.92 + .06 * math.sin(a)) for a in (TAU * j / 14 for j in range(15))], [.012] * 15, "mustard", 6)
    bx("bc", T3(1.5, 0, 2.62), (2.9, 1.5, .05), "paper", 0); bx("bl", T3(1.5, 0, 2.55), (2.4, .20, .03), "winl", .01)
    bx("r0", T3(-.62, 0, .52), (.05, 1.45, .55), "cream", .01); bx("r1", T3(-.62, 0, 2.42), (.05, 1.45, .18), "cream", .01); [bx(f"r2{s}", T3(-.62, s * 1.36, 1.6), (.05, .10, .75), "cream", .01) for s in (-1, 1)]; bx("r3", T3(-.56, 0, 1.06), (.08, 1.3, .03), "teal", .01)
    nets("bs", lambda p: rbox(p, T3(.02, 0, .46), (.30, 1.28, .11), .07) - .006 * vn(p / .07), (-.35, -1.4, .28), (.4, 1.4, .64), "teal", .026); [nets(f"bk{k}", lambda p, y=y: rbox(p, T3(-.32, y, .84) @ E(0, -8, 0), (.09, .245, .40), .08) - .006 * vn(p / .07), (-.55, y - .32, .35), (-.1, y + .32, 1.32), "blue" if k % 2 else "teal", .022) for k, y in enumerate((-1.04, -.52, 0, .52, 1.04))]
    bx("gd", T3(-60, 0, -1.25), (58, 60, .03), "leaf", 0); bx("rd", T3(-60, 0, -1.2), (58, 2.9, .03), "asph", 0); [bx(f"re{s}", T3(-60, s * 2.5, -1.165), (58, .07, .004), "cream", 0) for s in (-1, 1)]
    for c in range(3): group(f"tr{c}", lambda c=c: LD.pine(0, 0, 0, (3.4, 4.3, 3.8)[c], 60 + c, "leaf2"))
    group("dl", lambda: bx("d", T3(0, 0, -1.16), (1.1, .07, .004), "cream", 0)); group("gr", lambda: [rod("p", (0, 0, -1.2), (0, 0, -.55), .07, "cream", None, 8), bx("q", T3(0, 0, -.68), (1.4, .03, .11), "steel", .01)])
def scenery(i, v=.55):
    d = v * i; [put(f"tr{k % 3}", T3(-5 - (k * 3.1 + d) % 52, (1 if k % 2 else -1) * (4.6 + 1.5 * ((k * 7) % 5) / 4), -1.2)) for k in range(17)]; [put("dl", T3(-3 - (4.2 * k + d) % 50, 0, 0)) for k in range(12)]; [put("gr", T3(-3 - (2.85 * k + d) % 51, s * 3.1, 0)) for k in range(18) for s in (-1, 1)]
def bag(M):
    nets("bg", lambda p: smin(rbox(p, M @ T3(0, 0, .20), (.15, .20, .19), .09), rbox(p, M @ T3(.15, 0, .13), (.05, .13, .09), .05), .03) - .012 * vn(p / .06), M.translation - V((.4, .4, .1)), M.translation + V((.4, .4, .55)), "khaki", .016); [bx(f"bgs{s}", M @ T3(.135, s * .10, .28), (.03, .017, .12), "boot", .01) for s in (-1, 1)]; tube("bgh", [tuple(M @ V((.02, .07 * math.cos(a), .38 + .07 * math.sin(a)))) for a in (math.pi * k / 8 for k in range(9))], [.013] * 9, "boot", 7)
def gift(M): bx("gf", M @ T3(0, 0, .11), (.15, .17, .11), "red", .01); bx("gf1", M @ T3(0, 0, .11), (.153, .026, .113), "cream", .004); bx("gf2", M @ T3(0, 0, .11), (.026, .173, .113), "cream", .004); [nets(f"gf3{s}", lambda p, s=s: ell(p, M @ T3(0, s * .055, .255) @ E(28 * s, 0, 0), (.025, .060, .034)), M.translation + V((-.1, -.16, .18)), M.translation + V((.1, .16, .34)), "cream", .010) for s in (-1, 1)]
def busme(nm, k, L_=None, R_=None, f=None, M=None, **w): M = M or T3(.05, 0, 0); q = person(nm, reach(k, M, hl=L_, hr=R_), {**ME, "anchor": "pel", **w}, (), M); face(q, nm="f" + nm, **f); return q

# a) 첫 장면: 꺼냈더니 열쇠
CA, CA1 = ((4.9, -.30, 1.50), (0, -.04, 1.33), 60), ((3.75, .05, 1.34), (0, -.07, 1.36), 60)
def s_a(n=40):
    bus(); key_kit(); bag(T3(.02, .78, .57) @ E(0, 0, -10)); gift(T3(.05, -.86, .57) @ E(0, 0, 8)); fix()
    def build(p, i):
        scenery(i); u = ss(i, -1.5, 3.5); tr = 1 if i >= 6 else 0; b = .006 * math.sin(i * 1.9); M = T3(.05, 0, b + .05 * math.sin(math.pi * min(1, max(0, (i - 5) / 4))))
        R_ = V((.26, -.34, .78)).lerp(V((.46, -.34, 1.36)), u) + V((0, .010 * math.sin(i * 2.6) * tr, .008 * math.sin(i * 3.1) * tr)); L_ = V((.34, .30, .86)).lerp(V((.30, .42, 1.16)), ss(i, 5, 8))
        k = pose(**ST, head=(-2 - 5 * tr, -4 * (1 - tr), -10 * u * (1 - ss(i, 16, 19)) + 2 * math.sin(i * 1.4) * tr), el=(.1, 1, -.4), er=(.1, -1, -.5), gl=(.3, 0, 1), gr=(.3, 0, 1)); lk = (-.028, .006) if i < 17 else (.0, .0) if i < 24 else (-.028 if (i // 5) % 2 else .0, .004)
        q = busme("me", k, M @ L_, M @ R_, LK(JOY if i < 5 else FACES["shock"] if i < 30 else WB(FACES["shock"]), *lk), M); K_ = key(q["hr"] + V((.05, 0, -.02)), 16 * math.sin(i * .85) * (1 - .5 * p), 1.25); return dict(a=dict(head=q["head"], key=K_), cam=mixc(CA, CA1, ss(i, 3, 12) * .8 + .2 * p))
    return loop(n, build, CA, a=dict(hz=HZ(CA)), sun=(1.0, .22, .19), amb=.27, pow=3.0)

# b) 같은 시각 생활관: 다 뒤집는다
CB, CB1 = ((8.4, -.9, 6.4), (.05, 0, .92), 62), ((7.6, .7, 5.6), (.0, .0, .96), 62)
def s_b(n=38):
    BR.hall(); kits(); BR.kit(); fix(); rn = random.Random(4); FL = [(("f0", "f1", "f2", "helm", "cant", "boots", "f1", "f0")[k], rn.uniform(-.9, .9), rn.uniform(-1.25, 1.25), rn.uniform(0, 1), rn.uniform(-1, 1)) for k in range(8)]
    def build(p, i):
        out = {}
        for k, (g, x, y, ph, v) in enumerate(FL):                                                        # 던져 올린 물건들
            u = (i / 15 + ph) % 1; put(g, T3(x + .2 * v * u, y + .35 * v * (u - .5), .25 + 4.4 * u * (1 - u) * (1.1 + .25 * v)) @ E(200 * u * v, 320 * u, 90 * k))
        for k, (x, y, w) in enumerate(((.35, -.95, HP), (-.55, .62, P2))):                                # 모포를 번쩍번쩍
            a = math.sin(i * .9 + k * 2); M = T3(x, y, .03 * abs(a)) @ E(0, 0, -14 if k else 16); q = person(f"p{k}", pose(head=(-12, 10 * a, 12 * a), hl=(.26, .34, 1.28 + .30 * a), hr=(.26, -.34, 1.28 + .30 * a), el=(0, 1, -.2), er=(0, -1, -.2), gl=(0, 0, 1), gr=(0, 0, 1)), w, (), M); face(q, nm=f"f{k}", **LK(WB(FACES["shock"], "O" if a > 0 else "wob"), .02 * a, -.02)); c = (q["hl"] + q["hr"]) / 2; out[f"h{k}"] = q["head"]
            put(("f0", "f2")[k], Matrix.Translation(c + V((.14, 0, -.16))) @ E(25 * a, 20, 0) @ SC_(1.15))
        x = .95; y = 1.35 - .07 * i; M = T3(x, y, 0) @ E(0, 0, -72); k_ = walk(i / 9, .34, .18, 8, arm=.1); k_.update(hl=(.50, .22, 1.20), hr=(.50, -.22, 1.20), el=(0, 1, -.3), er=(0, -1, -.3)); q = person("bk", k_, P4, (), M); H_ = q["Mh"] @ SC_(q["U"]); put("bkt", H_ @ T3(0, 0, .30) @ E(180, 0, 0) @ SC_(1.02 / q["U"] * 1.25)); out["bk"] = q["head"]      # 양동이를 뒤집어쓰고 더듬더듬
        cr = .10 * math.sin(i * .7); M = T3(-.55 + cr, -.35, 0) @ E(0, 0, 155); q = person("cr", pose(hip=(62, 0, 0), chest=(10, 0, 0), head=(-20, 8 * math.sin(i), 0), hl=(.62, .22, .30), hr=(.62, -.22, .30), fl=(-.10, .14, .09), fr=(.10, -.14, .09)), P3, (), M); out["cr"] = q["head"]
        return dict(a=out, cam=mixc(CB, CB1, ss(i, 0, 37)))
    return loop(n, build, CB, sun=BR.SUN, amb=.23, pow=3.2)

# c) 나라면? 아래에서 올려다본 두 손
CC, CC1 = ((3.9, .55, .70), (0, .0, 1.30), 57), ((3.75, -.42, .82), (0, .0, 1.31), 57)
def s_c(n=42):
    bus(); key_kit(); phone_kit(); fix()
    def build(p, i):
        scenery(i, .5); s = math.sin(TAU * i / 21); g = max(-1, min(1, 1.8 * s)); b = .006 * math.sin(i * 1.9); M = T3(.05, 0, b); k = pose(**ST, head=(8, 6 * g, 16 * g), el=(.1, 1, -.5), er=(.1, -1, -.5), gl=(.3, 0, 1), gr=(.3, 0, 1)); L_ = V((.44, .38, 1.16 + .08 * max(0, g))); R_ = V((.44, -.38, 1.28 + .08 * max(0, -g)))
        q = busme("me", k, M @ L_, M @ R_, LK(WB(FACES["sad"], "wob" if abs(g) > .5 else "o"), .030 * g, .0), M); put("ph", Matrix.Translation(q["hl"] + V((.05, 0, .10))) @ E(0, 0, 90 - 12) @ E(0, 6 * g, 0) @ SC_(1.45)); K_ = key(q["hr"] + V((.05, 0, -.02)), 14 * math.sin(i * .8), 1.15); return dict(a=dict(head=q["head"], key=K_, ph=q["hl"] + V((0, 0, .1))), cam=mixc(CC, CC1, p))
    return loop(n, build, CC, a=dict(hz=HZ(CC)), sun=(1.0, -.24, .21), amb=.25, pow=3.1)

# d) 바닥 눈높이: 혼자 우는 전화기, 뒤에서는 아무도 모른다
CD, CD1 = ((7.0, -.55, .78), (.2, .0, 1.08), 62), ((6.4, .25, .70), (.2, .0, 1.07), 62)
def s_d(n=38):
    BR.hall(); kits(); BR.kit(); phone_kit(); nets("pl", lambda p: smin(ell(p, T3(2.35, -.25, .06), (.34, .62, .17)), ell(p, T3(2.10, .40, .08), (.30, .42, .22)), .12) - .035 * np.abs(vn(p / A_(.09, .12, .08)) - .5) - .01 * vn(p / .04), (1.7, -1.0, .0), (2.9, 1.0, .42), "blanket", .018); put("f1", T3(2.0, .62, .26) @ E(8, 12, 30)); put("cant", T3(2.45, .62, .12) @ E(70, 0, 30)); fix()
    def build(p, i):
        out = {}; r = i % 10 < 7; j = math.sin(i * 5) * r; P_ = Matrix.Translation(V((2.52, -.16 + .015 * j, .50 + .03 * abs(math.sin(i * 3)) * r))) @ E(7 * j, 0, 90) @ E(-18, 0, 0) @ SC_(1.75); put("ph", P_); out["ph"] = P_ @ V((0, 0, .03))
        for k, (x, y0, v, w, ph) in enumerate(((.45, -2.0, .105, HP, 0), (-.35, 2.0, -.095, P2, .4), (-1.05, -1.1, .05, P3, .2))):
            y = y0 + v * i; M = T3(x, y, 0) @ E(0, 0, 62 if v > 0 else -62); q_ = walk(i / 8 + ph, .38, .18, 10, arm=.1); up = .18 * math.sin(i * .8 + k); q_.update(hl=(.36, .30, 1.32 + up), hr=(.36, -.30, 1.32 - up), el=(0, 1, -.3), er=(0, -1, -.3), head=(0, 6 * math.sin(i * .7 + k), -38 if v > 0 else 38)); q = person(f"p{k}", q_, w, (), M); face(q, nm=f"f{k}", **LK(WB(FACES["shock"], ("O", "wob", "o")[k]), .024 * math.sin(i * .6 + k), .020)); out[f"h{k}"] = q["head"]; put(("f0", "f2", "f1")[k], Matrix.Translation((q["hl"] + q["hr"]) / 2 + V((.08, 0, -.12))) @ E(12 * math.sin(i), 8, 20 * k))
        return dict(a=out, cam=mixc(CD, CD1, p))
    return loop(n, build, CD, sun=(.75, -.85, .70), amb=.20, pow=3.3)

# e) 정류장에서 버스를 등지고 되돌아 뛴다
CE, CE1 = ((6.9, -1.25, .52), (0, .02, .98), 60), ((6.1, .75, .42), (0, .02, 1.00), 60)
def coach():
    """멀어지는 버스(상표 없음). 원점=뒤 범퍼 바닥, 앞이 -X"""
    bx("b", T3(-2.6, 0, 1.45), (2.6, 1.1, 1.05), "cream", .08); bx("s", T3(-2.6, 0, .95), (2.61, 1.11, .16), "red", .01); bx("s2", T3(-2.6, 0, .70), (2.61, 1.11, .06), "teal", .01); bx("w", T3(.005, 0, 1.92), (.02, .88, .36), "glass", .04); [bx(f"sw{s}", T3(-2.6, s * 1.10, 1.92), (2.3, .02, .32), "glass", .01) for s in (-1, 1)]; bx("bm", T3(.06, 0, .48), (.07, 1.1, .12), "gun", .03); [bx(f"l{s}", T3(.02, s * .88, 1.22), (.03, .11, .12), "red", .01) for s in (-1, 1)]; [rod(f"wh{s}{x}", (x, s * .88, .36), (x, s * 1.1, .36), .36, "gun", None, 18) for s in (-1, 1) for x in (-.8, -4.2)]; bx("pl", T3(.03, 0, .80), (.02, .25, .09), "mustard", .01); bx("rf", T3(-2.2, 0, 2.55), (1.2, .7, .10), "steel", .04)
def s_e(n=36):
    rn = random.Random(11); bx("rd", T3(-20, 0, -.03), (30, 2.3, .03), "asph", 0); h = lambda X, Y: -.05 + .10 * (LD.fb(X * .5, Y * .5, 4) - .3) + np.clip(np.abs(Y) - 3.2, 0, 9) * .10; h1 = lambda x, y: float(h(np.array([[x]], float), np.array([[y]], float))[0, 0]); [LD.ground(h, (-46, 9), (2.3, 26) if s > 0 else (-26, -2.3), "leaf", 150, 70, name=f"g{s}", cx=3, cy=s * 2.6) for s in (-1, 1)]
    for s in (-1, 1): bx(f"cb{s}", T3(-20, s * 2.32, .02), (30, .07, .07), "wall", .01)
    for c in range(3): group(f"tr{c}", lambda c=c: LD.pine(0, 0, 0, (4.2, 5.4, 4.8)[c], 60 + c, "leaf2"))
    for c in range(2): group(f"tf{c}", lambda c=c: LD.tufts("t", [(rn.uniform(-.4, .4), rn.uniform(-.25, .25), 0) for _ in range(9)], .30, ("leaf", "leaf2")[c], 9, 20 + c, (.1, .05), .018))
    group("dl", lambda: bx("d", T3(0, 0, .004), (.55, .06, .003), "cream", 0)); group("bus", coach); group("stp", lambda: (rod("p", (0, 0, 0), (0, 0, 2.5), .045, "steel", None, 10), rod("d", (-.02, 0, 2.3), (.03, 0, 2.3), .30, "blue", None, 24), bx("i", T3(.045, 0, 2.33), (.01, .14, .09), "cream", .02), bx("i2", T3(.050, 0, 2.36), (.01, .11, .035), "blue", .01), [rod(f"w{s}", (.035, s * .08, 2.22), (.055, s * .08, 2.22), .03, "cream", None, 10) for s in (-1, 1)], bx("b", T3(0, 0, 1.55), (.02, .2, .28), "cream", .01), bx("bn", T3(-.1, .75, .42), (.20, .55, .03), "wood", .01), [bx(f"bl{s}", T3(-.1, .75 + s * .42, .2), (.15, .03, .2), "gun", 0) for s in (-1, 1)])); key_kit(); fix()
    TR = [(-3.4 * k - 1, (1 if k % 2 else -1) * rn.uniform(4.2, 6.4), k % 3) for k in range(13)]; TF = [(rn.uniform(-14, 5), rn.choice((-1, 1)) * rn.uniform(2.55, 4.3), k % 2) for k in range(90)]
    def build(p, i):
        d = .17 * i; wr = lambda x, lo, L_: lo + (x - d - lo) % L_
        for x, y, c in TR: X = wr(x, -46, 46.5); put(f"tr{c}", T3(X, y, h1(X, y)))
        for x, y, c in TF: X = wr(x, -15, 20); put(f"tf{c}", T3(X, y, h1(X, y)))
        [put("dl", T3(wr(-2.4 * k, -40, 45.6), 0, 0)) for k in range(19)]; put("bus", T3(-3.6 - .62 * i, -.95, 0)); put("stp", T3(.6 - d, 2.05, .05))
        f = i / 7.5; kw = walk(f, .56, .26, 13, arm=.1); hop_ = .07 * abs(math.sin(TAU * f)); M = T3(0, 0, hop_) @ E(0, 0, 2); kw["head"] = (-15, 5 * math.sin(TAU * f), 0); kw = reach(kw, M, hr=M @ V((.34, -.46, 1.42 + .04 * math.sin(TAU * f * 2))), hl=M @ V((.34 * math.sin(TAU * f) + .1, .42, .92))); kw.update(er=(.1, -1, -.4)); q = person("me", kw, ME, (), M); face(q, nm="f", **LK({**FACES["shock"], "mouth": "O" if (i // 4) % 2 else "wob"}, 0, .004)); K_ = key(q["hr"] + V((.04, 0, -.02)), 34 * math.sin(TAU * f) , 1.2)
        B_ = M @ T3(-.24, .05, .55 + .05 * math.sin(TAU * f * 2 + 1)) @ E(10 * math.sin(TAU * f), 0, 180); bag(B_); return dict(a=dict(head=q["head"], key=K_, ft=V((.1, 0, .05)), bus=V((-3.6 - .62 * i, -.95, 1))), cam=mixc(CE, CE1, ss(i, 2, 35)))
    return loop(n, build, CE, a=dict(hz=HZ(CE)), sun=(.60, .95, .62), amb=.22, pow=3.3)

# f) 문이 벌컥: 친구들 어깨 너머로
CF, CF1 = ((5.4, .55, 1.95), (-.6, .0, 1.34), 62), ((4.9, -.10, 1.72), (-.6, .0, 1.34), 62)
def doorway():
    BR.hall(wins=((-2.1, .55), (2.1, .55)), beds=False); cabinet(-1.15, 0); cabinet(1.15, 1); bx("dw", T3(WX_ + .14, 0, 1.22), (.03, .56, 1.20), "winl", 0); [bx(f"df{s}", T3(WX_ + .20, s * .60, 1.24), (.12, .06, 1.26), "wood", .01) for s in (-1, 1)]; bx("dt", T3(WX_ + .20, 0, 2.52), (.12, .68, .07), "wood", .01); bx("dl", T3(WX_ + .46, .82, 1.20) @ E(0, 0, 38), (.34, .03, 1.18), "teal", .01); rod("dk", tuple(T3(WX_ + .46, .82, 1.1) @ E(0, 0, 38) @ V((.27, -.03, 0))), tuple(T3(WX_ + .46, .82, 1.1) @ E(0, 0, 38) @ V((.27, -.10, 0))), .035, "mustard", None, 12)
WX_ = W3.WX if "W3" in globals() else -2.55
def s_f(n=40):
    doorway(); kits(); key_kit(); [put(g, T3(x, y, 0) @ E(0, 0, a)) for g, x, y, a in (("f0", -.5, -1.0, 20), ("f1", .3, .95, 60), ("helm", .2, -1.15, 0), ("f2", -.9, .9, 10), ("boots", -.1, 1.25, 30))]; fix()
    def build(p, i):
        out = {}; u = ss(i, 0, 5); up = hop(i, 7, 12, 1.6) if i >= 7 else 0; pant = .016 * math.sin(i * 1.5); sh = ss(i, 24, 29); M = T3(-2.0 + 1.35 * u, 0, .05 * math.sin(math.pi * min(1, i / 6)) + pant); k = pose(hip=(6 * (1 - up), 0, 0), head=(-4 + 9 * sh, 6 * sh, 0), fl=(.12, .17, .09), fr=(-.10, -.17, .09), el=(.1, 1, -.3), er=(.1, -1, -.2), gl=(0, 0, 1), gr=(0, 0, 1))
        R_ = V((.20, -.34, .95)).lerp(V((.16, -.42, 1.60)), up); L_ = V((.10, .42, .95)).lerp(V((.10, .20, 1.50)), sh); q = person("me", reach(k, M, hl=M @ L_, hr=M @ R_), ME, (), M); face(q, nm="fm", **(WB(FACES["shock"], "O") if i < 24 else {**FACES["sad"], "mouth": "wob"})); out["head"] = q["head"]; out["key"] = key(q["hr"] + V((.05, 0, -.02)), 24 * math.sin(i * .9) * (1 - .6 * p), 1.3)
        for j, (x, y, w, a) in enumerate(((1.75, -.78, HP, 18), (1.95, .80, P2, -16), (.15, -1.05, P3, 30), (.05, 1.08, P4, -30))):
            tn = hop(i, 3 + j, 8 + j, 1.2) if i >= 3 + j else 0; dz = .06 * math.sin(math.pi * min(1, max(0, (i - 3 - j) / 4))); far = j > 1; yaw = (180 - a) if not far else (180 if y < 0 else -180) * (1 - .45) + (0); yaw = {0: 166, 1: 194, 2: 118, 3: -118}[j] + (1 - tn) * (70 if j % 2 else -70); M2 = T3(x, y, dz); c = person(f"c{j}", pose(head=(-3, 0, 0), hl=(.10, .36, 1.05 + .2 * tn), hr=(.10, -.36, 1.05 + .2 * tn), el=(0, 1, -.3), er=(0, -1, -.3)), {**w, "nape": -.19 if not far else -.1}, (), M2 @ E(0, 0, yaw)); out[f"c{j}"] = c["head"]
            if far: face(c, nm=f"fc{j}", **LK(WB(FACES["shock"], "o"), .03 if y < 0 else -.03, 0))
        return dict(a=dict(out, door=V((-2.4, 0, 1.4))), cam=mixc(CF, CF1, ss(i, 4, 34)))
    return loop(n, build, CF, sun=(.55, .85, .80), amb=.20, pow=3.0)

# g) 같이 찾던 사람이 땀을 닦으려고 수건을 꺼낸다 → 열쇠가 또
CG, CG1 = ((5.3, -.60, 1.62), (0, .02, 1.26), 60), ((4.6, .30, 1.42), (0, .07, 1.30), 60)
def s_g(n=50):
    BR.hall(wins=((-1.35, .60), (.95, .60)), beds=False); cabinet(-.20, 0); key_kit(); fix()
    def build(p, i):
        rl = ss(i, 2, 8) * (1 - ss(i, 24, 27)); pu = ss(i, 12, 21); sk = ss(i, 24, 27); MA = T3(-.05, -.35, 0) @ E(0, 0, 6); tr = .006 * math.sin(i * 2.6)
        k = pose(head=(4, 5 * math.sin(i * .5) * (1 - sk), 10 + 16 * sk), el=(.1, 1, -.4), er=(.1, -1, -.2), gl=(0, 0, 1), gr=(0, 0, 1)); q = person("a", reach(k, MA, hr=MA @ V((.06, -.28, 1.54 + .02 * math.sin(i * 1.3) * (1 - sk))), hl=MA @ V((.34, .10, 1.02))), {**ME, "hat": "hair"}, (), MA); face(q, nm="fa", **(LK({**FACES["sad"], "mouth": "smile"}, .0, -.01) if i < 23 else LK(FACES["shock"], .034, -.004))); k1 = key(q["hl"] + V((.06, 0, -.01)), 8 * math.sin(i * .7), .95)
        MB = T3(.02, .38, .0) @ E(0, 0, -6); H0, H1 = V((.16, -.30, .74)), V((.46, -.10, 1.05)); R_ = H0.lerp(H1, pu) + V((0, tr * sk, 0)); k = pose(chest=(-3 * rl, 0, 0), head=(-5 * rl + 7 * sk, -5 * rl, -4 - 10 * sk), el=(.1, 1, -.3), er=(.1, -1, -.5), gl=(0, 0, 1), gr=(.3, 0, 1)); b = person("b", reach(k, MB, hr=MB @ R_, hl=MB @ V((.10, .40, .90)).lerp(V((.16, .38, 1.28)), sk)), HP, (), MB)
        face(b, nm="fb", **(LK(FACES["glare"], -.03, 0) if i < 4 else {**FACES["sleep"], "mouth": "O"} if i < 11 else LK(JOY, -.016, 0) if i < 24 else LK(WB(FACES["shock"], "O" if i < 38 else "wob"), -.026, -.010))); T_ = b["hr"]; w = math.sin(i * .9)
        if pu > .05: nets("tw", lambda p: np.maximum(np.maximum(np.abs(p[..., 0] - T_.x - .05 - .020 * np.sin((p[..., 1] - T_.y) * 46 + i * .5)) - .012, np.abs(p[..., 1] - T_.y - .02 - .02 * w * (T_.z - p[..., 2]) / .2) - .050 - .16 * np.clip((T_.z - p[..., 2]) / .30, 0, 1)), np.abs(p[..., 2] - T_.z + .13 * pu) - .14 * pu), tuple(T_ - V((.1, .28, .32))), tuple(T_ + V((.16, .30, .06))), "snow", .012)
        k2 = V(T_)
        if i >= 19: dr = min(1, (i - 19) / 4); k2 = key(T_ + V((.11, -.02, -.02 - .10 * dr)), 30 * math.sin((i - 19) * .8) * max(.25, 1 - (i - 19) / 24), 1.15)
        return dict(a=dict(ha=q["head"], hb=b["head"], k1=k1, k2=k2), cam=mixc(CG, CG1, ss(i, 17, 29)))
    return loop(n, build, CG, sun=(.85, .55, .72), amb=.23, pow=3.2)

# h) 열쇠 두 개 너머로 얼굴 다섯
CH, CH1 = ((5.0, -.25, .80), (0, .0, 1.32), 60), ((4.5, .20, .92), (0, .0, 1.33), 60)
def s_h(n=38):
    BR.hall(wins=((-.0, .75),), beds=False); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith(("cb0", "cs0"))]; key_kit(); fix()
    def build(p, i):
        out = {}; s = ss(i, 9, 12); cl = math.sin(i * .75)
        for j, (y, w, g) in enumerate(((-.35, {**ME, "hat": "hair"}, 1), (.35, HP, -1))):
            M = T3(0, y, .012 * math.sin(i * 1.4 + j)) @ E(0, 0, 0); k = pose(head=(6, 0, g * 20 * (1 - s)), el=(.1, 1, -.5), er=(.1, -1, -.5), gl=(.3, 0, 1), gr=(.3, 0, 1)); h = V((.50, -g * .0 + (-.13 if j == 0 else .13) - y, 1.10)); k = reach(k, M, hl=M @ h if j == 0 else M @ V((.05, .36, .86)), hr=M @ h if j else M @ V((.05, -.36, .86))); q = person(f"p{j}", k, w, (), M); face(q, nm=f"f{j}", **LK(FACES["shock"] if s < .5 else {**FACES["sad" if j == 0 else "shock"], "mouth": ("wob", "o")[j]}, g * .032 * (1 - s), .0 if s < .5 else -.006)); H_ = q["hl"] if j == 0 else q["hr"]; out[f"k{j}"] = key(H_ + V((.07, 0, 0)), g * (10 + 14 * cl), 1.12); out[f"h{j}"] = q["head"]
        for j, (x, y, z, w, t0) in enumerate(((-.75, -.86, .22, P2, 12), (-.85, .0, .40, P3, 15), (-.75, .86, .22, P4, 18))):
            u = hop(i, t0, t0 + 6, 1.8) if i >= t0 else 0; M = T3(x, y, -1.3 + (1.3 + z) * u) @ E(0, 0, -10 * (y > 0) + 10 * (y < 0)); q = person(f"b{j}", pose(head=(8, 7 * math.sin(i * .6 + j), 0)), w, (), M); face(q, nm=f"g{j}", **LK(FACES["glare"] if i < t0 + 9 else {**FACES["tired"], "mouth": "wob"}, 0, -.022)); out[f"b{j}"] = q["head"]
        return dict(a=out, cam=mixc(CH, CH1, ss(i, 0, 34)))
    return loop(n, build, CH, sun=(.70, -.70, .75), amb=.24, pow=3.1)

# i) 다들 주머니를 뒤집었더니
CI, CI1 = ((6.9, -.60, 4.45), (.25, .0, 1.05), 60), ((6.2, .45, 4.1), (.30, .0, 1.06), 60)
def s_i(n=50):
    BR.hall(); key_kit(); remote_kit(); kit0(); kits(); nets("tb", lambda p: rbox(p, T3(.95, 0, .60), (.58, 1.15, .045), .04), (.3, -1.25, .5), (1.6, 1.25, .7), "wood", .026); [bx(f"tg{k}", T3(.95, -.92 + .46 * k, .6462), (.57, .006, .0015), "boot", 0) for k in range(5)]; [rod(f"tl{s}{x}", (x, s * .95, 0), (x, s * .95, .58), .05, "gun", None, 10) for s in (-1, 1) for x in (.55, 1.35)]
    group("spn", lambda: (nets("b", lambda p: np.maximum(ell(p, T3(0, .13, 0), (.045, .065, .022)), -ell(p, T3(0, .13, .016), (.036, .055, .020))), (-.07, .04, -.04), (.07, .22, .04), "steel", .007), tube("h", [(0, .07, 0), (0, -.05, .012), (0, -.20, .004)], [.010, .010, .016], "steel", 8)))
    group("sck", lambda: nets("s", lambda p: smin(cone(p, A_(0, 0, .0), A_(0, .17, .0), .052, .058), cone(p, A_(0, 0, 0), A_(.11, -.05, 0), .052, .042), .03) - .008 * vn(p / .03), (-.1, -.15, -.1), (.2, .26, .1), "red", .010)); group("sck2", lambda: nets("s", lambda p: np.maximum(cone(p, A_(0, .11, 0), A_(0, .17, 0), .064, .066), np.abs(p[..., 1] - .15) - .03), (-.1, .08, -.1), (.1, .22, .1), "cream", .010)); group("clp", lambda: [bx(f"c{s}", T3(0, 0, .014 * s) @ E(0, 0, 0) @ E(6 * s, 0, 0), (.014, .075, .010), "blue", .004) for s in (-1, 1)]); fix()
    IT = [("spn", .78, -.72, 20, 2, 1.35), ("sck", 1.20, -.62, 30, 5, 1.15), ("clp", .72, -.28, -40, 8, 1.4), ("spn", 1.28, .70, -60, 11, 1.35), ("or", 1.02, .82, 0, 14, 1.15), ("clp", 1.30, .30, 20, 16, 1.4), ("spn", .80, .48, 100, 18, 1.35), ("key", .88, -.02, 90, 0, .9), ("key", .98, .22, 60, 0, .9)]; PPL = ((-.25, -.86, HP), (-.42, -.28, {**ME, "hat": "hair"}), (-.42, .30, P2), (-.25, .88, P3))
    def build(p, i):
        out = {}; R0 = 26; rv = ss(i, R0 + 4, R0 + 8)
        for g, x, y, a, t0, s in IT:
            if i < t0: continue
            u = min(1, (i - t0 + 1) / 5); z = .66 + .02 + .75 * (1 - u) + .10 * abs(math.sin((i - t0) * .8)) * max(0, 1 - (i - t0) / 9) * (t0 > 0); X = -.1 + (x + .1) * u if t0 else x; put(g, T3(X, y, z + (.05 if g == "or" else 0)) @ E(0, 0, a) @ (E(0, 90, 0) if g == "key" else E(0, 0, 0)) @ SC_(s)); g == "sck" and put("sck2", T3(X, y, z) @ E(0, 0, a) @ SC_(s))
        if i >= R0: u = min(1, (i - R0 + 1) / 6); z = .70 + 1.0 * math.sin(math.pi * min(1, u)) * (1 - u) + .55 * rv * 0; P_ = T3(1.08, -.10 if 0 else -.02, z + .30 * (1 - u) + .02) @ E(0, 0, 14 + 300 * (1 - u)) @ E(0, -90 + 0, 0) @ SC_(1.9 * (1 + .10 * math.sin(math.pi * min(1, max(0, (i - R0 - 5) / 4))))); put("rem", P_); out["rem"] = P_ @ V((.03, 0, 0))
        for j, (x, y, w) in enumerate(PPL):
            a = math.sin(i * .7 + j * 1.7); M = T3(x, y, .012 * a) @ E(0, 0, -y * 12); k = pose(hip=(6, 0, 0), head=(3 - 3 * rv * (j != 3), 5 * a, -y * 20 * rv), el=(0, 1, -.3), er=(0, -1, -.3), hl=(.10, .34, .74), hr=(.10, -.34, .74), gl=(0, .5, -.6), gr=(0, -.5, -.6))
            if rv > .5 and j < 3: k.update(hl=(.20, .30, 1.34), hr=(.20, -.30, 1.34), gl=(0, 0, 1), gr=(0, 0, 1))
            q = person(f"p{j}", k, w, (), M); face(q, nm=f"f{j}", **(LK({**FACES["tired" if j % 2 else "sad"], "mouth": "wob"}, 0, -.03) if rv < .5 else LK(WB(FACES["shock"], "O"), .0, -.028) if j < 3 else LK({**FACES["sad"], "mouth": "smile"}, .030, .0))); out[f"h{j}"] = q["head"]
            if rv < .5 or j == 3: [nets(f"pk{j}{s}", lambda p, c=q["pel"] + V((.08, s * .24, -.02)): ell(p, Matrix.Translation(c) @ E(24 * s, 0, 0), (.035, .055, .095)) - .01 * vn(p / .03), tuple(q["pel"] + V((-.05, s * .24 - .13, -.16))), tuple(q["pel"] + V((.2, s * .24 + .13, .12))), "snow", .014) for s in (-1, 1)]
        return dict(a=out, cam=mixc(CI, CI1, ss(i, 20, 40)))
    return loop(n, build, CI, sun=BR.SUN, amb=.24, pow=3.2)

# j) 노을 버스: 이번엔 완벽해… 주머니가 또 묵직하다
CJ, CJ1 = ((4.6, 1.35, 1.20), (0, .0, 1.30), 58), ((3.75, .30, 1.34), (0, -.07, 1.35), 58)
def s_j(n=64):
    bus(); remote_kit(); bag(T3(.02, .80, .57) @ E(0, 0, -16)); fix()
    def build(p, i):
        scenery(i, .5); rx = 1 - ss(i, 20, 23); pu = ss(i, 29, 36); sk = 1 if i >= 35 else 0; b = .006 * math.sin(i * 1.9); M = T3(.05, 0, b + .05 * math.sin(math.pi * min(1, max(0, (i - 35) / 4)))); pt = .05 * math.sin(i * 1.3) * (1 if 11 <= i < 20 else 0); R_ = V((.24, -.36, .76 + pt)).lerp(V((.48, -.25, 1.04)), pu) + V((0, .010 * math.sin(i * 2.6) * sk, 0)); L_ = V((.12, .36, 1.40)).lerp(V((.34, .30, .86)), 1 - rx).lerp(V((.30, .42, 1.18)), sk)
        k = pose(**ST, chest=(-6 * rx, 0, 0), head=(-7 * rx + 3 * (1 - rx) * (1 - sk) - 4 * sk, 6 * rx * math.sin(i * .25), 8 * rx - 14 * (1 - rx) * (1 - sk) - 6 * sk), el=(0, 1, .1), er=(.1, -1, -.5), gl=(.2, 0, 1), gr=(.3, 0, 1)); f = {**FACES["sleep"], "mouth": "smile"} if i < 10 else LK(JOY, .0, .0) if i < 21 else LK(WB(FACES["sad"], "o"), -.012, -.026) if i < 34 else LK(FACES["shock"] if i < 50 else WB(FACES["shock"]), -.028 if i < 46 else .0, .004)
        q = busme("me", k, M @ L_, M @ R_, f, M); P_ = Matrix.Translation(q["hr"] + V((.06, 0, .10))) @ E(8 * math.sin(i * .9), 0, 8) @ SC_(1.35); pu > .15 and put("rem", P_); return dict(a=dict(head=q["head"], rem=q["hr"] + V((.06, 0, .12)), pk=M @ V((.24, -.36, .76))), cam=mixc(CJ, CJ1, ss(i, 16, 40)))
    return loop(n, build, CJ, a=dict(hz=HZ(CJ)), sun=(1.0, .27, .17), amb=.20, pow=3.4)

SHOTS = {k: (lambda f=f: HB.shot(f)) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i, j=s_j).items()}
if __name__ == "__main__": main(SHOTS)
