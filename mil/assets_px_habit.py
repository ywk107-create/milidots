"""MD176 엄마 전화에 관등성명을 댔다고? 3D(집·부엌·영화관·회의실·골목. 부대·계급 표지 없음, 혼내는 사람 없음). 앞=+X(카메라 쪽), 화면 오른쪽=+Y.
샷: a 소파에서 튀어 올라 차렷 / b 엄마 쪽 부엌 / c 입이 먼저 나간다(얼굴 확대) / d 풀밭에 나는 길 / e 영화관의 일주일 된 팝콘 / f 회의실의 같은 팝콘 / g 식탁 너머 울리는 전화 / h 친구와 발맞춤(아래에서) / i 거리의 열일곱 쌍(위에서) / j 오르골 두 개와 고양이
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_habit.py <샷,…> px3/MD176 [장 번호,…]"""
from assets_px_redream import *
import assets_px_redream as RD
from assets_px_pigwar import HZ
from px_wild_mat import WM
from px_food import FM
import assets_px_land as LD
S.M.update({k: c for k, (c, _) in {**FM, **WM}.items()})
ME = dict(top="red", bot="khaki", boot="cream", sole="khaki", hat="hair", nape=-.1, cargo=False, face="none")          # 휴가 나온 나(집에서는 양말)
OUT = {**ME, "boot": "boot"}; FR = dict(top="blue", bot="denim", boot="boot", hat="cap", hatc="mustard", cargo=False, face="none")
MOM = dict(top="teal", bot="plum", boot="cream", sole="khaki", hat="hair", nape=-.13, hair="gor", cargo=False, face="none")
LK = lambda f, dx, dz=0.: {**f, "eL": (*f["eL"][:3], dx, dz, f["eL"][5]), "eR": (*f["eR"][:3], dx, dz, f["eR"][5])}
JOY = dict(eL=(1.14, .0, .14, .0, .006, .030), eR=(1.14, .0, .14, .0, .006, .030), brow=((-.22, .034), (-.22, .034)), mouth="smile"); BUST = ("legs", "boot0", "boot1")
DAY = dict(sun=(.80, .78, .85), amb=.24, pow=3.2)
# ---------------- 소품 ----------------
def phone_kit():
    def g(): bx("b", T3(0, 0, 0), (.060, .014, .112), "steel", .012); bx("s", T3(0, -.0145, .004), (.050, .003, .094), "screen", .004); bx("s1", T3(0, -.018, .045), (.030, .002, .030), "mustard", .004); [rod(f"c{k}", (.022 * k, -.016, -.060), (.022 * k, -.021, -.060), .014, ("red", "leaf2")[k > 0], None, 12) for k in (-1, 1)]; bx("l", T3(-.030, .0145, .080), (.016, .004, .016), "steel", .003)
    group("ph", g)
def hear(q, s=-1):
    """귀에 댄 전화: s=-1 오른손(화면 왼쪽)"""
    put("ph", q["Mh"] @ SC_(q["U"]) @ T3(.045, s * .262, -.075) @ E(0, 22, 0) @ E(6 * s, 0, 180 if s > 0 else 0) @ E(0, 0, 34 * s) @ SC_(1.12))
def cat_kit():
    def body():
        nets("b", lambda p: smin(smin(ell(p, T3(-.03, 0, .15), (.145, .125, .155)), ell(p, T3(.03, 0, .26), (.095, .088, .13)), .06), smin(ell(p, T3(.10, .055, .035), (.060, .040, .036)), ell(p, T3(.10, -.055, .035), (.060, .040, .036)), .01), .03) - .005 * vn(p / .025), (-.22, -.18, -.01), (.20, .18, .42), "gor", .010)
        nets("w", lambda p: np.maximum(ell(p, T3(.055, 0, .22), (.085, .062, .11)) - .004 * vn(p / .02), .05 - p[..., 0]), (0, -.1, .08), (.17, .1, .36), "gorl", .009); tube("t", [(-.13, .05, .05), (-.14, .17, .04), (-.05, .24, .05), (.07, .22, .05)], [.032, .034, .032, .022], "gor", 10); tube("t2", [(-.05, .24, .05), (.02, .235, .05), (.085, .212, .05)], [.034, .031, .020], "bear", 10)
        [nets(f"s{k}", lambda p, k=k: np.maximum(ell(p, T3(-.03, 0, .15), (.150, .130, .160)), np.abs(p[..., 2] - .12 - .06 * k + .3 * np.abs(p[..., 1])) - .010), (-.2, -.16, .0), (.14, .16, .34), "bear", .010) for k in range(3)]
    def head():
        nets("h", lambda p: smin(ell(p, T3(0, 0, .02), (.125, .145, .118)), ell(p, T3(.08, 0, -.030), (.060, .070, .045)), .03) - .003 * vn(p / .02), (-.17, -.19, -.15), (.19, .19, .20), "gor", .009); nets("m", lambda p: ell(p, T3(.092, 0, -.036), (.058, .060, .040)), (.02, -.1, -.1), (.18, .1, .03), "gorl", .007); nets("n", lambda p: ell(p, T3(.150, 0, -.016), (.012, .018, .011)), (.12, -.04, -.05), (.18, .04, .02), "gorp", .005)
        for s in (1, -1): mesh(f"e{s}", [(.02, s * .045, .115), (.02, s * .140, .070), (-.03, s * .100, .095), (.0, s * .122, .225)], [(0, 1, 3), (1, 2, 3), (2, 0, 3), (0, 2, 1)], "gor"); mesh(f"ei{s}", [(.026, s * .064, .115), (.026, s * .124, .088), (.008, s * .117, .190)], [(0, 1, 2), (2, 1, 0)], "gorp"); [rod(f"k{s}{k}", (.12, s * .055, -.035 + .012 * k), (.13, s * .195, -.060 + .035 * k), .0032, "cream", None, 5) for k in range(3)]
        for k in (-1, 0, 1): bx(f"st{k}", T3(.088 - .012 * abs(k), .030 * k, .112) @ E(0, 42, 0), (.030, .006, .006), "bear", .003)
    def eye(): nets("w", lambda p: ell(p, T3(0, 0, 0), (.014, .034, .037)), (-.03, -.05, -.05), (.03, .05, .05), "white_", .006)
    def pup(): nets("w", lambda p: ell(p, T3(0, 0, 0), (.010, .016, .021)), (-.03, -.03, -.03), (.03, .03, .03), "eye", .004)
    group("ctb", body); group("cth", head); group("cte", eye); group("ctp", pup)
def cat(M, look=(0, 0), head=(0, 0, 0), wide=1.0, pup=1.0, blink=0.0):
    """앉은 고양이(높이 약 .58). look=눈동자(화면 오른쪽, 위), head=(숙임, 기울임, 돌림)"""
    put("ctb", M); H_ = M @ T3(.055, 0, .44) @ E(head[1], head[0], head[2]); put("cth", H_)
    for s in (1, -1): P_ = H_ @ T3(.112, s * .062, .026) @ E(0, -8, 22 * s) @ SC_(wide); put("cte", P_ @ Matrix.Diagonal((1, 1, max(.12, 1 - blink), 1))); blink < .6 and put("ctp", P_ @ T3(.010, look[0] * .016, look[1] * .016) @ SC_(pup))
    return H_ @ V((0, 0, .05))
