"""MD124 참여형 3D(추억 장면): 생활관 책상 위 야식 셋과 '한 젓가락만' 하던 사람. 상표 없는 가상의 봉지·컵·접시.
샷: k(봉지·컵라면·만두가 툭툭 놓이고 번호 차례대로 폴짝, 병사가 눈으로 고른다 41) l(옆에서 젓가락이 쓱 → 한 젓가락에 면이 다 딸려 올라간다 → 빈 냄비를 보는 주인 106)
사용: MIL_GPU=OPTIX .venv-bpy/Scripts/python mil/assets_px_snack.py k,l px3/MD124 [장번호]"""
from assets_px_ramen import *
HOP0, HOPD = .95, .40                                                               # 번호표 눈길(V.turn)과 같은 박자
def cup(M):
    """상표 없는 컵라면: 골이 진 종이컵, 반쯤 젖힌 뚜껑, 면"""
    lathe("cu", M, [(.02, .012), (.084, .012), (.086, 0), (.090, .004), (.118, .195), (.126, .200), (.126, .209), (.116, .209), (.106, .165), (.02, .160)], "xwh", 40); lathe("cub", M, [(.1005, .066), (.1130, .150), (.1136, .150), (.1011, .066)], "red", 40)
    for j in range(3): tube(f"cw{j}", [M @ V((q * math.sin(a), -q * math.cos(a), z)) for a in np.linspace(-.95, .95, 30) for z in [.090 + j * .019 + .006 * math.sin(a * 17 + j)] for q in [.1035 + (z - .066) * .149]], .0042, "winl", 6)
    for j in range(12): a = j * 2.4; r = .012 + .0072 * j; tube(f"cn{j}", [M @ V((r * math.cos(a + s * 4.2) * (1 + .12 * math.sin(s * 21)), r * math.sin(a + s * 4.2) * (1 + .12 * math.sin(s * 21)), .181 + .006 * math.sin(s * 15 + j))) for s in np.linspace(0, 1, 30)], .0078, "winl")
    vs, N = [], 14                                                                  # 뚜껑: 뒤쪽은 붙어 있고 앞쪽이 말려 올라간다
    for i in range(N + 1):
        y = -.126 + .252 * i / N; w = math.sqrt(max(0, .128 ** 2 - y * y)); u = max(0, (.045 - y) / .17); yy = y + .125 * u ** 1.7; z = .212 + .135 * u ** 1.4
        for s in np.linspace(-1, 1, 9): vs.append(M @ V((s * w, yy, z + .012 * u * s * s)))
    mesh("cl", vs, [(i * 9 + j, i * 9 + j + 1, (i + 1) * 9 + j + 1, (i + 1) * 9 + j) for i in range(N) for j in range(8)], "mustard", True)
def dump(nm, M, k=1.0):
    """반달 만두: 통통한 배 + 주름 잡힌 가장자리"""
    nets(nm, lambda p: (lambda q: np.maximum(np.sqrt((q[..., 0] / .074) ** 2 + (q[..., 1] / .040) ** 2 + ((q[..., 2] - .012) / .040) ** 2) * .04 - .04 + .0022 * vn(q / .018), -q[..., 2]))(loc(p, M @ Matrix.Scale(k, 4))), np.array(M.translation) - np.array((.1, .1, .01)), np.array(M.translation) + np.array((.1, .1, .09)), "bone", .0055)
    tube(nm + "r", [M @ V((.074 * k * math.cos(a), .006 * math.sin(a * 11), k * (.012 + .052 * math.sin(a) ** .8 + .005 * abs(math.sin(a * 8))))) for a in np.linspace(.12, pi - .12, 34)], .0066, "cream", 7)
