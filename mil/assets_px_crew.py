"""MD140 참여형 3D: 전차 안(개략)에서 포탄을 안고 들썩이는 장전수 캐릭터. 특정 전차·부대 아님, 포탄은 assets_px_loader의 단순화한 모양.
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_crew.py w px3/MD140 [장번호]"""
from assets_px_loader import *
import assets_px_people as PL, assets_px_doll as DL
from assets_px_people import T3, E, V, bx, person, pose, loop, ease
from mathutils import Matrix
CW = ((5.2, -.25, 1.45), (0, -.02, 1.16), 62)
def s_w(n=24):
    bx("w0", T3(-1.1, 0, 1.3), (.05, 2.4, 1.8), "intr", 0); rn = random.Random(4)
    for i in range(7):
        y = -1.9 + i * .62; bx(f"pn{i}", T3(-.98, y, 2.05 + rn.uniform(-.05, .05)), (.10, .25, .24), ("leo", "k2", "wallm")[i % 3], .02); bx(f"pl{i}", T3(-.98, y, 1.10 + rn.uniform(-.1, .1)), (.08, .26, .34), ("wallm", "leo", "k2")[i % 3], .02)
        for j in range(3): rod(f"kb{i}{j}", (-.88, y - .12 + j * .12, 2.10), (-.84, y - .12 + j * .12, 2.10), .035, ("lampo", "boxr", "steel")[(i + j) % 3], None, verts=10)
    for j in range(3): rod(f"cb{j}", (-.86, -2.4, 1.60 + j * .07), (-.86, 2.4, 1.66 + j * .05), .025, ("boxr", "rub", "lampo")[j], None, verts=8)
    bx("fl", T3(0, 0, -.03), (1.2, 2.4, .03), "rub", 0); bx("bn", T3(-.45, .95, .35), (.35, .35, .35), "k2", .03); bx("bn2", T3(-.45, -1.05, .30), (.35, .35, .30), "wallm", .03)
    def b(p, i):
        w = math.tau * i / n; up = max(0, math.sin(w)); dz = .07 * up; M = E(0, 0, 4 * math.sin(w)); S_ = T3(.34, 0, .86 + dz) @ E(0, -14 + 4 * math.sin(w + .6), 0) @ E(0, 0, 90)
        hl, hr = S_ @ V((.20, .0, -.11)), S_ @ V((-.20, .0, -.11)); q = person("p", DL.reach(pose(hip=(2, 0, 0), chest=(-5 - 3 * up, 0, 0), head=(3 - 3 * up, 5 * math.sin(w), 6 * math.sin(w * 2)), kl=(1, .25, 0), kr=(1, -.25, 0)), M, hl=hl, hr=hr), dict(hat="helm", hatc="uni2"), ("vest", "belt"), M=M)
        e = empty("se", (0, 0, 0)); r = shellround("sr", e, "a"); e.matrix_world = S_ @ Matrix.Scale(.98, 4) @ E(0, 0, 0); return dict(a=dict(head=q["head"], sh=S_ @ V((0, 0, 0))))
    return loop(n, b, CW, a={}, sun=(.8, .5, .8), amb=.28)
def s_x(n=24): q = s_w(n); q["cam"] = (*CW[:2], 30); return q          # 보기 그림용: 124x100으로 잘라 쓰는 작은 크기
if __name__ == "__main__": PL.main(dict(w=s_w, x=s_x))