def sofa(x=.62, c="teal", w=1.02):
    nets("sf0", lambda p: rbox(p, T3(x, 0, .30), (.40, w, .16), .07) - .008 * vn(p / .08), (x - .5, -w - .1, .08), (x + .5, w + .1, .55), c, .022); nets("sf1", lambda p: rbox(p, T3(x - .34, 0, .62) @ E(0, -10, 0), (.13, w, .36), .10) - .010 * vn(p / .09), (x - .62, -w - .1, .2), (x - .05, w + .1, 1.12), c, .022)
    for s in (1, -1): nets(f"sf2{s}", lambda p, s=s: rbox(p, T3(x, s * (w + .10), .40), (.42, .12, .27), .09) - .008 * vn(p / .08), (x - .55, s * (w + .1) - .2, .08), (x + .55, s * (w + .1) + .2, .78), c, .022); nets(f"sf3{s}", lambda p, s=s: rbox(p, T3(x + .06, s * .50, .50), (.33, .47, .085), .06) - .008 * vn(p / .07), (x - .35, s * .5 - .55, .36), (x + .5, s * .5 + .55, .66), c, .020); [rod(f"sl{s}{q}", (x + q, s * w, 0), (x + q, s * w, .16), .03, "wood", .04, 8) for q in (-.3, .3)]
def living(win=(.62, 1.72, 1.28, 2.62)):
    """집 거실: 벽지·창(밖은 2D 하늘)·커튼·액자·스탠드·깔개"""
    home(-3.3, 3.3, win); y0, y1, z0, z1 = win
    for s, y in ((-1, y0), (1, y1)): bx(f"wf{s}", T3(.02, y, (z0 + z1) / 2), (.06, .045, (z1 - z0) / 2 + .06), "cream", .01); nets(f"cu{s}", lambda p, y=y, s=s: np.maximum(np.abs(p[..., 0] - .12 - .035 * np.sin(p[..., 1] * 42)) - .016, np.maximum(np.abs(p[..., 1] - y - s * .13) - .17, np.abs(p[..., 2] - (z0 + z1) / 2 + .1) - (z1 - z0) / 2 - .22)), (.0, y + s * .13 - .2, z0 - .4), (.25, y + s * .13 + .2, z1 + .2), "mustard", .018)
    for z in (z0, z1): bx(f"wg{z}", T3(.02, (y0 + y1) / 2, z), (.07, (y1 - y0) / 2 + .06, .045), "cream", .01)
    bx("wm", T3(.01, (y0 + y1) / 2, (z0 + z1) / 2), (.03, .022, (z1 - z0) / 2), "cream", .004); bx("wn", T3(.01, (y0 + y1) / 2, 2.0), (.03, (y1 - y0) / 2, .020), "cream", .004); rod("cr", (.12, y0 - .4, z1 + .10), (.12, y1 + .4, z1 + .10), .022, "wood", None, 10)
    for k, (y, z, a, b, c) in enumerate(((-1.18, 1.92, .30, .22, "blue"), (-.52, 2.10, .19, .25, "leaf2"), (-.50, 1.55, .17, .13, "copper"))): bx(f"pf{k}", T3(.03, y, z), (.025, a, b), "wood", .01); bx(f"pi{k}", T3(.052, y, z), (.008, a - .05, b - .05), "paper", .003); nets(f"pj{k}", lambda p, y=y, z=z, a=a, b=b: np.maximum(np.maximum(np.abs(p[..., 1] - y) - a + .05, np.maximum(z - b + .05 - p[..., 2], p[..., 2] - z + .01 - .05 * np.sin(p[..., 1] * 16))), np.abs(p[..., 0] - .062) - .006), (.04, y - a, z - b), (.08, y + a, z + b), c, .012)
    nets("rug", lambda p: np.maximum(ell(p, T3(1.75, 0, 0), (1.05, 1.6, .05)) - .008 * vn(p / .03), -p[..., 2]), (.6, -1.7, -.01), (2.9, 1.7, .09), "blanket", .035); tube("rg", [(1.75 + .92 * math.cos(a), 1.42 * math.sin(a), .035) for a in (TAU * k / 40 for k in range(41))], [.028] * 41, "cream", 8)
def orange(): nets("o", lambda p: ell(p, T3(0, 0, 0), (.072, .072, .060)) - .002 * vn(p / .012), (-.09,) * 3, (.09,) * 3, "slaw2", .010); rod("s", (0, 0, .054), (0, 0, .068), .010, "leaf", None, 8); mesh("l", [(0, 0, .062), (.035, .016, .075), (.060, 0, .066), (.035, -.016, .075)], [(0, 1, 2, 3), (3, 2, 1, 0)], "leaf2")
def kit0(): phone_kit(); cat_kit(); group("or", orange)

# a) 소파에서 튀어 올라 차렷
CA, CA1 = ((7.2, -.55, 1.18), (.9, .0, 1.26), 62), ((5.7, -.15, 1.05), (1.1, -.02, 1.30), 62)
def s_a(n=40):
    living(); sofa(); kit0(); plant(.5, -1.75, 1.1); rn = random.Random(5); OR = [(rn.uniform(-.45, .45), rn.uniform(-1.05, 1.0), rn.uniform(1.0, 2.6), rn.uniform(-.5, 1.2), rn.uniform(0, 360)) for _ in range(9)]
    nets("bl", lambda p: smin(rbox(p, T3(.98, .55, .60) @ E(0, 18, 0), (.20, .36, .05), .045), rbox(p, T3(1.16, .55, .36), (.045, .34, .24), .04), .08) - .022 * np.abs(vn(p / A_(.09, .06, .12)) - .5), (.6, .1, .0), (1.4, 1.0, .8), "milk_" if "milk_" in S.M else "paper", .018); fix()
    def build(p, i):
        air = .30 * math.sin(math.pi * min(1, (i + 3.2) / 7.4)) if i < 4.4 else 0; sq = math.sin(math.pi * min(1, max(0, (i - 4) / 4))) * .5; sh = (i - 8) % 5 / 5 if 8 <= i < 30 else 1; pul = max(0, 1 - sh * 2.2) if 8 <= i < 30 else 0
        M = T3(1.42, 0, air + .018 * pul) @ E(0, 0, -6) @ Matrix.Diagonal((1, 1, 1 - .07 * sq + .025 * pul, 1)); leg = air / .30; oops = ss(i, 30, 33)
        k = pose(chest=(-7 + 4 * oops, 0, 0), head=(-9 - 5 * pul + 12 * oops, 0, 3 * math.sin(i * 2.1) * (1 - oops)), hl=(.02 + .10 * leg, .235 + .30 * leg, .80 + .32 * leg), el=(-.3, 1, -.1), er=(.1, -1, -.3), fl=(.10 * leg, .085 + .12 * leg, .09 + .02 * leg), fr=(-.12 * leg, -.085 - .10 * leg, .09 + .12 * leg), tl=(40 * leg, 8), tr=(40 * leg, 8), gl=(0, 0, -1)); k = reach(k, M, hr=M @ V((.05, -.42, 1.17)))
        q = person("me", k, ME, (), M); hear(q); f = {**FACES["shock"], "mouth": ("O" if pul > .15 or i < 8 else "o") if i < 30 else "wob"}; face(q, nm="f", **LK(f, .030 * oops, .012 * (1 - oops)))
        for j, (x, y, v, vy, a) in enumerate(OR):                                                        # 귤이 튀어 올랐다가 굴러 떨어진다
            t = (i + 2.5) / 12; z = .70 + v * 1.15 * t - 2.9 * t * t; fl_ = .07; xx, yy = .95 + x + .5 * t, y + vy * .35 * t
            if z < fl_: z = fl_ + abs(math.sin(i * .8 + j)) * .10 * max(0, 1 - t / 1.6)
            put("or", T3(xx if j % 3 else xx + .7 * min(1, t), yy if abs(yy) > .42 or z > 1.7 else math.copysign(.42 + .1 * (j % 2), yy), z) @ E(a + 40 * i * max(.0, 1 - t / 1.8), 30 * j, 0))
        jp = .16 * math.sin(math.pi * min(1, max(0, (i - 6) / 5))); c = cat(T3(.66, .98, .60 + jp) @ E(0, 0, -16), (-.9, .1 * math.sin(i)), (-4, 12 * ss(i, 20, 26), -14), 1.15, .75 if i > 5 else 1); return dict(a=dict(head=q["head"], ph=q["hr"], cat=c), cam=mixc(CA, CA1, ss(i, 7, 34)))
    return loop(n, build, CA, a=dict(hz=HZ(CA)), **DAY)

