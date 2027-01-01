"""MD133 참여형 3D: 새벽 들판에 선 전차 셋(1·3은 풍선, 2는 쇠 전차 + 지나온 궤도 자국). 부품은 assets_px_balloon 그대로, 부대 표시 없음.
샷: q(셋이 가만히, 풍선은 살짝 출렁 42장) r(같은 자리: 3번 → 1번이 푸슉 주저앉고 2번만 남는다 66장)
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_balquiz.py q,r px3/MD133 [장번호]"""
from assets_px_balloon import *
TP = [((-3.3, 11.2), 207), ((2.3, 5.0), 203), ((-1.3, -1.0), 209)]; CQ = ((.2, -20.5, 9.0), (.15, 4.1, 1.0), 41); OUT3, OUT1 = .35, 1.35             # 바람 빠지는 시각(초)
def field3():
    flat = lambda x, y: np.asarray(x) * 0 + (pn(x, y, 12) - .5) * .12; far = lambda x, y: flat(x, y) + gh(x, y) * sm(24, 40, y); meadow((-30, 30), (-16, 220), far, tufts=900, seed=8, keep=lambda x, y: any(math.hypot(x - p[0], y - p[1]) < 3.6 for p, _ in TP)); forest(40, 54, h=far)
    b = []
    for i, (p, yaw) in enumerate(TP):
        if i == 1: k = sherman(); k["root"].location = (*p, .02); k["root"].rotation_euler[2] = R(yaw); trail(p, yaw, bend=.012); b.append(None)
        else: B = Balloon(res=.032); B.root.location = (*p, .02); B.root.rotation_euler[2] = R(yaw); b.append(B)
    return b
def anc():
    a = {f"t{i}": V((*p, 1.3)) for i, (p, _) in enumerate(TP)}; a.update({f"b{i}": V((p[0], p[1] - 1.9, 0)) for i, (p, _) in enumerate(TP)}); p, y = TP[1]; a["tr"] = V((p[0] - 5.0 * math.cos(R(y)), p[1] - 5.0 * math.sin(R(y)), 0)); return a
def s_q():
    b = field3()
    def an(i): w = 6.2832 * i / 42; b[0].set(1, .55 * math.sin(w * 2) + .2 * math.sin(w * 3 + 1), .25, w * 2); b[2].set(1, .55 * math.sin(w * 2 + 2) + .2 * math.sin(w * 3), .25, w * 2 + 1); return dict(a={})
    return shot(CQ, anc(), n=42, anim=an, sun=SUNF)
def s_r():
    b = field3()
    def an(i):
        t = i / 12
        for j, t0 in ((2, OUT3), (0, OUT1)): u = float(sm(0, 1.05, t - t0)); e = max(0, t - t0); b[j].set(max(.05, 1 - .95 * u), .5 * math.sin(t * 7) + 1.6 * math.sin(e * 22) * math.exp(-e * 1.6) * (e > 0), .25 + .5 * u, t * 6)
        return dict(a={})
    return shot(CQ, anc(), n=66, anim=an, sun=SUNF)
if __name__ == "__main__": main(dict(q=s_q, r=s_r))
