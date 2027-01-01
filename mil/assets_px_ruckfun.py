"""MD128 참여형 3D: 새벽 오르막에서 뒤에 선 전우가 앞사람 배낭을 밀어 준다(추억 장면). 사람·배낭은 assets_px_ruck 그대로, 부대 표시 없음.
샷: p(108장, 12fps = 9초)
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_ruckfun.py p px3/MD128 [장번호]"""
from assets_px_ruck import *
GZ = .20                                                                                    # 오르막 기울기(높이/거리)
def shear(objs):
    """땅·울타리·나무를 기울기만큼 올린다(나무는 곧게 선 채)"""
    bpy.context.view_layer.update()
    for o in objs:
        if o.type != "MESH": continue
        if o.data.users > 1: o.data = o.data.copy()
        M = np.array(o.matrix_world); n = len(o.data.vertices); v = np.empty(n * 3, np.float32); o.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; v[:, 2] += GZ * v[:, 0]
        o.matrix_world = Matrix.Identity(4); o.data.vertices.foreach_set("co", v.astype(np.float32).ravel()); o.data.update()
def s_p(n=108):
    with Grp() as g:
        camp(5, 1); rn = random.Random(3); [S.rock(rn.uniform(-6, 6), rn.choice((-1, 1)) * rn.uniform(.9, 1.5), rn.uniform(.07, .16), 200 + k) for k in range(14)]; LD.tufts("tp", [(rn.uniform(-7, 7), -rn.uniform(.9, 2.2), .02) for _ in range(60)], .2, "uni", 8, 9)
    shear([o for o, _ in g.o])
    leg = lambda v: {k: walk(v, st=.22, lift=.10, arm=.12, slope=GZ)[k] for k in ("fl", "fr", "tl", "tr", "kl", "kr")}
    fm = lambda v: pose(chest=(13, 0, 0), head=(4 + 5 * math.sin(6.2832 * v), 3 * math.cos(6.2832 * v), -24), hl=(.30, .17, 1.20), hr=(.30, -.17, 1.20), el=(-.3, 1, -.6), er=(-.3, -1, -.6), **leg(v))
    bm = lambda v: pose(chest=(12, 0, 0), head=(-8 + 3 * math.sin(6.2832 * v), 0, -30), hl=(.74, .10, 1.24), hr=(.74, -.10, 1.24), el=(-.2, 1, -.5), er=(-.2, -1, -.5), gl=(1, 0, .3), gr=(1, 0, .3), grip=.15, **leg(v))
    F_ = Man(None, "f", False, ps=fm, pn=12); B_ = Man(None, "b", True, ps=bm, pn=12, hat="cap"); F_.gz = B_.gz = GZ
    def an(i):
        w = i / 15.0; x = -2.6 + .60 * w; sh = sum(math.exp(-(i - k) / 5) * (1 - math.exp(-(i - k) * 1.2)) for k in (16, 46, 76, 100) if i >= k)          # 한 번씩 힘껏 민다
        p = F_.at(i, 1 - .35 * sh, .7, red=.25, pv=w % 1, mv=x + .57 + .10 * sh, sw=1.6); b = B_.at(i, 1, .3, 1, pv=(w + .46) % 1, mv=x - .57 + .05 * sh, sw=1.0, ph=.3)
        c = (V((x + 1.84, -6.1, 1.75 + GZ * x)), V((x + .15, 0, 1.17 + GZ * x)), 62); return dict(cam=c, a=dict(hz=HZ(c), f=p["head"], b=b["head"], pk=p["pk"], hd=p["pk"] + V((-.15, -.12, 0))))
    c0 = ((-.9, -6.0, 1.23), (-2.58, 0, .65), 62); return dict(sun=V((.42, -.68, .60)).normalized(), cam=c0, n=n, anim=an, a={}, amb=.34)
if __name__ == "__main__": main(dict(p=s_p))
