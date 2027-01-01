"""MD137 참여형 3D: 첫 발을 쏘고 제일 놀란 사람. 노을 사격장은 assets_px_range 그대로(개략, 특정 부대 시설 아님).
샷: j(조준하며 떨다가 탕! 몸이 들썩, 눈이 동그래져 굳음 → 옆 둘이 쳐다봄 → 왼손으로 어깨를 문지른다 84장)
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_firstshot.py j px3/MD137 [장번호]"""
from assets_px_range import *
import assets_px_range as RG, assets_px_doll as DL
SHOT = .30
def s_j(n=84):
    rng(); mat3(-.95, 1.35, 7)
    def man(nm, t, y, x=0.0, yaw=0.0, aim=True, rub=0.0, shake=0.0, back=0.0, lift=0.0, pitch=0.0, res=.0115):
        M = T3(x - .66 - back, y + .22, .20 + lift) @ E(0, 0, -9) @ E(0, 90 - 16 * pitch, 0); inv = M.inverted(); loc_ = lambda v: tuple(inv @ v); Rf = T3(x - .215 - back * 1.3, y - .105, .335 + lift * .8 + shake) @ E(0, -9 * pitch) if aim else T3(x - .10, y - .16, .075) @ E(80, 0, 4)
        hl = Rf @ V((.16, .035, -.02)) if aim else V((x + .05, y + .30, .14)); hr = Rf @ V((-.085, 0, -.05)) if aim else V((x + .04, y - .22, .12))
        if rub > 0: p = V((x - .30, y - .13, .43)); hl = hl.lerp(p + V((.05 * math.sin(t * 13), 0, .035 * math.cos(t * 13))), rub)
        q = person(nm, pose(pel=(0, 0, 0), hip=(-3, 0, 0), chest=(-24 - 10 * pitch, 0, 4), head=(-52 - 8 * pitch, 10 + 6 * math.sin(t * 15) * rub, yaw), hl=loc_(hl), hr=loc_(hr), el=tuple(inv.to_3x3() @ V((.1, .5, -1))), er=tuple(inv.to_3x3() @ V((-.1, -.75, -1))), fl=(-.02, .34, -.83), fr=(-.02, -.30, -.83), kl=(1, .3, 0), kr=(1, -.3, 0), tl=(62, 42), tr=(62, 42)), dict(hat="helm", hatc="helm", hand="skin", reach=1), ("belt",), M=M, res=res); rifle(Rf, nm + "r"); return q, Rf
    def b(f, i):
        t = i / 12; a = t - SHOT; k = min(1, a / .05) * math.exp(-max(0, a - .05) * 4.2) if a >= 0 else 0; look = ease((a - .55) / .3) * (1 - ease((a - 4.6) / .5)); dn = ease((a - 2.1) / .4)
        q, Rf = man("s", t, 0, yaw=-26 * look * (1 - dn * .5), aim=True, shake=(.006 * math.sin(t * 40) if a < 0 else .004 * math.sin(t * 34) * (a < 2)), back=.13 * k, lift=.10 * k, pitch=k + .25 * ease(a / .3) * (1 - dn) if a >= 0 else 0) if dn < .05 else man("s", t, 0, yaw=-26 * look * .6, aim=False, rub=ease((a - 2.25) / .3))
        g = [ease((a - .45 - .15 * j) / .25) for j in (0, 1)]; o, _ = man("o", t, 1.35, yaw=-62 * g[0], res=.014, shake=.003 * math.sin(t * 20)); p, _ = man("p", t + 1, 2.70, yaw=-62 * g[1], res=.014, shake=.003 * math.sin(t * 17))
        return dict(a=dict(**ANC(Rf), sh=q["shoR"], head=q["head"], hz=V((0, 90000, 1.25))))
    return loop(n, b, ((2.55, -2.75, 1.25), (-.10, .48, .50), 46))
if __name__ == "__main__": main(dict(j=s_j))
