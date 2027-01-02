"""웅장한 곡 3개 + 북 시각표(2027-01-02). '자랑스러운 실화'용. 화면을 북소리에 맞출 때는 mil/px_beat.py가 시각표를 읽는다
python audio/epic.py → audio/bgm/{glory,surge,rise}.wav 와 같은 이름 .json(박자·북 치는 시각·세기·구간)
glory = 금관·큰북 행진(산업·수출·비행) / surge = 대북·징, 우리 가락 다섯 음(명량·신기전) / rise = 벅차게 차오르는 느린 곡(구조·모금)
첫 박부터 터지는 곡(사용자 요청 2027-01-02): blast = 빠르고 날카로운 돌격(140박) / charge = 대북 난타, 우리 가락(120박) / triumph = 밝은 승리 행진(100박). 중간에 숨을 고르고 한 번 더 터진다
모두 칩튠 파형(사각파·삼각파·노이즈)만 쓴다. 휴대폰 스피커는 낮은 소리를 못 내므로 북마다 중간 높이 소리와 가죽 때리는 소리를 겹친다"""
import json, os
import numpy as np
from synth import SR, OUT, midi, pulse, tri, noise, env, place, soft, save

def sine(f0, f1, n): return np.sin(2 * np.pi * np.cumsum(np.geomspace(f0, f1, n)) / SR)
def dec(n, k): return np.exp(-np.linspace(0, k, n))
def taiko(v=1.0, seed=0, low=1.0):
    """큰북 한 대: 묵직한 몸통 + 휴대폰에서도 들리는 중간 소리 + 가죽 소리"""
    n = int(.95 * SR); m = int(.22 * SR); s = int(.05 * SR); x = sine(118 * low, 46 * low, n) * dec(n, 6)
    x[:m] += sine(330 * low, 150 * low, m) * dec(m, 5) * .9; x[:s] += noise(s, seed + 3, 3) * dec(s, 5) * .75; return x * v
def hit(v=1.0, seed=0):
    """여럿이 함께 내리치는 쾅: 북 셋을 몇 ms씩 어긋나게 + 바닥 울림"""
    n = int(1.9 * SR); x = np.zeros(n)
    for k, (d, lo, a) in enumerate(((0, 1, 1), (.006, 1.12, .6), (.013, .88, .7))): place(x, taiko(a, seed + k, lo), int(d * SR))
    return (x + sine(58, 32, n) * dec(n, 5) * .45 + soft(noise(n, seed + 9, 5), 9) * dec(n, 9) * .5) * v * .62
def rim(seed=0): n = int(.05 * SR); return (noise(n, seed, 2) * .6 + pulse(820, n) * .2) * dec(n, 6)
def gong(f=98, v=1.0):
    """징: 어긋난 배음이 길게 일렁인다"""
    n = int(3.2 * SR); t = np.arange(n) / SR; x = sum(a * np.sin(2 * np.pi * f * r * t + k) for k, (r, a) in enumerate(((1, 1), (1.007, .8), (1.52, .5), (2.03, .45), (2.74, .3), (3.9, .16)))); return x * (1 - np.exp(-t * 60)) * np.exp(-t * 1.3) * v * .3
def cymbal(n, up=False): x = np.diff(noise(n, 77), prepend=0); return x * (np.linspace(0, 1, n) ** 2.6 if up else dec(n, 6)) * .4
def brass(n, ln, duty=.34):
    """금관: 살짝 어긋난 사각파 셋 + 한 옥타브 아래. 시작을 조금 밀어 올려 부는 느낌"""
    f = midi(n) * np.where(np.arange(ln) < .05 * SR, .985 + .015 * np.minimum(1, np.arange(ln) / (.05 * SR)), 1); w = lambda k, d: np.where(np.cumsum(f * k) / SR % 1 < d, 1., -1.)
    return soft((w(1, duty) + w(1.004, .5) + w(.996, .25) + w(.5, .5) * .9) / 3.6, 7) * env(ln, a=.03, d=.18, s=.72, r=.07)