# b) 엄마 쪽: 부엌. 전화기를 귀에서 멀찍이
CB, CB1 = ((5.3, .75, 1.62), (.05, .02, 1.30), 60), ((4.6, .15, 1.48), (.0, -.02, 1.31), 62)
def kitchen():
    rn = random.Random(3); SA.blocks("kt", -1.05, -2.6, 2.6, .92, 2.2, .24, .24, ("tile",), 6, [], gap=.010, back="tile"); bx("kw", T3(-1.12, 0, 3.0), (.06, 2.7, .82), "paper", 0); bx("kf", T3(.5, 0, -.03), (2.2, 2.7, .03), "khaki", 0)
    bx("kc", T3(-.72, 0, .44), (.32, 2.6, .42), "cream", .01); bx("kt2", T3(-.70, 0, .89), (.37, 2.6, .035), "wood", .01); [(bx(f"kd{k}", T3(-.39, -2.2 + .74 * k, .46), (.014, .34, .34), "leaf2", .012), rod(f"kh{k}", (-.35, -2.3 + .74 * k, .70), (-.35, -2.1 + .74 * k, .70), .016, "steel", None, 8)) for k in range(7)]
    for z in (2.28,): bx(f"ks{z}", T3(-.90, 0, z), (.17, 2.2, .025), "wood", .01)
    for k, (y, r, c) in enumerate(((-1.25, .13, "blue"), (-.85, .10, "cream"), (-.50, .12, "slaw2"), (.55, .12, "teal"), (.95, .10, "red"), (1.35, .13, "mustard"))): rod(f"kb{k}", (-.90, y, 2.305), (-.90, y, 2.305 + r * 1.1), r * .6, c, r, 18)
    rod("st", (-.68, -.80, .925), (-.68, -.80, .96), .22, "gun", None, 20)
    def pot(): rod("p", (0, 0, 0), (0, 0, .24), .21, "red", .22, 24); rod("l", (0, 0, .24), (0, 0, .262), .225, "steel", None, 24); [tube(f"h{s}", [(0, s * .21, .17), (0, s * .29, .18), (0, s * .29, .13), (0, s * .21, .12)], [.016] * 4, "gun", 8) for s in (1, -1)]; rod("w", (0, 0, .255), (0, 0, .268), .195, "gravy", None, 22)
    group("pot", pot); group("lid", lambda: (rod("d", (0, 0, 0), (0, 0, .05), .22, "red", .12, 24), rod("k", (0, 0, .05), (0, 0, .10), .03, "gun", None, 10)))
    for k, (y, c) in enumerate(((.55, "ham"), (.72, "leaf2"), (.90, "slaw2"))): rod(f"jr{k}", (-.78, y, .92), (-.78, y, 1.16), .065, c, None, 14); rod(f"jl{k}", (-.78, y, 1.16), (-.78, y, 1.20), .070, "wood", None, 14)
def s_b(n=42):
    kitchen(); phone_kit(); group("bun", lambda: (nets("b", lambda p: ell(p, T3(-.02, 0, .285), (.105, .115, .095)) - .010 * np.sin(np.arctan2(p[..., 1], p[..., 2] - .285) * 5 + p[..., 0] * 40), (-.17, -.17, .15), (.13, .17, .42), "gor", .009), tube("t", [(.085 * math.cos(a) - .01, .095 * math.sin(a), .215) for a in (TAU * k / 20 for k in range(21))], [.022] * 21, "red", 8))); fix()
    def build(p, i):
        put("pot", T3(-.68, -.80, .96)); sh = i % 5 / 5 if i < 22 else 1; pul = max(0, 1 - 1.6 * sh) if i < 22 else 0; sm = ss(i, 24, 29); put("lid", T3(-.68, -.80, 1.225 + .05 * pul + .012 * abs(math.sin(i * 1.3))) @ E(6 * math.sin(i * 1.9), 0, 0))
        M = T3(.15, -.10 - .03 * pul, 0) @ E(3 * (1 - sm) + 2 * pul, 0, 8); P_ = M @ V((.30 - .10 * sm, .62 - .24 * sm, 1.36 - .17 * sm)); k = pose(chest=(-3, 5 * (1 - sm), 0), head=(2, 8 * (1 - sm) - 9 * sm, -12 * (1 - sm) + 7 * math.sin(i * .3) * sm), hr=(.34, -.34, 1.06 + .05 * math.sin(i * .7)), el=(0, 1, -.3), er=(0, -1, -.4), gl=(0, .2, 1), gr=(.4, 0, 1)); k = reach(k, M, hl=P_)
        q = person("mm", k, MOM, (), M); B_ = q["Mc"] @ SC_(q["U"]) if "Mc" in q else M
        nets("ap", lambda p: rbox(p, B_ @ T3(.150, 0, .02), (.018, .105, .145), .016) - .003 * vn(p / .03), np.array(tuple(B_ @ V((.15, 0, .02)))) - .34, np.array(tuple(B_ @ V((.15, 0, .02)))) + .34, "cream", .011); nets("ak", lambda p: rbox(p, B_ @ T3(.172, 0, -.035), (.010, .055, .045), .010), np.array(tuple(B_ @ V((.17, 0, -.03)))) - .14, np.array(tuple(B_ @ V((.17, 0, -.03)))) + .14, "slaw2", .009)
        h = q["hr"]; d = V((.25, -.18, 1)).normalized(); rod("la", h - d * .10, h + d * .36, .014, "steel", None, 8); nets("lb", lambda p: np.maximum(np.abs(np.linalg.norm(p - np.array(tuple(h + d * .38)), axis=-1) - .070) - .010, p[..., 2] - h.z - .41), np.array(tuple(h + d * .38)) - .1, np.array(tuple(h + d * .38)) + .1, "steel", .009)
        put("bun", q["Mh"] @ SC_(q["U"]) @ E(3 * pul, 0, 0)); v = q["hl"]; put("ph", Matrix.Translation(v + V((.02, -.015, .09))) @ E(-12 * (1 - sm) - 8 * pul, 0, 62 + 40 * sm) @ SC_(1.1)); f = LK(FACES["shock"], .032, .004) if i < 24 else LK(JOY, .020 * (1 - ss(i, 32, 36)), .0); face(q, nm="f", **f); return dict(a=dict(head=q["head"], ph=v + V((0, 0, .1)), pot=V((-.6, -.8, 1.35))), cam=mixc(CB, CB1, ss(i, 2, 34)))
    return loop(n, build, CB, **DAY)

