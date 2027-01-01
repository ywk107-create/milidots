"""MD114 행군 다음 날 계단 3D: 다리가 굳은 병사 셋이 한 칸씩 내려온다(왼쪽 거꾸로·가운데 앉아서·오른쪽 난간).  건물은 개략(특정 부대 아님).
사용: MIL_GPU=OPTIX <bpy python> mil/assets_px_stairs.py stairs px3/MD114 [장 번호,…]   (96장 = 네 칸, 12fps)"""
from assets_px_land import *
RUN, RISE, N, CY, U = .27, .125, 96, 24, 1.34
def legs(fx, hz, lean=(0, 0, 0), wide=.100, **k):
    """hz=엉덩이 높이, fx=[(x, 바닥 높이, 들린 높이)] 왼·오른발: 실제 치수(m)를 doll 자세 값으로 바꾼다(anchor=pel)"""
    d = dict(pel=(0, 0, hz - .0675), hip=lean); o = []
    for s, (x, z, up) in zip((1, -1), fx): o.append((x / .482, s * wide, (z + up + .104 - (hz - .027)) / .482 + d["pel"][2] - .015))
    d.update(fl=o[0], fr=o[1], **k); return pose(**d)
def sit_at(p): return ease((p - .15) / .40), ease((p - .0) / .38), ease((p - .58) / .36)       # 몸이 내려간 정도, 앞발, 뒷발
def stepper(p, back=False):
    """뻣뻣하게 한 칸: 앞발을 먼저 내리고 몸이 따라온 뒤 뒷발을 모은다"""
    b, a, c = sit_at(p); s = -1 if back else 1; sh = .006 * math.sin(p * 44); f = lambda u: (s * RUN * (u - b), -RISE * u + RISE * b, .07 * math.sin(math.pi * u)); return [f(a), f(c)], .50 + sh, b
def s_stairs():
    def st(j): return j * RUN, -j * RISE
    for j in range(-6, 24):
        x, z = st(j); bx(f"st{j}", T3(x, 0, z - .6), (RUN / 2, 1.62, .6), "wall", .006); bx(f"sn{j}", T3(x + RUN / 2 - .022, 0, z + .004), (.020, 1.60, .007), "mustard", 0)
    tz = 7 * RISE; bx("lnd", T3(-6.5 * RUN - 1.3, 0, tz - .6), (1.3, 1.62, .6), "wall", .006); xb = -6.5 * RUN - 2.6; bx("bk", T3(xb - .1, 0, tz + 1.6), (.1, 1.7, 1.9), "cream", 0); bx("bk2", T3(xb + .005, 0, tz + .45), (.012, 1.62, .45), "teal", 0)
    for s in (-1, 1):
        bx(f"sw{s}", T3(1.5, s * 1.72, 1.0), (6, .1, 4.5), "cream", 0); q = s * 1.615
        mesh(f"sp{s}", [(-1.7, q, tz - .2), (6.3, q, tz - .2 - 8 * RISE / RUN), (6.3, q, tz + .9 - 8 * RISE / RUN), (-1.7, q, tz + .9)], [(0, 1, 2, 3)] if s < 0 else [(3, 2, 1, 0)], "teal"); bx(f"sq{s}", T3(xb + 1.3, s * 1.61, tz + .45), (1.3, .008, .45), "teal", 0)
    sl = -RISE / RUN; r = lambda x: V((x, 1.34, x * sl + .74)); rod("rail", r(-1.9), r(6), .032, "wood"); [rod(f"rk{k}", r(-1.7 + k * .8), r(-1.7 + k * .8) + V((0, .27, -.05)), .014, "steel", verts=6) for k in range(10)]
    bx("win", T3(xb + .03, -.62, tz + 1.62), (.03, .52, .46), "winl", 0); [bx(f"wf{k}", T3(xb + .06, -.62 + y, tz + 1.62 + z), (.04, hy, hz), "wood", .004) for k, (y, z, hy, hz) in enumerate(((0, .48, .58, .04), (0, -.48, .62, .04), (-.55, 0, .04, .5), (.55, 0, .04, .5), (0, 0, .025, .48), (0, 0, .53, .02)))]
    bx("brd", T3(xb + .03, .72, tz + 1.60), (.02, .50, .36), "wood", .01); [bx(f"bp{k}", T3(xb + .06, .72 + y, tz + 1.60 + z) @ E(a, 0, 0), (.006, .11, .14), c, 0) for k, (y, z, a, c) in enumerate(((-.30, .10, 3, "paper"), (-.02, .06, -4, "cream"), (.28, .10, 2, "paper"), (-.14, -.20, 0, "mustard"), (.2, -.19, 5, "paper")))]
    W_ = [dict(hat="cap", hatc="uni2", anchor="pel", size=1), dict(hat="hair", anchor="pel"), dict(hat="cap", hatc="uni", anchor="pel", reach=1)]
    def build(j, p):
        if j == 0: f, hz, b = stepper(p, True); k = legs(f, hz, (8, 3 * math.sin(p * 6.28), 0), hl=(.16, .50, 1.05 + .03 * math.sin(p * 12)), hr=(.16, -.50, 1.05 - .03 * math.sin(p * 12)), gl=(.3, 1, 0), gr=(.3, -1, 0), head=(4, 0, -62)); return b, k
        if j == 1:
            b = ease((p - .34) / .22); a = ease(p / .30); hop = .05 * math.sin(math.pi * max(0, min(1, (p - .34) / .22))); f = (RUN * (1 + a - b) + .05, -RISE * (1 + a - b), .05 * math.sin(math.pi * a)); return b, legs([f, f], .165 + hop, (-16, 0, 0), .36, tl=(-24, 16), tr=(-24, 16), chest=(4, 0, 0), head=(8 - 10 * hop * 20, 0, 0), hl=(-.02, .42, .30 + hop), hr=(-.02, -.42, .30 + hop), kl=(.5, 1, .8), kr=(.5, -1, .8))
        f, hz, b = stepper(p); rx = .34; rz = (RUN * b + rx) * sl + .74 + RISE * b + .03; return b, legs(f, hz, (12, 4, 0), chest=(4, 0, 20), head=(-12, 0, -14), hl=(rx, .50, rz), hr=(rx - .10, .34, rz + .02), el=(-.3, 1, -.4), er=(-.3, -1, -.6), kl=(1, .1, 0), kr=(1, -.1, 0))
    def fr(f, i):
        o = {}
        for j, (y, off) in enumerate(((-.84, 5), (-.02, 14), (.76, 0))):
            c, q = divmod(i + off, CY); p = q / CY; b, k = build(j, p); M = T3(RUN * (c + b), y, -RISE * (c + b)) @ E(0, 0, 180 if j == 0 else 0); g = cached((j, q), M, lambda: person(f"s{j}", k, W_[j], ("belt",), res=.012)); o[f"f{j}"] = V((RUN * (c + b) + .1, y, -RISE * (c + b) - .05)); o[f"h{j}"] = g["head"]
        s = i / CY; x, z = RUN * s, -RISE * s; return dict(cam=((x + 5.5, -.0, z + 1.55), (x, .0, z + .87), 42), a=dict(o, hz=V((-90000, 0, 1.5))))
    return loop(N, fr, ((5.5, 0, 1.55), (0, 0, .78), 42), sun=(.80, .16, .80), amb=.30)
if __name__ == "__main__": main(dict(stairs=s_stairs))