def plate(M):
    lathe("pl", M, [(.01, .010), (.095, .012), (.150, .034), (.156, .034), (.152, .028), (.10, .002), (.01, 0)], "xwh", 44); lathe("plb", M, [(.139, .0305), (.149, .0345), (.1495, .0355), (.139, .0315)], "xbl", 44)
    for j, (x, y, z, a) in enumerate(((-.066, .030, .012, 22), (.066, .034, .012, -16), (0, -.052, .014, 4), (.004, .012, .058, -34))): dump(f"du{j}", M @ T3(x, y, z) @ E(0, 0, a))
CK = ((.0, -3.05, 1.92), (.0, -.95, 1.02), 46); XS3 = (-.315, -.02, .255)
def s_k(n=41):
    room(); desk(props=False); g = []
    for f in (lambda: bag(I4 @ Matrix.Scale(.94, 4), 0), lambda: cup(Matrix.Scale(1.12, 4)), lambda: plate(Matrix.Scale(1.02, 4))):
        with Grp() as q: f()
        g.append(q)
    def b(p, i):
        t = i / 12; pos = []; look = 0
        for j, q in enumerate(g):
            hit = .17 + .16 * j; f = max(0, (hit - t) / .33); e = max(0, t - hit); sq = .11 * math.sin(pi * min(1, e / .2)) if t > hit else 0; h = (.24, .05, .09)[j] * f * f      # 컵·접시는 앞쪽에서 낮게 미끄러져 들어와 첫 화면부터 병사의 눈이 보인다
            for m in range(6):                                                      # 차례대로 폴짝
                a = t - (HOP0 + HOPD * (m * 3 + j))
                if 0 <= a < .30: h += .075 * math.sin(pi * a / .30); look = (-1, 0, 1)[j]
                elif .30 <= a < .42: sq = max(sq, .09 * math.sin(pi * (a - .30) / .12)); look = (-1, 0, 1)[j]
            x = XS3[j] + (0, 0, .14)[j] * f * f; y = DY - (.02, .05, .07)[j] - (0, .30, .22)[j] * f * f; q.set(T3(x, y, DZ + h) @ E(0, 7 * f, 0) @ Matrix.Diagonal((1 + sq * .6, 1 + sq * .6, 1 - sq, 1))); pos.append(V((x, y, DZ + h)))
        yw = -20 + 16 * (look + 1) + 3 * math.sin(t * 5); q = man(seat(chest=(9, 2 * math.sin(t * 4), 0), head=(6, 3 * look, -yw + -4 + 6), hl=(.26, .40, .96 + .03 * math.sin(t * 9)), hr=(.26, -.40, .96 - .03 * math.sin(t * 9))))
        return dict(a=dict(p0=pos[0] + V((0, 0, .36)), p1=pos[1] + V((0, 0, .22)), p2=pos[2] + V((0, 0, .09)), b0=V((XS3[0], DY - .3, DZ)), b1=V((XS3[1], DY - .3, DZ)), b2=V((XS3[2], DY - .3, DZ)), head=q["head"]))
    return loop(n, b, CK, a=dict(hz=HZR), sun=SUNR, amb=.22)