# c) 얼굴 확대: 입이 먼저 나간다 → 두 손으로 막는다
CC, CC1 = ((3.5, -.55, .98), (1.4, .0, 1.29), 58), ((3.75, .30, 1.10), (1.4, .0, 1.30), 58)
def s_c(n=42):
    living((.52, 1.62, 1.28, 2.62)); sofa(); kit0(); fix()
    def build(p, i):
        M = T3(1.0, 0, 0) @ E(0, 0, 0); sh = i % 4; pul = (1, .55, .1, .3)[sh] if i < 21 else 0; cl = ss(i, 21, 23.5); wob = math.sin(i * 1.1) * .010 * cl
        k = pose(head=(-7 - 4 * pul + 9 * cl, 4 * math.sin(i * .8) * (1 - cl), 3 * math.sin(i * .5)), el=(.2, 1, -.6), er=(.2, -1, -.6), gl=(0, -.6, 1), gr=(0, .6, 1)); ear = V((.05, -.42, 1.17)); mo = V((.36, 0, 1.085 + wob))
        R_ = ear.lerp(V((.23, -.30, 1.10 + wob)), cl); L_ = V((.05, .33, .78)).lerp(V((.23, .30, 1.10 + wob)), cl); k = reach(k, M, hl=M @ L_, hr=M @ R_); q = person("me", k, ME, (), M, cut=BUST)
        if cl < .3: hear(q)
        else: u = (i - 21) / 12; put("ph", T3(1.28 + .15 * u, -.45 - .05 * u, 1.20 + .25 * u - 2.6 * u * u) @ E(130 * u, 70 * u, 30)) if u < 1 else None
        f = dict(FACES["shock"]); f["mouth"] = ("O" if pul > .5 else "o") if cl < .5 else "wob"; lk = (.004 * math.sin(i), -.034) if i < 24 else (.030 * math.copysign(1, math.sin((i - 24) * .55)) if i < 35 else 0, .0)
        f = LK(f, *lk); f["brow"] = ((-.18, .034), (-.18, .034)) if i < 24 else ((-.55, .030), (-.55, .030)); face(q, nm="f", **f)
        if i > 25: [face_mark(q, s) for s in (1, -1)]
        c = cat(T3(.66, .74, .60) @ E(0, 0, -14), (-.9, .2), (0, 16 * ss(i, 24, 30), -12), 1.1); return dict(a=dict(head=q["head"], mouth=q["Mh"] @ V((.33, 0, -.19)), cat=c), cam=mixc(CC, CC1, ss(i, 4, 30)))
    return loop(n, build, CC, a=dict(hz=HZ(CC)), **DAY)
def face_mark(q, s):
    """붉어진 볼"""
    S_ = q["Mh"] @ SC_(q["U"]); c = V((.155, s * .158, -.100)); nets(f"bk{s}", lambda p: np.maximum(AF.skull(p, .011), np.sqrt(((p[..., 1] - c.y) / .040) ** 2 + ((p[..., 2] - c.z) / .026) ** 2) * .03 - .03), tuple(c - V((.1, .07, .05))), tuple(c + V((.12, .07, .05))), "ham", .006); bpy.data.objects[f"bk{s}"].matrix_world = S_

# d) 풀밭: 같은 길을 자꾸 걸으면 길이 난다
CD, CD1 = ((8.9, -1.9, 6.6), (.1, .0, .25), 60), ((7.4, .9, 7.9), (-.1, .0, .15), 60)
py = lambda x: .62 * math.sin(x * .82 + .5) + .10 * math.sin(x * 2.1)
def s_d(n=52):
    h = lambda X, Y: .10 * (LD.fb(X * .5, Y * .5, 4) - .5) * 2; h1 = lambda x, y: float(h(np.array([[x]], float), np.array([[y]], float))[0, 0]); LD.ground(h, (-16, 7), (-8, 8), "leaf", 190, 150, cx=0, cy=0); rn = random.Random(6)
    P_ = [(rn.uniform(-8.5, 5.0), rn.uniform(-3.8, 3.8)) for _ in range(4600)]; far = [(x, y, h1(x, y)) for x, y in P_ if abs(y - py(x)) > .46]; near = [(x, y, h1(x, y), rn.random(), rn.uniform(0, 360)) for x, y in P_ if abs(y - py(x)) <= .46]
    for c, a, b, hh in (("leaf", 0, 2, .20), ("leaf2", 1, 2, .17)): LD.tufts(f"tf{c}", far[a::b], hh, c, 8, 3 + a, (.15, .05), .016)
    fl = [(x, y, z + .15) for x, y, z in far[::23]]; group("dz", lambda: [nets(f"p{k}", lambda p, k=k: ell(p, T3(.036 * math.cos(k * 1.257), .036 * math.sin(k * 1.257), 0), (.024, .024, .010)), (-.07, -.07, -.02), (.07, .07, .02), "mayo", .007) for k in range(5)] + [nets("q", lambda p: ell(p, T3(0, 0, .006), (.020, .020, .012)), (-.03, -.03, -.01), (.03, .03, .025), "mustard", .006)]); [put("dz", T3(*q) @ E(rn.uniform(-15, 15), rn.uniform(0, 30), 0) @ SC_(rn.uniform(.9, 1.5))) for q in fl]
    [LD.stone(x, y, h1(x, y) + .04, r, 40 + k) for k, (x, y, r) in enumerate(((1.9, -1.35, .17), (-1.4, 1.5, .22), (2.7, 1.15, .13), (-2.9, -1.3, .20), (.2, 1.42, .12)))]
    for k in range(4): group(f"tu{k}", lambda k=k: LD.tufts("t", [(0, 0, 0)], .19, ("leaf", "leaf2")[k % 2], 9, 20 + k, (.15, .05), .016))
    fix(); N_ = 14; X = [5.2 - 11.2 * k / 130 for k in range(131)]; nz = [(.5 + .5 * math.sin(k * 1.7) * math.sin(k * .61 + 1), .5 + .5 * math.sin(k * 1.3 + 2) * math.sin(k * .47)) for k in range(131)]
    def strip(nm, w, z, c):
        vs = []
        for k, x in enumerate(X): y = py(x); a, b = w * (.72 + .5 * nz[k][0]), w * (.72 + .5 * nz[k][1]); vs += [(x, y - a, h1(x, y - a) + z), (x, y, h1(x, y) + z + .004), (x, y + b, h1(x, y + b) + z)]
        mesh(nm, vs, [(3 * k + j, 3 * k + j + 1, 3 * k + j + 4, 3 * k + j + 3) for k in range(130) for j in (0, 1)], c, True)
    def build(p, i):
        g = ease((i - 3) / 40); g > .02 and strip("s0", .05 + .30 * g, .014, "soil"); g > .25 and strip("s1", .22 * (g - .25) / .75 + .02, .020, "khaki")
        for x, y, z, r, a in near:
            d = abs(y - py(x)) / .46; f = max(0, min(1, (g * 1.35 - d * .9 - r * .25) / .22))
            if f < .97: put(f"tu{int(r * 4)}", T3(x, y, z) @ E(0, 70 * f, a) @ Matrix.Diagonal((1, 1, 1 - .72 * f, 1)))
        out = {}
        for j in range(4):                                                                              # 같은 사람이 매일 같은 길로(네 번째 날까지 한 줄로)
            x = -5.4 + (2.55 * j + i * .105) % 10.2; f_ = (i / N_ + j * .27) % 1; b = int(f_ * N_); dy = py(x + .05) - py(x - .05); M = T3(x, py(x), h1(x, py(x))) @ E(0, 0, math.degrees(math.atan2(dy, .10))); q = cached(f"w{j}{b}", M, lambda b=b: person(f"w{b}", dict(walk(b / N_, .30, .13, 3, arm=.26), head=(-24, 0, 0)), {**OUT, "size": .92, "face": "dot"})); out[f"h{j}"] = q["head"]
        return dict(a=out, cam=mixc(CD, CD1, ss(i, 0, 50)))
    return loop(n, build, CD, sun=(.55, .95, .80), amb=.22, pow=3.3)