def hall(x, wet=.2, sec=1.5):
    """넓은 공간 울림. 끝이 처음으로 이어지게 둥글게 더한다(되풀이해도 이음매가 없다)"""
    n = int(sec * SR); ir = soft(np.random.default_rng(5).normal(0, 1, n), 4) * dec(n, 7); ir /= np.sqrt((ir ** 2).sum()); return x + np.fft.irfft(np.fft.rfft(x) * np.fft.rfft(ir, len(x)), len(x)) * wet

def epic(bpm, bars, root, prog, theme, top, plan, kit, major=False, korea=False, mix=(.30, .20, .20, .62), bright=False):
    """plan = 마디별 구간: o 첫 쾅 / q 조용한 시작 / b 쌓기 / r 숨 고르기(차오름) / d 터짐 / f 끝. prog = 마디별 (근음 차이, 3음 차이), theme·top = 마디별 [(음, 16분음표 길이)]"""
    st = 60 / bpm / 4; spb = int(round(st * 16 * SR)); N = spb * bars; at = lambda b, k=0: int(round((b * 16 + k) * st * SR)); ln = lambda k: int(k * st * SR)
    M, P, Q, D = (np.zeros(N) for _ in range(4)); hits = []; nb = nd = 0
    def H(b, k, v):
        place(D, hit(v, b * 16 + k), at(b, k)); hits.append((round((b * 16 + k) * st, 4), v))
    def T(b, k, v): place(D, taiko(v * .55, b * 16 + k, 1.18 if k % 4 else 1), at(b, k)); hits.append((round((b * 16 + k) * st, 4), round(v * .4, 2)))
    for b, s in enumerate(plan):
        r, th = prog[b % len(prog)]; r += root; ch = [r, r + th, r + 7]; full = s in "df"
        pad_ = sum(tri(midi(c), spb) + tri(midi(c) * 1.005, spb) for c in ([r, r + 7, r + 12] if korea else ch)) / 6; place(P, pad_ * env(spb, a=.1, d=.3, s=.9, r=.1) * (1.35 if full else .8 if s != "r" else 1.1), at(b))
        if s == "o": H(b, 0, 1.); H(b, 8, .7); place(D, cymbal(ln(8), True) * .5, at(b, 8)); korea and place(D, gong(), at(b))
        elif s == "q":                                                                                  # 심장 소리처럼 둥…둥
            H(b, 0, .5); T(b, 3, .5); [place(D, rim(k) * .22, at(b, k)) for k in range(0, 16, 2)]
        elif s == "b":
            H(b, 0, .75); H(b, 8, .6); nb += 1
            for k in kit: T(b, k, .55 + .08 * nb)
            for k in range(16): place(D, rim(k + b) * (.34 if k % 4 == 0 else .18), at(b, k))
        elif s == "r":                                                                                  # 소리는 이어지고 북이 점점 촘촘해진다
            H(b, 0, .6); [T(b, k, .35 + .05 * k) for k in (4, 6, 8, 10, 11, 12, 13, 14, 15)]; place(D, cymbal(spb, True) * 1.1, at(b)); n = spb; place(M, np.where(np.cumsum(np.geomspace(midi(root), midi(root + 24), n)) / SR % 1 < .5, 1., -1.) * np.linspace(0, .22, n) ** 1.4, at(b))
        elif s == "d":
            H(b, 0, 1.); H(b, 6, .6); H(b, 8, .85); H(b, 14, .5) if nd % 2 else None
            for k in kit: T(b, k, .8)
            place(D, cymbal(ln(10)), at(b)) if nd % 2 == 0 else None; korea and nd % 4 == 0 and place(D, gong(), at(b))
            for k in range(16): place(D, rim(k + b) * (.4 if k % 4 == 0 else .2), at(b, k))
        else: H(b, 0, 1.); H(b, 4, .8); H(b, 8, 1.); [T(b, k, .7 + .05 * (k - 12)) for k in (12, 13, 14, 15)]; place(D, cymbal(ln(14)), at(b)); korea and place(D, gong(), at(b, 8))
        # 낮은 줄: 쌓을 때부터 짧게 끊어 달린다
        if s in "bdr":
            for k in range(0, 16, 2 if s != "d" else 1):
                if s == "d" and k % 4 == 3: continue
                n = ln(1.7 if s != "d" else .9); o = 12 if k % 8 == 6 else 0; x = (tri(midi(r - 12 + o), n) + soft(pulse(midi(r + o), n, .5), 9) * .35) * env(n, a=.004, d=.06, s=.55, r=.02); place(Q, x * (1. if full else .7), at(b, k))
        else: n = spb; place(Q, tri(midi(r - 12), n) * env(n, a=.02, d=.5, s=.7, r=.1) * .9, at(b))
        # 가락: 조용할 때는 한 줄, 터질 때는 금관 합주(아래 화음·한 옥타브 위)
        if s in "qb":
            k = 0
            for n_, l in theme[(b - 1) % len(theme)]:
                m = ln(l * .96); v = .30 if s == "q" else .42; place(M, soft(pulse(midi(n_), m, .25), 5) * env(m, a=.02, d=.2, s=.5, r=.06) * v, at(b, k)); k += l
        if full:
            k = 0; L = top[nd % len(top)]; nd += 1
            for n_, l in L:
                m = ln(l * .97); place(M, brass(n_, m) * .95, at(b, k)); pc = [c % 12 for c in (ch if not korea else [r, r + 7, r + 5])]; lo = next(j for j in range(n_ - 3, n_ - 13, -1) if j % 12 in pc); place(M, brass(lo, m) * .6, at(b, k)); nd > 4 and place(M, soft(pulse(midi(n_ + 12), m, .125), 3) * env(m, a=.02, d=.2, s=.4, r=.06) * .22, at(b, k)); k += l
            for k in (0, 6, 8): m = ln(2); place(P, sum(brass(c - 12 if c - 12 > 40 else c, m, .5) for c in ch[::2]) * .5, at(b, k))
    x = hall(M, .30) * mix[0] + hall(P, .25) * mix[1] + Q * mix[2] + hall(D, .16, 1.1) * mix[3]   # 가락·화음·낮은 줄·북
    if bright:                                                                                          # 휴대폰 스피커용 균형: 아주 낮은 소리는 줄이고 금관·가죽 소리를 앞으로
        F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); u = lambda a, b: np.clip(np.log(np.maximum(f, 1) / a) / np.log(b / a), 0, 1); F *= (.78 + .22 * u(60, 220)) * (1 + .3 * u(250, 700)) * (1 - .6 * u(5000, 12000)) * (f > 25); y = np.fft.irfft(F, len(x)); x = y * .30 / np.sqrt((y ** 2).mean())
    sec = {n: round(plan.index(c) * 16 * st, 4) for n, c in (("build", "b"), ("rise", "r"), ("drop", "d"), ("final", "f")) if c in plan}
    runs = [b for b in range(bars) if plan[b] == "d" and (b == 0 or plan[b - 1] != "d")]; t_ = lambda b: round(b * 16 * st, 4); sec["drops"] = [t_(b) for b in runs]      # 터지는 순간 모두
    sec["loud"] = [[t_(b), t_(next((e for e in range(b, bars) if plan[e] not in "df"), bars))] for b in runs]                                                          # 크게 몰아치는 구간
    return x, dict(bpm=bpm, beat=round(st * 4, 5), bar=round(st * 16, 5), dur=round(N / SR, 3), **sec, hits=sorted(hits))

