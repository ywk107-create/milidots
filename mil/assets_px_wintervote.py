"""MD141 참여형 끝 장면 3D: 눈 쌓인 들판에서 몸을 웅크리고 발을 동동 구르는 병사(되풀이 24장). 부대·시설 표시 없음, 개략.
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_wintervote.py sv px3/MD141 [장번호]"""
from assets_px_snow import *
CV = ((6.3, -.15, 1.85), (0, .0, 1.22), 60)
def s_sv(n=24):
    h = lambda x, y: gs(np.asarray(y) * 1.0 + 30, np.asarray(x) + 40) * 1.3 + np.clip((-np.asarray(x) - 7) / 16, 0, 1) ** 1.3 * 5.5
    ground(h, (-34, 5), (-16, 16), "snow"); rn = random.Random(6)
    for k in range(20): x, y = -rn.uniform(5, 20), rn.uniform(-10, 10); pine(x, y, float(h(np.array(x), np.array(y))) - .05, rn.uniform(2.6, 4.6), 700 + k, snow=True)
    Z0 = float(h(np.array(0.), np.array(0.))) + .01
    def b(p, i):
        w = math.tau * i / n; sh = .012 * math.sin(i * math.pi); st = max(0, math.sin(w * 3)) * .09; s2 = max(0, -math.sin(w * 3)) * .09; M = T3(0, sh, Z0) @ E(0, 0, 4 + 2.5 * sh * 60)
        k = pose(pel=(0, 0, .80), hip=(6, 0, 0), chest=(5, 0, 2 * math.sin(w)), head=(1 + 2 * math.sin(w * 2), 3 * math.sin(w), 9 * math.sin(w)), fl=(0, .12, .09 + st), fr=(0, -.12, .09 + s2), kl=(1, .3, 0), kr=(1, -.3, 0), el=(.1, 1, -.5), er=(.1, -1, -.5))
        r_ = .02 * math.sin(w * 4); hl, hr = M @ V((.43, .085 + r_, .86 + r_)), M @ V((.43, -.085 + r_, .86 - r_)); q = person("p", reach(k, M, hl=hl, hr=hr), dict(WINTER, hat="helm", hand="glove"), ("belt", "scarf"), M=M); return dict(a=dict(head=q["head"], hl=q["hl"], hr=q["hr"]))
    return loop(n, b, CV, a=dict(hz=V((-90000, 0, 1.85))), sun=(.7, .6, .7), amb=.30)
if __name__ == "__main__": main(dict(sv=s_sv))