# e) 영화관: 일주일 된 팝콘. 늘 먹던 사람 / 어쩌다 먹는 사람
CE, CE1 = ((5.4, -.45, 1.72), (.0, .0, 1.05), 62), ((5.0, .35, 1.56), (.0, .02, 1.17), 62)
def tub_kit():
    def t():
        rod("b", (0, 0, 0), (0, 0, .25), .105, "cream", .145, 24)
        for k in range(8): a = k * TAU / 8; w = .17; vs = [(r * math.cos(a + s * w), r * math.sin(a + s * w), z) for r, z in ((.107, .004), (.147, .250)) for s in (-1, 1)]; mesh(f"s{k}", vs, [(0, 1, 3, 2), (2, 3, 1, 0)], "red")
        rod("r", (0, 0, .242), (0, 0, .262), .150, "cream", .150, 24); rod("i", (0, 0, .250), (0, 0, .264), .134, "gravy", None, 20)
    group("tub", t)
    for j in range(3): rn = random.Random(j); B = [(rn.uniform(-.022, .022), rn.uniform(-.022, .022), rn.uniform(-.014, .018), rn.uniform(.016, .026)) for _ in range(6)]; group(f"pc{j}", lambda B=B: nets("p", lambda p: np.min([np.linalg.norm(p - A_(*q[:3]), axis=-1) - q[3] for q in B], axis=0), (-.06,) * 3, (.06,) * 3, ("mayo", "slaw", "buns")[j], .008))
def tub(M, lv, seed=1, n=34):
    """lv=남은 양 0~1"""
    put("tub", M); rn = random.Random(seed)
    for k in range(n): a = k * 2.4; r = .118 * math.sqrt((k + .5) / n); z = .262 + (.085 * (1 - (r / .125) ** 2) + .02 * rn.random()) * max(0, lv) - .02 * (1 - lv); put(f"pc{k % 3}", M @ T3(r * math.cos(a), r * math.sin(a), z) @ E(k * 50, k * 31, 0) @ SC_(1.15))
def seat(x, y, c="red"):
    nets(f"sb{x}{y}", lambda p: rbox(p, T3(x - .30, y, .78) @ E(0, -9, 0), (.10, .36, .48), .09) - .006 * vn(p / .07), (x - .55, y - .45, .2), (x - .05, y + .45, 1.35), c, .024); nets(f"sc{x}{y}", lambda p: rbox(p, T3(x, y, .46), (.28, .33, .10), .07), (x - .35, y - .4, .3), (x + .35, y + .4, .62), c, .024)
    for s in (-1, 1): bx(f"sa{x}{y}{s}", T3(x + .02, y + s * .395, .66), (.30, .045, .035), "wood", .02); bx(f"sg{x}{y}{s}", T3(x - .02, y + s * .395, .32), (.20, .03, .32), "gun", .01)
SIT = dict(pel=(0, 0, .60), fl=(.50, .12, .12), fr=(.50, -.12, .12), kl=(1, .2, .6), kr=(1, -.2, .6))
def s_e(n=50):
    tub_kit(); bx("fl", T3(-1, 0, -.03), (5, 4, .03), "asph", 0); bx("wl", T3(-4.0, 0, 2.2), (.05, 4.5, 2.3), "plum", 0); [bx(f"wp{k}", T3(-3.92, -3.2 + .8 * k, 2.2), (.04, .10, 2.3), "brickw", .02) for k in range(9)]; bx("pj", T3(-3.9, .75, 2.55), (.08, .22, .13), "winl", .01)
    for r in range(3):
        bx(f"st{r}", T3(-1.35 * r - .2, 0, .15 * r - .02), (.68, 4, .03 + .15 * r), "asph", 0) if r else None
        for k in range(5 if r else 2): y = (k - 2) * .84 + (.42 if r % 2 else 0) if r else (-.42, .42)[k]; o0 = set(bpy.data.objects); seat(0 if not r else 0.0, y + r * 20); bpy.context.view_layer.update(); [setattr(o, "matrix_world", T3(-1.35 * r, -r * 20, .17 * r) @ o.matrix_world) for o in bpy.data.objects if o not in o0]
    fix()
    def build(p, i):
        out = {}
        for k, y in enumerate((-.42, .42)):
            M = T3(-.02, y, 0) @ E(0, 0, 4 if k == 0 else -4); T_ = M @ T3(.34, .0, .66)
            if k == 0:
                c = i % 8; u = ss(c, 0, 3) * (1 - ss(c, 5, 8)); R_ = V((.34, -.05, .97)).lerp(V((.34, -.03, 1.13)), u); k_ = pose(**SIT, head=(-2, 0, 2), hl=(.3, .2, .8), el=(.1, 1, -.6), er=(.1, -1, -.3), gl=(0, -1, .2), gr=(0, .3, 1)); k_ = reach(k_, M, hl=M @ V((.30, .16, .80)), hr=M @ R_); q = person("p0", k_, {**ME, "anchor": "pel"}, (), M); tub(T_, 1 - .85 * i / n, 1)
                f = LK({**FACES["sleepy"], "mouth": "O" if 2 <= c < 4 else ("o" if c % 2 else "wob")}, 0, .012); face(q, nm="f0", **f)
                if u > .25 and c < 5: put("pc1", Matrix.Translation(q["hr"] + V((.06, .02, .05))) @ SC_(1.2))
            else:
                e_ = ss(i, 3, 7) * (1 - ss(i, 10, 13)); ps = ss(i, 18, 24); R_ = V((.34, -.05, .97)).lerp(V((.34, -.03, 1.13)), e_); k_ = pose(**SIT, head=(2 - 4 * ps, -7 * ps, -24 * ps), el=(.1, 1, -.6), er=(.1, -1, -.5), gl=(0, -1, .2), gr=(0, .3, 1)); TT = M @ T3(.34 + .16 * ps, .10 * ps, .66 - .05 * ps); k_ = reach(k_, M, hl=M @ V((.30 + .12 * ps, .18 + .06 * ps, .80)), hr=M @ R_.lerp(V((.38, -.06, .84)), ps)); q = person("p1", k_, {**FR, "anchor": "pel"}, (), M); tub(TT, 1, 4)
                f = FACES["shock"] if i < 8 else LK({**FACES["glare"], "mouth": "grit"}, 0, -.02) if i < 20 else LK({**FACES["shock"], "mouth": "o" if i < 36 else "frown"}, -.034, -.006); f = {**f, "mouth": "o"} if i < 8 else f; face(q, nm="f1", **f)
            out[f"h{k}"] = q["head"]; out[f"t{k}"] = T_ @ V((.1, 0, .2))
        return dict(a=dict(out, pj=V((-3.8, .75, 2.55))), cam=mixc(CE, CE1, ss(i, 0, 46)))
    return loop(n, build, CE, sun=(.95, -.25, .55), amb=.13, pow=3.2)