m_, M_ = 3, 4
SONGS = {
    # 36.0초 = 15마디. 레 단조 → 마지막은 밝은 레 장조로 끝난다
    "glory": dict(bpm=100, bars=15, root=50, plan="oqqqbbbrdddddd" + "f", kit=(3, 4, 6, 10, 11, 12), prog=[(0, m_), (0, m_), (-4, M_), (3, M_), (0, m_), (-4, M_), (3, M_), (-2, M_), (0, m_), (-4, M_), (3, M_), (-2, M_), (-4, M_), (-2, M_), (0, M_)],
        theme=[[(62, 8), (69, 8)], [(70, 6), (69, 2), (65, 8)], [(69, 8), (72, 8)], [(69, 4), (74, 4), (77, 8)], [(77, 6), (74, 2), (70, 8)], [(72, 4), (69, 4), (72, 8)]],
        top=[[(74, 6), (76, 2), (77, 8)], [(77, 6), (79, 2), (74, 8)], [(81, 6), (79, 2), (77, 8)], [(79, 6), (77, 2), (76, 8)], [(77, 4), (79, 2), (81, 2), (82, 8)], [(84, 4), (82, 4), (79, 4), (84, 4)], [(86, 16)]]),
    # 36.0초 = 18마디. 라 계면조 느낌(라·도·레·미·솔)
    "surge": dict(bpm=120, bars=18, root=45, korea=True, plan="oqqqbbbbr" + "dddddddd" + "f", kit=(2, 3, 6, 10, 11, 12, 14), prog=[(0, m_), (0, m_), (-2, M_), (0, m_), (0, m_), (-2, M_), (5, m_), (0, m_), (-5, m_), (0, m_), (-2, M_), (5, m_), (0, m_), (0, m_), (-2, M_), (5, m_), (-5, m_), (0, m_)],
        theme=[[(69, 6), (72, 2), (69, 8)], [(67, 6), (64, 2), (67, 8)], [(69, 3), (72, 3), (74, 2), (76, 8)], [(76, 6), (74, 2), (72, 4), (69, 4)], [(74, 6), (72, 2), (67, 8)], [(69, 4), (74, 4), (72, 4), (74, 4)], [(76, 12), (79, 4)]],
        top=[[(76, 3), (76, 1), (79, 2), (81, 6), (79, 4)], [(79, 6), (76, 2), (74, 8)], [(74, 3), (76, 3), (79, 2), (81, 8)], [(81, 4), (79, 2), (76, 2), (76, 8)], [(81, 3), (81, 1), (84, 2), (86, 6), (84, 4)], [(86, 6), (84, 2), (79, 8)], [(81, 3), (84, 3), (86, 2), (86, 8)], [(88, 6), (86, 2), (84, 4), (79, 4)], [(81, 16)]]),
    # 36.0초 = 12마디. 바 장조
    "rise": dict(bpm=80, bars=12, root=53, major=True, plan="oqqbbr" + "ddddd" + "f", kit=(4, 6, 12, 14), prog=[(0, M_), (0, M_), (-5, M_), (-3, m_), (-7, M_), (-5, M_), (0, M_), (-5, M_), (-3, m_), (-7, M_), (-5, M_), (0, M_)],
        theme=[[(65, 8), (72, 8)], [(67, 6), (69, 2), (64, 8)], [(69, 8), (74, 8)], [(74, 6), (72, 2), (70, 8)]],
        top=[[(72, 4), (77, 4), (81, 8)], [(79, 6), (77, 2), (76, 8)], [(77, 4), (81, 4), (86, 8)], [(84, 6), (82, 2), (81, 4), (77, 4)], [(79, 4), (81, 4), (84, 8)], [(89, 16)]]),
    # ---- 첫 박부터 터지는 곡. 모두 36.0초 ----
    # 21마디. 마 단조. 두 번째 터짐 18.86초
    "blast": dict(mix=(.34, .22, .15, .60), bright=True, bpm=140, bars=21, root=52, plan="dddddddd" + "qb" + "r" + "ddddddddd" + "f", kit=(2, 3, 4, 7, 10, 11, 12, 13), prog=[(0, m_), (-4, M_), (3, M_), (-2, M_), (0, m_), (-4, M_), (5, m_), (-5, M_), (0, m_), (-4, M_), (-5, M_), (0, m_), (-4, M_), (3, M_), (-2, M_), (0, m_), (-4, M_), (5, m_), (-2, M_), (-5, M_), (0, M_)],
        theme=[[(72, 4), (76, 4), (79, 8)], [(71, 8), (76, 8)]],
        top=[[(76, 3), (76, 1), (79, 4), (83, 8)], [(84, 6), (83, 2), (79, 8)], [(83, 3), (81, 3), (79, 2), (86, 8)], [(81, 4), (78, 4), (81, 8)], [(76, 3), (76, 1), (79, 4), (83, 8)], [(84, 4), (86, 4), (88, 8)], [(84, 6), (83, 2), (81, 8)], [(83, 8), (78, 4), (83, 4)],
             [(88, 6), (86, 2), (83, 8)], [(84, 4), (83, 4), (79, 8)], [(86, 6), (83, 2), (79, 8)], [(81, 3), (83, 3), (86, 2), (86, 8)], [(88, 3), (88, 1), (91, 4), (88, 8)], [(91, 4), (88, 4), (84, 8)], [(88, 6), (86, 2), (84, 8)], [(86, 4), (81, 4), (86, 8)], [(83, 4), (87, 4), (90, 8)], [(88, 16)]]),
    # 18마디. 레 계면조 느낌(레·파·솔·라·도). 두 번째 터짐 18.0초
    "charge": dict(mix=(.34, .22, .15, .60), bright=True, bpm=120, bars=18, root=50, korea=True, plan="dddddd" + "bb" + "r" + "dddddddd" + "f", kit=(2, 3, 5, 6, 10, 11, 12, 13, 14), prog=[(0, m_), (0, m_), (-2, M_), (5, m_), (0, m_), (-2, M_), (0, m_), (-2, M_), (-5, m_), (0, m_), (-2, M_), (0, m_), (5, m_), (0, m_), (5, m_), (0, m_), (-5, m_), (0, m_)],
        theme=[[(74, 4), (79, 4), (81, 8)], [(74, 6), (72, 2), (69, 8)]],
        top=[[(86, 2), (86, 2), (84, 2), (81, 2), (86, 8)], [(84, 3), (81, 3), (79, 2), (81, 8)], [(79, 3), (81, 3), (84, 2), (86, 8)], [(89, 4), (86, 2), (84, 2), (81, 8)], [(86, 2), (86, 2), (89, 4), (86, 8)], [(84, 6), (81, 2), (79, 8)],
             [(91, 6), (89, 2), (86, 8)], [(89, 3), (86, 3), (84, 2), (86, 8)], [(84, 2), (84, 2), (86, 4), (89, 8)], [(91, 4), (89, 4), (86, 8)], [(86, 3), (86, 1), (89, 4), (91, 8)], [(93, 6), (91, 2), (89, 8)], [(86, 3), (89, 3), (91, 2), (93, 8)], [(91, 4), (89, 4), (84, 8)], [(86, 16)]]),
    # 15마디. 사 장조. 두 번째 터짐 16.8초
    "triumph": dict(mix=(.34, .22, .15, .60), bright=True, bpm=100, bars=15, root=55, major=True, plan="dddd" + "qb" + "r" + "ddddddd" + "f", kit=(3, 4, 6, 7, 10, 12, 14, 15), prog=[(0, M_), (-5, M_), (-3, m_), (-7, M_), (0, M_), (-7, M_), (-5, M_), (0, M_), (-5, M_), (-3, m_), (-7, M_), (0, M_), (-7, M_), (-5, M_), (0, M_)],
        theme=[[(76, 4), (79, 4), (84, 8)], [(74, 6), (71, 2), (79, 8)]],
        top=[[(79, 3), (79, 1), (83, 4), (86, 8)], [(84, 3), (83, 3), (81, 2), (86, 8)], [(88, 6), (86, 2), (83, 8)], [(84, 4), (86, 4), (88, 8)],
             [(91, 6), (90, 2), (86, 8)], [(90, 4), (88, 4), (86, 8)], [(88, 3), (86, 3), (83, 2), (88, 8)], [(84, 4), (86, 4), (88, 8)], [(91, 4), (86, 4), (83, 8)], [(88, 6), (86, 2), (84, 8)], [(86, 4), (88, 4), (90, 8)], [(91, 16)]]),
}
if __name__ == "__main__":
    import sys
    for k, a in SONGS.items():
        if sys.argv[1:] and k not in sys.argv[1:]: continue
        x, m = epic(**a); save(x * 1.1, f"{OUT}/bgm/{k}.wav"); json.dump(m, open(f"{OUT}/bgm/{k}.json", "w")); print(k, m["dur"], "초, 터짐", m["drops"], "초, 북", len(m["hits"]))