CL_ = ((.06, -3.35, 1.90), (.05, -.80, 1.265), 45)
def s_l(n=106):
    """주인(왼쪽)이 젓가락을 들자마자 옆에서 젓가락이 들어와 한 번에 다 가져간다"""
    room(); desk(props=False); X, Y = .03, DY - .05; pot(X, Y, DZ); wl = PZ; lathe("mg", T3(-.62, DY - .16, DZ), [(.02, .01), (.055, .01), (.058, .14), (.064, .142), (.064, .0), (.02, 0)], "blue", 24)
    KEEP_ = {(1, 0), (5, 1), (8, 2)}
    def b(p, i):
        t = i / 12; lean = ease((t + .15) / .55); dip = ease((t - .25) / .3); up = ease((t - .62) / .85); sl = ease((t - 1.55) / 1.0); aft = ease((t - 2.65) / .4); w = math.sin(t * 6)
        sad = ease((t - 1.0) / .5); q = man(seat(chest=(6 + 3 * aft, 2 * math.sin(t * 3) * (1 - aft), 0), head=(2 + 9 * aft - 7 * sad * (1 - aft), 4 * math.sin(t * 2.1) * (.3 + aft), (26 * sad - 20 * aft) + 3 * math.sin(t * 1.7)), hl=(.30, .30, .93), hr=(.36, -.36, 1.14 - .07 * aft + .02 * w * (1 - aft)), er=(-.3, -1, -.3), gr=(1, .3, -.2)), .86, M=T3(-.30, -.36, .20) @ E(0, 0, -90)); h = q["hr"]
        for s in (-1, 1): rod(f"ok{s}", h + V((-.05, .03, .10)), h + V((.17, -.14 + .012 * s, -.06 + .012 * s)), .0090, "rust", .0062, 8)
        tip = V((X + .05, Y - .02, wl + .03)) + V((.10 * (1 - dip), 0, .24 * (1 - dip)))
        nod = math.sin(t * 13) * aft; M2 = T3(.35 + .10 * (1 - lean), -.36, .20) @ E(0, 0, -90); ps = seat(chest=(9 + 5 * lean - 6 * aft, -7 * lean + 5 * aft, 0), head=(-6 + 3 * nod + 3 * aft, -4 * lean + 2 * aft, -15 * lean + 17 * aft), hl=(.28, .34, .93), er=(-.3, -1, -.1), gr=(1, .3, -.2))
        import assets_px_doll as DL
        mo = V((.275, -.68, 1.235)); tp = tip.lerp(V((.17, Y + .06, 1.34)), up).lerp(mo, sl); tp = tp.lerp(V((.15, -.95, .97)), aft); hp = tp + V((.13, .10, .09)) if aft < .01 else tp + V((.12, .10, .08)); f = person("f", DL.reach(pose(**ps), M2, hr=hp, size=.86), dict(hat="hair", hatc="rust", top="khaki", bot="uni", size=.86, anchor="feet"), (), M=M2); hh = f["hr"]
        for s in (-1, 1): rod(f"fk{s}", hh + (hh - tp).normalized() * .12 + V((0, .012 * s, .012 * s)), tp + V((.010, .007 * s, .007 * s)), .0095, "wood", .0065, 8)
        pond("br", X, Y, .288, ripple(max(0, t - .45), .020, wl - .03 * up), "xor"); c = T3(X, Y, wl).translation
        for k in range(ROWS):                                                       # 냄비에 남은 면: 들어 올리는 만큼 줄어든다
            for l in range(LAY):
                if (k, l) in KEEP_ or ((k * 5 + l * 7) % 33) / 33 > up * 1.15: tube(f"n{k}_{l}", loose(k, l, .265, wl - .03 * up, t) + np.array([c.x, c.y, 0]), .0114, "winl")
        garnish(X, Y, wl - .03 * up, t)
        if dip > .6 and sl < .97:                                                   # 한 젓가락(면 한 뭉치)
            z0 = wl + .30 * sl; L_ = max(.03, (tp.z - wl) * (1 - sl) + .34 * sl * (1 - sl))
            for k in range(30):
                x = (k % 15 - 7) * .0115; y = (k // 15 - .5) * .035; s_ = np.linspace(0, 1, 30); tube(f"hn{k}", np.stack([tp.x + x * (1 + .9 * s_ * (1 - sl)) + .010 * sin(s_ * 20 + k * 1.9) + .02 * w * s_, tp.y + y + .012 * cos(s_ * 17 + k), tp.z + .022 * (1 - (abs(k % 15 - 7) / 7) ** 2) - L_ * (1 + .08 * math.sin(k * 2.3)) * s_], -1), .0112, "winl")
        return dict(a=dict(tip=tp, wl=V((X, Y, wl)), own=q["head"], fr=f["head"], pot=V((X + .25, Y - .20, DZ + .12))))
    return loop(n, b, CL_, a=dict(hz=HZR), sun=SUNR, amb=.22)
if __name__ == "__main__": main(dict(k=s_k, l=s_l))