# f) 회의실: 같은 팝콘인데 손이 안 간다
CF, CF1 = ((4.9, -1.35, 2.35), (.30, .08, 1.30), 60), ((4.3, -.60, 1.95), (.30, .10, 1.33), 60)
def s_f(n=34):
    tub_kit(); bx("fl", T3(0, 0, -.03), (4, 4, .03), "blanket", 0); bx("wl", T3(-1.9, 0, 1.6), (.05, 4, 1.7), "wall", 0); bx("wb", T3(-1.82, -.45, 1.75), (.03, .95, .62), "steel", .01); bx("wb2", T3(-1.79, -.45, 1.75), (.02, .89, .56), "mayo", .004); [bx(f"wc{k}", T3(-1.76, -1.05 + .26 * k, 1.36 + .11 * h_), (.008, .08, .11 * h_), ("blue", "red", "blue", "teal")[k], 0) for k, h_ in enumerate((1.2, 2.2, 1.6, 3.0))]; [bx(f"wd{k}", T3(-1.76, .24, 2.1 - .14 * k), (.006, .15 - .03 * (k % 2), .014), "gun", 0) for k in range(5)]
    for k in range(9): bx(f"bl{k}", T3(-1.80, 1.35, 1.1 + .16 * k) @ E(0, 35, 0), (.07, .55, .008), "mayo", 0)
    bx("bw", T3(-1.84, 1.35, 1.75), (.01, .55, .75), "winl", 0); nets("tb", lambda p: rbox(p, T3(1.15, 0, .74), (.62, 1.75, .045), .04), (.4, -1.9, .6), (1.9, 1.9, .85), "wood", .030); [rod(f"tl{s}", (1.15, s * 1.2, 0), (1.15, s * 1.2, .72), .06, "gun", None, 10) for s in (-1, 1)]
    for k, (x, y, a) in enumerate(((1.15, .62, 12), (1.32, -.72, -9), (.95, 1.05, 30))): bx(f"pp{k}", T3(x, y, .792 + .004 * k) @ E(0, 0, a), (.17, .12, .004), "mayo", 0); [bx(f"pl{k}{j}", T3(x, y, .799 + .004 * k) @ E(0, 0, a) @ T3(-.10 + .05 * j, 0, 0), (.008, .08, .002), "n1", 0) for j in range(5)]
    rod("mg", (.95, -.50, .785), (.95, -.50, .90), .050, "blue", .054, 16); rod("pn", (1.25, .45, .80), (1.10, .55, .80), .010, "red", None, 6)
    for s, y in enumerate((-1.25, 1.2)): nets(f"ch{s}", lambda p, y=y: rbox(p, T3(-.15, y, .80), (.06, .30, .42), .05), (-.3, y - .4, .3), (.0, y + .4, 1.3), "gun", .028)
    nets("ch9", lambda p: rbox(p, T3(-.36, 0, .78), (.06, .32, .46), .05), (-.5, -.4, .25), (-.2, .4, 1.3), "gun", .028); fix()
    def build(p, i):
        M = T3(-.02, 0, .06); e_ = ss(i, 0, 3) * (1 - ss(i, 6, 9)); ps = ss(i, 14, 19); TB = V((.86 + .36 * ps, .06 + .04 * ps, .785)); k_ = pose(**SIT, head=(3 - 8 * ps, -6 * ps, 10 * ps), chest=(4 - 8 * ps, 0, 0), el=(.1, 1, -.5), er=(.1, -1, -.5), gl=(.6, -.5, .2), gr=(0, .3, 1)); mo = V((.35, -.03, 1.15)); R_ = V((.50, -.12, .98)).lerp(mo, e_).lerp(V((.42, -.20, .90)), ps); L_ = V((.48, .20, .90)).lerp(V((.62, .12, .96)), ps)
        q = person("me", reach(k_, M, hl=M @ L_, hr=M @ R_), {**ME, "anchor": "pel"}, (), M, cut=("legs", "boot0", "boot1")); tub(Matrix.Translation(TB), .97, 1); f = {**FACES["shock"], "mouth": "O" if 1 < i < 5 else "o"} if i < 8 else LK({**FACES["glare"], "mouth": "grit"}, 0, -.02) if i < 14 else {**LK(FACES["tired"], .0, -.020), "mouth": "frown"}; face(q, nm="f", **f)
        if e_ > .2 and i < 5: put("pc1", Matrix.Translation(q["hr"] + V((.06, .02, .05))) @ SC_(1.2))
        return dict(a=dict(head=q["head"], tub=TB + V((.12, 0, .16))), cam=mixc(CF, CF1, ss(i, 0, 28)))
    return loop(n, build, CF, **DAY)

# g) 식탁 너머: 울리는 전화를 보는 두 눈 → 벌떡
CG, CG1 = ((4.6, .55, 1.72), (.45, .02, 1.00), 60), ((4.3, -.10, 1.50), (.45, .0, 1.16), 60)
def s_g(n=40):
    living((.55, 1.65, 1.28, 2.62)); kit0(); nets("tb", lambda p: rbox(p, T3(1.45, 0, .74), (.62, 1.5, .045), .04), (.7, -1.6, .6), (2.2, 1.6, .85), "wood", .028); [bx(f"tg{k}", T3(1.45, -1.3 + .52 * k, .7862), (.62, .006, .0015), "boot", 0) for k in range(6)]; rod("bw", (1.10, .62, .785), (1.10, .62, .90), .11, "blue", .20, 24); [put("or", T3(1.10 + .09 * math.cos(a), .62 + .09 * math.sin(a), .93 + .08 * (k == 4)) @ E(0, 0, 60 * k)) for k, a in enumerate((0, 1.57, 3.14, 4.71, 0))]; rod("cp", (1.0, -.62, .785), (1.0, -.62, .92), .052, "cream", .060, 18); fix()
    def build(p, i):
        r = (i % 10) < 7; rt = 1 if r else 0; up = ss(i, 4, 11); j = hop(i, 28, 32, 1.4) if i >= 28 else 0; z = -.74 + .56 * up + .22 * j; M = T3(.42, -.06, z); k = pose(head=(8 * (1 - j) - 10 * j, 5 * math.sin(i * .6) * (1 - j), 0), hl=(.02, .235, .80), hr=(.02, -.235, .80)); tp = V((.86, .30, .80))
        if j < .2 and up > .5: k = reach(pose(head=k["head"], el=(-.2, 1, -.4), er=(-.2, -1, -.4), gl=(1, 0, 0), gr=(1, 0, 0)), M, hl=tp, hr=V((.86, -.38, .80)))
        q = person("me", k, ME, (), M, cut=BUST); f = LK({**FACES["shock"], "mouth": "wob"}, -.004, -.032) if i < 28 else LK(FACES["shock"], 0, .016); face(q, nm="f", **f); put("ph", T3(1.36 + .012 * rt * math.sin(i * 5), -.10 + .014 * rt * math.sin(i * 7), .83 + .015 * rt * abs(math.sin(i * 4))) @ E(0, 0, 90 + 10 + 5 * rt * math.sin(i * 6)) @ E(-62, 0, 0) @ SC_(1.55)); c = cat(T3(1.02, -.98, .785) @ E(0, 0, 18), (.8, -.5) if i < 28 else (.9, .7), (6, 0, 16), 1.1); return dict(a=dict(head=q["head"], ph=V((1.40, -.10, .88)), cat=c), cam=mixc(CG, CG1, ss(i, 20, 34)))
    return loop(n, build, CG, a=dict(hz=HZ(CG)), **DAY)

