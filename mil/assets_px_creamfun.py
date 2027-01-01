"""MD126 참여형 3D: 첫 장면 고르기와 세면장 '목격' 장면. 얼굴·스틱 부품은 assets_px_cream 그대로, 상표·부대 표지 없음.
샷: k(날아온 스틱을 잡아 진한 끝·연한 끝을 번갈아 들어 보인다 51) l(거울 앞에서 돌아선 사람이 얼굴 전체를 떡칠, 옆 전우가 깜짝 129)
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_creamfun.py k,l px3/MD126 [장번호]"""
from assets_px_cream import *
HOT0, PER = .9, .42                                                                       # 번호표 눈길(V.turn)과 같은 박자
def pk(t, f):
    base = (.30, -.215, -.205); dz = -.05 * math.exp(-(t - TC) * 9) * math.cos((t - TC) * 26) if t > TC else 0; q = dict(st={}, hr=(base[0], base[1], base[2] + dz + .012 * math.sin(t * 5) * (t > TC)), blink=blk(t, .75, 2.9), head=(-4 + 4 * sg(t, .3, .7), 4 * math.sin(t * 2), -10 + 10 * sg(t, .2, .8)))
    if t < TC:
        v = TC - t; q["stick"] = lambda h, L_, v=v: Matrix.Translation(h + V((.55 * v + .10 * v * v, 1.02 * v, .58 * v + .06 * v * v))) @ E(0, 0, 90) @ E(0, 760 * v, 0) @ E(0, -75, 0) @ Matrix.Scale(1.5, 4); return q
    k = max(0, (t - HOT0) / PER); n = int(k); u = n + ease(min(1, (k - n) / .45)) - 1 if t >= HOT0 else -1                    # 0번 칸 = 진한 끝이 위, 1번 칸 = 연한 끝이 위
    u = max(0, u) if t >= HOT0 + PER else 0; q["stick"] = lambda h, L_, u=u: Matrix.Translation(h + V((.02, 0, .0))) @ E(0, 0, 90) @ E(0, 90 + 180 * u, 0) @ E(0, 12, 0) @ Matrix.Scale(1.5, 4); return q
def s_k(): return painter(51, 0, pk, ((3.35, .20, HC + .10), (0, -.01, HC + .045), 72))
def funny(f):
    """떡칠: 얼굴 전체 연한 색 + 볼에 진한 소용돌이 + 이어진 눈썹 + 콧수염"""
    y, z = f.c[:, 1], f.c[:, 2]; ix = np.where((z < .17) | ~f.fr, 2, 0); ix[(f.c[:, 0] < -.05) & (z > -.12)] = 0; w = f.nz * .010
    for s in (1, -1):
        dy, dz = (y - s * .142) * s, z + .125; r = np.hypot(dy, dz * 1.15); a = np.arctan2(dz, dy); ix[f.fr & (r < .066) & (((r + w * .5) / .0235 + a / 6.283) % 1 < .50)] = 1
    ix[f.fr & (np.abs(z - .040 - .030 * np.cos(y * 38) * (np.abs(y) < .17)) < .019 + w) & (np.abs(y) < .165)] = 1                                          # 갈매기 눈썹
    ix[f.fr & (np.abs(z + .152 + .030 * np.cos(y * 30) - .030) < .015 + w * .6) & (np.abs(y) < .088)] = 1                                     # 콧수염
    ix[f.fr & (np.hypot(y, (z + .212) * 1.2) < .030 + w)] = 1
    f.o.data.polygons.foreach_set("material_index", ix.astype(int)); f.o.data.update(); f.n.data.polygons.foreach_set("material_index", [1] * len(f.n.data.polygons)); f.n.data.update(); [(o.data.polygons.foreach_set("material_index", [2] * len(o.data.polygons)), o.data.update()) for o in f.e]
