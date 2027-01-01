"""MD127 참여형 3D: '목격' 장면. 낮 카페에서 손목시계를 가리키며 열여덟 시에 보자는 사람과 갸우뚱하는 친구. 생활관 부품(assets_px_room) 사용, 상표 없음.
샷: w(48장, 15fps = 3.2초)
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_clockfun.py w px3/MD127 [장번호]"""
from assets_px_room import *
F = 15
sg = lambda t, a, b: max(0.0, min(1.0, (t - a) / (b - a)))
def s_w():
    """카페 탁자 뒤에 나란히 앉은 두 사람. 벽시계(12시간)는 6시"""
    shell((0,), z=1.62, w=.95, h=.66, left=False); dial_face(T3(-1.30, 2.44, 1.90), False, "wc", .27)
    for a, l, w in ((180, .13, .018), (0, .20, .012)): bx(f"wh{a}", T3(-1.30, 2.38, 1.90) @ E(0, a, 0) @ T3(0, 0, l / 2), (w, .01, l / 2), "gun", 0)
    bx("tb", T3(0, -.62, .60), (1.25, .40, .035), "wood", .012); bx("tc", T3(0, -.64, .637), (.95, .30, .006), "cream", 0)
    for x, c in ((-.62, "teal"), (.16, "mustard")): rod(f"cu{x}", (x, -.80, .645), (x, -.80, .80), .060, c, .070, 18); rod(f"cf{x}", (x, -.80, .775), (x, -.80, .79), .062, "burnt", verts=18); rod(f"cs{x}", (x, -.80, .64), (x, -.80, .655), .12, "paper", verts=20)
    rod("pot", (1.50, 1.9, 0), (1.50, 1.9, .42), .17, "red", .22, 18)
    for k in range(9): a = k * 2.4; h = .75 + .09 * (k % 4); rod(f"pl{k}", (1.50, 1.9, .4), (1.50 + .30 * math.cos(a), 1.9 + .25 * math.sin(a), h + .35), .035, "blanket" if k % 2 else "teal", .09, 8)
    for x in (-.44, .46): bx(f"ch{x}", T3(x, .42, .72), (.30, .035, .34), "wood", .02)
    LK = dict(hat="hair", bot="denim", boot="boot", anchor="pel")
    def b(f, i):
        t = i / F; k = ease(sg(t, .15, .5)); tap = abs(math.sin(t * 9)) * (t > .55) * (1 - sg(t, 1.9, 2.1)); nod = math.sin(t * 9) * 3 * (t > .55); q2 = ease(sg(t, .9, 1.3)); q3 = ease(sg(t, 2.1, 2.4)); lp = lambda a, c, u: tuple(p + (q - p) * u for p, q in zip(a, c))
        A = person("a", pose(pel=(0, 0, .60), hip=(0, 0, 0), chest=(4 - 6 * k, 0, 6), head=(-2 + nod, 3, 16 - 10 * k), fl=(.42, .13, .1), fr=(.42, -.13, .1), hl=lp((.34, .16, .86), (.38, .08, 1.02), k), hr=lp((.36, -.16, .86), (.44, -.06 + .05 * tap, 1.08 + .06 * tap), k), el=(-.2, 1, -.4), er=(-.2, -1, -.2), grip=.8), dict(LK, top="mustard"), (), M=T3(-.44, .02, 0) @ E(0, 0, -78), res=.0105)
        H = A["hl"]; c = H.translation if hasattr(H, "translation") else V(H); rod("wb", c + V((.035, -.01, -.045)), c + V((.055, -.015, -.085)), .062, "gun", verts=18); rod("wf", c + V((.02, -.062, -.05)), c + V((.02, -.085, -.05)), .042, "cream", verts=18)
        person("b", pose(pel=(0, 0, .60), hip=(0, 0, 0), chest=(2, 3 * q2, -4), head=(-3 - 5 * q3, -14 * q2 * (1 - q3) + 12 * q3, 10 * q2 + 2 * math.sin(t * 3)), fl=(.42, .13, .1), fr=(.42, -.13, .1), hl=lp((.36, .15, .86), (.34, .09, 1.07), q2), hr=(.36, -.15, .86), el=(-.2, 1, -.6), er=(-.3, -1, -.3), grip=.7), dict(LK, top="blue"), (), M=T3(.46, .02, 0) @ E(0, 0, -104), res=.0105)
        return dict(cam=((.10 - .16 * t / 3.2, -3.20, 1.40), (.02, .0, 1.13), 40), a=dict(a=V((-.44, -.2, 1.62)), b=V((.46, -.2, 1.62)), hz=V((0, 90000, .6))))
    return loop(48, b, ((.10, -3.20, 1.40), (.02, 0, 1.13), 40), sun=V((.55, -.70, .60)).normalized(), amb=.24)
if __name__ == "__main__": main(dict(w=s_w))
