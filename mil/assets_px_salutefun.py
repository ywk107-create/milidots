"""MD139 참여형 끝 장면 3D: 나란히 선 우리 군 병사 셋이 차례로 '착' 경례한다(1번 → 2번 → 3번). 배경은 assets_px_salute의 개략 연병장, 계급·부대 표지 없음.
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_salutefun.py h px3/MD139 [장번호]"""
from assets_px_salute import *
CH = ((10.5, .16, 1.70), (0, .16, 1.20), 66); YP = (-.90, 0, .90); T0 = (.30, .75, 1.20); DUR = .22
def s_h(n=60):
    yard(); modern(-8.5)
    def an(p, i):
        t = i / 12; A_ = {}
        for j, y in enumerate(YP):
            u = max(0, min(1, (t - T0[j]) / DUR)); u = 1 - (1 - u) ** 3; b = max(0, t - T0[j] - DUR); ov = .05 * math.exp(-9 * b) * math.cos(b * 30) if t > T0[j] + DUR else 0          # 탁 멈추며 살짝 튕긴다
            sw = math.sin(t * 2.3 + j * 1.9); look = 9 * ease((t - 2.1 - .9 * ((j + 1) % 3)) / .2) * (1 - ease((t - 2.8 - .9 * ((j + 1) % 3)) / .2)) * (1 if j == 0 else -1 if j == 2 else .6)
            q = kor(f"k{j}", stand(chest=(-2 * u + .8 * sw, 0, 0), head=(-1 - 2 * u, 0, look * 2.4)), T3(0, y, 0) @ E(0, 0, (8, 0, -6)[j])); A1 = dict(KSAL, hand=(.140, -.300, .440 + ov)); salute(f"s{j}", q, u, "uni", None, A1=A1); A_[f"h{j}"] = q["head"]; A_[f"w{j}"] = T3(0, y, 0) @ V((.2, -.30, 1.50)); A_[f"f{j}"] = V((.1, y, .05))
        return dict(a=A_)
    return loop(n, an, CH, a=dict(hz=HZ(CH)))
if __name__ == "__main__": main(dict(h=s_h))