def washroom(x=-.95):
    """세면장 널벽: 가운데 큰 거울, 선반·컵·수건"""
    yw, z0, z1 = .50, .95, 2.05
    for j in range(21): y = -2.1 + .2125 * j; bx(f"wl{j}", T3(x, y, 1.45), (.03, .100, 1.55), "wood", .008)
    bx("mir", T3(x + .035, 0, (z0 + z1) / 2), (.01, yw, (z1 - z0) / 2), "mir", 0)
    for s in (1, -1): bx(f"fs{s}", T3(x + .05, s * (yw + .03), (z0 + z1) / 2), (.03, .040, (z1 - z0) / 2 + .07), "cream", .01); bx(f"ft{s}", T3(x + .05, 0, (z0 + z1) / 2 + s * ((z1 - z0) / 2 + .03)), (.03, yw + .07, .040), "cream", .01)
    for k, (a, b) in enumerate((((-.40, 1.25), (-.12, 1.95)), ((-.28, 1.20), (.02, 1.95)), ((.22, 1.55), (.38, 1.95)))): rod(f"gl{k}", (x + .047, a[0], a[1]), (x + .047, b[0], b[1]), .012 if k != 1 else .006, "paper")
    bx("slf", T3(x + .17, 0, .84), (.16, 1.6, .025), "steel", .008); rod("cup", (x + .2, -.72, .865), (x + .2, -.72, 1.0), .05, "steel", None, 16); rod("tb1", (x + .2, -.73, .93), (x + .17, -.65, 1.12), .010, "red"); rod("tb2", (x + .21, -.71, .93), (x + .24, -.78, 1.11), .010, "blue"); bx("sop", T3(x + .22, .74, .89), (.05, .07, .022), "teal", .01)
    for s, c in ((-1, "red"), (1, "blue")): nets(f"twl{s}", lambda p, s=s: rbox(p, T3(x + .08, s * .90, 1.35), (.03, .15, .34), .02) - .012 * np.sin(p[..., 1] / .03), (x, s * .90 - .22, .95), (x + .16, s * .90 + .22, 1.75), c, .012); rod(f"twr{s}", (x + .08, s * .90 - .19, 1.68), (x + .08, s * .90 + .19, 1.68), .014, "steel")
    bx("flr", T3(0, 0, -.02), (3, 3, .02), "cream", 0)
CL = ((4.15, .0, HC + .10), (0, 0, HC + .115), 64)
def s_l(n=129):
    """왼쪽 전우(얇게 잘 바름)가 보는 앞에서, 거울을 보던 사람이 돌아선다 → 얼굴 전체 떡칠"""
    washroom(); A_, B_ = Face("fa"), Face("fb"); A_.paint(dict(fore=1, nose=1, chL=1, chR=1, chin=1, eyL=1, eyR=1, under=1)); funny(B_); w = dict(hat="hair"); sk = stick()
    def build(p, i):
        t = i / F; rv = ease(sg(t, .45, .95)); o = .09 * math.sin(math.pi * sg(t, .9, 1.25)) + .03 * abs(math.sin(t * 5)) * (t > 1.4); jmp = .11 * math.sin(math.pi * sg(t, 1.0, 1.3)); sh = math.sin(t * 22) * max(0, 1 - sg(t, 1.3, 1.9)) * (t > 1.0); gig = math.sin(t * 17) * .6 * ((t > 2.0) * (.5 + .5 * math.sin(t * 1.9)))
        M1 = T3(.06 - .05 * sg(t, 1.0, 1.3), -.345, jmp + .008 * gig); k1 = ease(sg(t, .2, .6)); k2 = ease(sg(t, 2.1, 2.5)); ps = pose(head=(-3 - 7 * sg(t, 1.0, 1.25) * (1 - k2) + 2 * gig, 3 * math.sin(t * 2), 34 * k1 * (1 - .55 * k2) + 2.5 * sh), chest=(3 - 6 * sg(t, 1.0, 1.25) * (1 - k2), 0, 10 * k1), hl=mix((.05, .27, .84), (.30, .12, 1.10), ease(sg(t, 1.0, 1.3)) * (1 - .7 * k2)), hr=mix((.05, -.27, .84), (.30, -.16, 1.08), ease(sg(t, 1.0, 1.3)) * (1 - .7 * k2)))
        H = mh(ps, w, M1); person("a", ps, w, (), M=M1, cut=CUT, res=.013); A_.put(H, blk(t, .7, 1.5, 3.1, 4.9, 7.0))
        M2 = T3(0, .325, -.03 + o) @ E(0, 0, 180 * (1 - rv)); wv = ease(sg(t, 1.2, 1.5)); ps2 = pose(head=(-4, 7 * math.sin(t * 2.6) * rv, (-16 + 10 * math.sin(t * 1.9)) * rv), chest=(-3 * rv, 0, 0), hl=mix((.30, .16, 1.22 + .05 * math.sin(t * 16) * (1 - rv)), (.20, .40, 1.14 + .05 * math.sin(t * 7)), wv), hr=(.10, -.25, .90)); H2 = mh(ps2, w, M2); r = person("b", ps2, w, (), M=M2, cut=CUT, res=.013); B_.put(H2, blk(t, 1.7, 3.6, 5.8, 7.9)); sk.set(T3(*r["hl"]) @ E(0, 0, 90) @ E(0, -80 + 14 * math.sin(t * 7), 0) @ Matrix.Scale(1.15, 4))
        return dict(a=dict(a=H.translation.copy(), b=H2.translation.copy(), st=r["hl"]))
    return loop(n, build, CL, a=dict(hz=HZ(CL)), sun=V((.75, .30, .62)).normalized(), amb=.26)
if __name__ == "__main__": main(dict(k=s_k, l=s_l))