# h) 골목: 친구와 걷는데 발이 맞는다(낮은 카메라)
CH, CH1 = ((7.5, -.85, .50), (0, .10, .97), 60), ((6.9, .60, .40), (0, .12, .98), 60)
def lane():
    """노을 골목: 담장·기와·전봇대·화분(특정 동네 아님)"""
    bx("rd", T3(-14, 0, -.03), (24, 1.75, .03), "asph", 0); [bx(f"sd{s}", T3(-14, s * 2.05, .03), (24, .34, .07), "wall", .01) for s in (-1, 1)]
    for s in (-1, 1):
        for k in range(8):
            x = 2.5 - 3.3 * k; c = (("brickw", "paper", "teal", "cream"), ("paper", "brickw", "mustard", "wall"))[s > 0][k % 4]; H_ = (1.9, 2.6, 2.1, 3.0)[(k + (s > 0)) % 4]; bx(f"hw{s}{k}", T3(x - 1.62, s * 3.35, H_ / 2), (1.60, .95, H_ / 2), c, .01); bx(f"hc{s}{k}", T3(x - 1.62, s * 2.62, H_ + .03), (1.66, .30, .05), "rust", .01); [bx(f"ht{s}{k}{j}", T3(x - .15 - .33 * j, s * 2.55, H_ + .10) @ E(-26 * s, 0, 0), (.13, .30, .03), "rust", .012) for j in range(10)]
            bx(f"hd{s}{k}", T3(x - .9, s * 2.38, .75), (.36, .03, .72), ("wood", "blue", "leaf")[k % 3], .01); bx(f"hv{s}{k}", T3(x - 2.3, s * 2.38, 1.25), (.34, .03, .26), "winl", .01); bx(f"hu{s}{k}", T3(x - 2.3, s * 2.35, 1.25), (.02, .03, .28), "wood", 0); rod(f"pt{s}{k}", (x - 1.55, s * 2.1, .10), (x - 1.55, s * 2.1, .34), .11, "copper", .15, 14); LD.tufts(f"pl{s}{k}", [(x - 1.55, s * 2.1, .32)], .42, "leaf2", 16, k + 5, (0, 0), .02)
    for k in range(4):
        x = .5 - 6.2 * k; rod(f"ep{k}", (x, 1.86, 0), (x, 1.86, 5.2), .085, "wall", .065, 10); bx(f"eb{k}", T3(x, 1.86, 4.6), (.05, .55, .05), "boot", .01); [tube(f"ew{k}{j}", [V((x, 1.40 + .46 * j, 4.66)).lerp(V((x - 6.2, 1.40 + .46 * j, 4.66)), u / 6) - V((0, 0, .5 * (u / 6) * (1 - u / 6)))for u in range(7)], [.013] * 7, "gun", 5) for j in range(3)]
def s_h(n=52):
    lane(); group("ln", lambda: bx("l", T3(0, 0, .004), (.42, .07, .003), "cream", 0)); group("mh", lambda: (rod("m", (0, 0, .0), (0, 0, .006), .30, "steel", None, 24), [bx(f"b{k}", T3(0, -.18 + .09 * k, .008), (.20, .014, .002), "gun", 0) for k in range(5)])); fix(); MV = [o for o in bpy.data.objects if o.type == "MESH" and not o.hide_render and not o.name.startswith("rd")]; B0 = {o.name: o.matrix_world.copy() for o in MV}
    def build(p, i):
        dx = -.050 * i
        for o in MV: o.matrix_world = T3(dx, 0, 0) @ B0[o.name]
        [put("ln", T3(4.5 - 1.6 * k + dx, 0, 0)) for k in range(14)]; put("mh", T3(2.0 + dx, -.95, .004)); w = i / 13; out = {}
        h1_, h2_ = ss(i, 11, 15), ss(i, 31, 35); sk = ss(i, 24, 27); ho = math.sin(math.pi * min(1, max(0, (i - 11) / 4))) + math.sin(math.pi * min(1, max(0, (i - 31) / 4))); hs = math.sin(math.pi * min(1, max(0, (i - 24) / 3)))
        fa = w + .5 * h1_ + .5 * h2_; fb = w + .5 + .5 * sk
        ka = walk(fa, .36, .20, 0, arm=.46); ka["head"] = (-4, 0, 8 * ss(i, 14, 18) - 6); ka["chest"] = (-5, 0, ka["chest"][2] * .4); MA = T3(0, -.44, .11 * ho) @ E(0, 0, 3); a = person("a", ka, {**OUT}, (), MA); fa_ = LK(FACES["smug"], .012, .0) if i < 9 or 17 <= i < 29 or i > 37 else LK({**FACES["shock"], "mouth": "o"}, .010, -.032); face(a, nm="fa", **fa_)
        kb = walk(fb, .28, .11, 3, arm=.20); lb = ss(i, 16, 20); kb["head"] = (6 * lb, 0, -24 * lb); MB = T3(0, .46, .05 * hs) @ E(0, 0, -3); b = person("b", kb, {**FR}, (), MB); face(b, nm="fb", **(LK(JOY, 0, 0) if i < 15 else LK({**FACES["shock"], "mouth": "wob"}, -.030, -.026) if i < 36 else LK({**FACES["tired"], "mouth": "frown"}, -.014, 0)))
        out.update(ha=a["head"], hb=b["head"], ft=V((.2, 0, .1))); return dict(a=out, cam=mixc(CH, CH1, ss(i, 6, 46)))
    return loop(n, build, CH, a=dict(hz=HZ(CH)), sun=(.95, .42, .50), amb=.22, pow=3.4)

