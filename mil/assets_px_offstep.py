"""MD144 참여형 첫·끝 장면 3D: 발맞춰 걷는 우리 군 병사 다섯. 앞줄 왼쪽은 혼자 발이 반대, 앞줄 오른쪽은 웃음을 참느라 입을 가린다. 배경은 assets_px_salute의 개략 연병장, 계급·부대 표지 없음.
샷: m(되풀이 18장 = 1.2초 두 걸음) n(24장: 틀리던 발이 점점 맞아 간다)
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_offstep.py m,n px3/MD144 [장번호]"""
from assets_px_salute import *
from assets_px_snow import reach
CO = ((8.6, .15, 1.75), (0, .15, 1.13), 62); ROW = ((0, -.80, 0), (0, 0, 0), (0, .80, 0), (-1.9, -.46, 0), (-1.9, .46, 0)); NC_ = 18
def squad(i, off, lau):
    A_ = {}
    for j, p in enumerate(ROW):
        f = i / NC_ + (off if j == 0 else 0); k = walk(f, .15, .40, 1, arm=.34); M = T3(*p); w = math.tau * i / NC_
        if j == 0: k["head"] = (16 * min(1, off * 2) - 1, 5 * math.sin(w) * off * 2, -16 * off * 2); k["chest"] = (k["chest"][0] + 5 * off * 2, k["chest"][1], k["chest"][2])   # 제 발을 내려다본다
        if j == 2 and lau > 0:
            s = .012 * math.sin(w * 6) * lau; k["head"] = (5 * lau, 7 * lau, 15 * lau); k["pel"] = (k["pel"][0], k["pel"][1], k["pel"][2] + s); H_ = V(k["hr"]).lerp(V((.44, -.02, .90 + s)), lau); k["er"] = (.1, -1, -.6); k = reach(k, M, hr=M @ H_)
        q = person(f"o{j}", k, KS, ("belt",), M); A_[f"h{j}"] = q["head"]; A_[f"f{j}"] = M @ V((.10, 0, .03)); A_[f"t{j}"] = M @ V((0, 0, 2.15))
    return dict(a=A_)
def s_m(n=NC_): yard(); modern(-10.5); return loop(n, lambda p, i: squad(i, .5, 1), CO, a=dict(hz=HZ(CO)))
def s_n(n=24): yard(); modern(-10.5); return loop(n, lambda p, i: squad(i, .5 * (1 - ease((i - 4) / 13)), 1 - ease((i - 2) / 10)), CO, a=dict(hz=HZ(CO)))
if __name__ == "__main__": main(dict(m=s_m, n=s_n))