# i) 위에서 본 거리: 열일곱 쌍 중 한 쌍
CI, CI1 = ((12.6, -1.3, 11.6), (-.2, .15, .2), 58), ((9.6, .6, 9.4), (-.05, .15, .35), 60)
def s_i(n=42):
    rn = random.Random(2); [bx(f"pv{a}{b}", T3(-13 + .92 * a, -6 + .92 * b, -.03 + rn.uniform(-.004, .004)), (.445, .445, .03), ("wall", "paper", "wall", "khaki")[rn.randrange(4)], .02) for a in range(22) for b in range(14)]; NP = 10; W_ = [dict(top="blue", bot="denim", hat="hair"), dict(top="teal", bot="gun", hat="hair", hair="gor"), dict(top="cream", bot="denim", hat="cap", hatc="blue"), dict(top="red", bot="khaki", hat="hair")]
    for c, w in enumerate(W_): [group(f"q{c}{b}", lambda: person("p", walk(b / NP, .30, .12, 3, arm=.26), {**w, "cargo": False, "size": .74}, (), I4, res=.014)) for b in range(NP)]
    for k, (x, y) in enumerate(((3.3, -2.2), (-3.1, 2.25))): rod(f"tr{k}", (x, y, 0), (x, y, 1.0), .07, "wood", .05, 8); nets(f"tv{k}", lambda p, x=x, y=y: np.linalg.norm(p - A_(x, y, 1.25), axis=-1) - .55 - .16 * (vn(p / .16) - .5), (x - .8, y - .8, .6), (x + .8, y + .8, 2.0), "leaf2", .04)
    group("ring", lambda: tube("r", [(.44 * math.cos(a), .56 * math.sin(a), .02) for a in (TAU * k / 44 for k in range(45))], [.030] * 45, "mustard", 8)); fix()
    LN = (-2.5, -1.25, 0, 1.25, 2.5); PR = [(2, 2, 0)] + [(l, r, 0) for l, m_ in ((2, 3), (1, 4), (3, 4), (0, 3), (4, 3)) for r in range(m_ + (l == 2)) if not (l == 2 and r == 2)]; PR = PR[:17]; R2 = random.Random(5); OF = [(R2.uniform(.22, .78), R2.uniform(.90, 1.12), R2.randrange(3), R2.randrange(3), R2.uniform(-.35, .35)) for _ in PR]
    def build(p, i):
        out = {}
        for j, (l, r, _) in enumerate(PR):
            s = 1 if l % 2 == 0 else -1; of, fq, ca, cb, jx = OF[j]; pit = 10.4 / (4 if l in (1, 2, 3) else 3); x0 = -5.2 + pit * (r + .5 * (l % 2)) + jx; x = (x0 + 5.2 + s * i * .030) % 10.4 - 5.2 if j else -.15 + .012 * i; f0 = i / 11 * (1 if j == 0 else fq)
            for m in (0, 1): f = f0 + (0 if j == 0 or m == 0 else of + .02 * i * (fq - 1) * 3); b = int((f % 1) * NP); put(f"q{3 if j == 0 else (ca, cb)[m]}{b}", T3(x, LN[l] + (m * 2 - 1) * .215, 0) @ E(0, 0, 0 if s > 0 else 180))
            if j == 0: k = hop(i, 12, 17); i >= 12 and put("ring", T3(x, LN[l], .01) @ SC_(max(.05, k * (1 + .05 * math.sin(i * .8))))); out["ring"] = V((x, LN[l], .3))
        return dict(a=out, cam=mixc(CI, CI1, ss(i, 2, 38)))
    return loop(n, build, CI, sun=(.55, .95, .85), amb=.22, pow=3.2)

# j) 오르골 두 개: 차렷 전화 / 발맞춰 걷기. 뒤에서 커다란 고양이가 번갈아 본다
CJ, CJ1 = ((7.9, -.45, 2.10), (0, .19, 1.14), 62), ((7.3, .40, 1.90), (0, .19, 1.12), 62)
def s_j(n=58):
    home(-3.2, 3.2, x=-1.35, floor=False); kit0(); nets("sh", lambda p: rbox(p, T3(.1, 0, .40), (1.1, 2.6, .05), .03), (-1.1, -2.7, .3), (1.3, 2.7, .5), "wood", .035); [bx(f"bk{k}", T3(-.95, 1.55 + .13 * k, .45 + h_), (.20, .055, h_), c, .01) for k, (h_, c) in enumerate(((.34, "blue"), (.40, "red"), (.30, "mustard"), (.37, "teal")))]; plant(-.85, -1.5, 1.0) if False else None
    def box_():
        rod("b", (0, 0, 0), (0, 0, .20), .53, "brickw", .49, 36); rod("t", (0, 0, .19), (0, 0, .225), .52, "mustard", None, 36); rod("d", (0, 0, .21), (0, 0, .245), .465, "cream", None, 36); [nets(f"g{k}", lambda p, a=a: np.linalg.norm(p - A_(.525 * math.cos(a), .525 * math.sin(a), .10), axis=-1) - .034, (.525 * math.cos(a) - .05, .525 * math.sin(a) - .05, .05), (.525 * math.cos(a) + .05, .525 * math.sin(a) + .05, .15), "mustard", .012) for k, a in enumerate(TAU * q / 14 for q in range(14))]
    group("mb", box_); group("key", lambda: (rod("s", (0, 0, 0), (0, .16, 0), .020, "steel", None, 10), [nets(f"k{s}", lambda p, s=s: np.maximum(np.abs(np.hypot(p[..., 0] - s * .065, p[..., 2]) - .055) - .018, np.abs(p[..., 1] - .17) - .016), (-.15, .13, -.09), (.15, .21, .09), "steel", .010) for s in (-1, 1)])); fix(); ZT = .695
    def build(p, i):
        out = {}; lk = math.sin(TAU * i / 29)
        for k, y in enumerate((-.60, .60)): put("mb", T3(.35, y, .45) @ E(0, 0, 6 * i * (1 if k else -1))); put("key", T3(.35, y + (.47 if k else -.47), .56) @ E(0, 0, 0 if k else 180) @ E(0, 14 * i, 0))
        pul = max(0, 1 - (i % 5) / 2.5); MA = T3(.35, -.60, ZT + .012 * pul) @ E(0, 0, 14 * math.sin(TAU * i / 58) + 6); k = pose(chest=(-7, 0, 0), head=(-8 - 5 * pul, 0, 0), hl=(.02, .235, .80), el=(-.3, 1, -.1), er=(.1, -1, -.3), fl=(0, .085, .09), fr=(0, -.085, .09)); z = .60; k = reach(k, MA, hr=MA @ (V((.05, -.42, 1.17)) * z), size=z); a = person("a", k, {**ME, "size": z}, (), MA); hear(a); face(a, nm="fa", **{**FACES["shock"], "mouth": "O" if pul > .3 else "o"})
        for j, (yy, w, arm) in enumerate(((-.20, OUT, .42), (.20, FR, .42))):
            MB = T3(.35, .60, ZT) @ E(0, 0, -14 * math.sin(TAU * i / 58) - 6) @ T3(0, yy, 0); kw = walk(i / 12, .34, .24, 0, arm=arm); kw["head"] = (-4, 0, 0); b = person(f"b{j}", kw, {**w, "size": .54}, (), MB); face(b, nm=f"fb{j}", **(LK(FACES["smug"], 0, 0) if j == 0 else LK(JOY, 0, 0))); out[f"b{j}"] = b["head"]
        c = cat(T3(-.72, 0, .45) @ SC_(2.05), (1.0 * max(-1, min(1, lk * 2.2)), -.55), (5, 5 * lk, 16 * lk), 1.15, 1.1, 1.0 if i in (27, 28, 56) else 0); out.update(a=a["head"], cat=c); return dict(a=out, cam=mixc(CJ, CJ1, ss(i, 0, 56)))
    return loop(n, build, CJ, **DAY)

def shot(f):
    KIT.clear(); RD.KIT.clear(); return f()
SHOTS = {k: (lambda f=f: shot(f)) for k, f in dict(a=s_a, b=s_b, c=s_c, d=s_d, e=s_e, f=s_f, g=s_g, h=s_h, i=s_i, j=s_j).items()}
if __name__ == "__main__": main(SHOTS)
