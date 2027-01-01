"""참여형 공용 부품: 번호표·O/X 표·질문 카드·고르는 시간·정답 도장·탈락. (MD109~113에서 만듦)
모두 글자층 함수 o(h, t) 안에서 부른다. 안전 영역 밖으로는 저절로 밀려 들어온다. 좌표 (x, y)는 표의 가운데.
  import px_vote as V
  V.ask(h, t, 0, "하나만 총알이 다르다", "몇 번?")           질문 카드(번호 탭 대신 Q). 첫 장면은 t0=-1로 주면 0초부터 다 보인다
  V.badge(h, x, y, "1", t, t0, k=2, label="연기")            번호표. s="O"·"X"면 O/X 표. k=1 작게, 2 기본, 3 표지용. label=옆 이름판
     그림에 붙이기: x, y = ep.at(t, *앵커)로 매 장 새로 구한다. hang=(x, y)를 주면 그 점에 줄로 매달린다
     state="hot"(눈길 가는 중) "win"(정답: 금색+빛살) "out"(탈락: 어두워지고 빨간 줄, 툭 떨어짐). ts=바뀐 시각
  한글 보기·조합 카드 글은 대본 "tr": {"한글": "English"}에 영어를 넣어야 그려진다(없으면 렌더가 멈춤). 번호표는 높이 52라 위아래로 쌓을 때 가운데 간격 56 이상
  V.timer(h, t, a, b)                                        a~b초 고르는 시간 칸이 줄어든다(카드 바로 아래)
  V.turn(t, a, n, per)                                       고르는 동안 차례로 눈길이 갈 번호(0~n-1). state="hot"에 쓴다
  V.stamp(h, x, y, "정답", t, t0)                            빨강 도장이 쿵. V.link(h, p, q, t, t0) 두 표를 사슬로 잇기
  V.gauge(h, x, y, "속도", 72, "km/h", u=.9, t=t, t0=0)       계기판: 작은 이름 + 값 + 눈금줄(u=0~1). 값이 확인되지 않은 구간은 val=None으로 눈금만. x, y=가운데
  V.step(h, t, t0, 1, "뭐가 미나?")                          번호 붙은 짧은 질문(7자 안팎). d초 동안만 카드 자리에 크게. 그 뒤에 원래 카드를 띄운다
  V.combo(h, t, t0, [("어디가", ["종아리", "허벅지", "어깨"]), …])  번호 조합 카드: 줄이 차례로 켜지고 오른쪽 위 숫자 자물쇠가 돈다. 댓글이 '23'처럼 끝난다. SFX += V.combofx(t0, 줄 수, 끝)
  SFX += V.think(a, b) + V.win(t0) + V.out(t0)               틱틱·정답·탈락 소리. 정답 때 ep.shakes에 (t0, 2)도 넣으면 좋다
기존 장면을 그대로 두고 시각만 뒤로: V.late(ep, 장면줄, 밀 초[, 새 시작초]), 소리는 V.later(SFX, 밀 초, a, b). 길이까지 바꾸면 V.pace·V.pacefx
표지에도 표가 보이게: frame = ep.frame = V.cover(ep.frame, lambda h, t: V.badge(h, …, k=3))
점검: python -X utf8 mil/px_vote.py MD109 0.5 2 5.6 …   → out/MD109/look.png / 초 대신 --labels [a b]면 (a~b초) 글자 자리 검사. 구간을 둘로 나눠 동시에 돌리면 빠르다"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import px
from px import INK, NIGHT, STEEL, CREAM, GOLD, FB11, FB22, seg, out_back, out_cubic, in_cubic
RED = ((92, 26, 22), (186, 48, 38), (226, 92, 70)); TEAL = ((14, 54, 60), (24, 104, 112), (104, 176, 166)); KEY = (255, 0, 255)
SIZE = {1: (24, 27, 1), 2: (40, 52, 2), 3: (66, 74, 3)}                                              # k → 너비, 높이, 숫자 배율

def fit(x0, y0, w, h, low=475):
    """상자(w×h)를 안전 영역 안, 자막 위로"""
    y0 = max(px.SAFE_T + 16, min(y0, low - h)); r = px.SAFE_R if y0 + h + 4 <= px.SAFE_Y2 else px.SAFE_R2
    return int(max(px.SAFE_L + 3, min(x0, r - w - 7))), int(y0)
en = px.en
def sub(h, x, y, s, c=px.RED_EN, hl=None):
    """한글 s의 영어 짝을 14px 굵은 글씨로 가운데 (x, y=윗선)에. 카드에 직접 쓴 큰 한글 바로 아래에 둔다(한글 22px 윗선 + 26). 밤하늘 위라면 c=CREAM[2]"""
    e = en(s)
    if e: px._cap_line(ImageDraw.Draw(h), int(x - px.cap_w(e) / 2), y, e, None, c)
def _clip(h, fn):
    """안전 영역을 넘을 수 있는 장식(빛살)만 잘라서 얹는다"""
    g = Image.new("RGB", h.size, KEY); fn(ImageDraw.Draw(g)); m = (np.asarray(g) != KEY).any(-1) & ~px._hidden(); h.paste(g, (0, 0), Image.fromarray((m * 255).astype(np.uint8)))
def _mark(h, cx, cy, s, k, dim):
    """표 속 글씨. O·X는 글꼴 대신 굵은 그림"""
    d = ImageDraw.Draw(h); r = (7, 13, 20)[k - 1]; w = (3, 6, 9)[k - 1]
    if s == "O": c = STEEL[2] if dim else TEAL[1]; d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=w + 2); d.ellipse([cx - r + 1, cy - r + 1, cx + r - 1, cy + r - 1], outline=c, width=w)
    elif s == "X":
        for c, e in ((INK, 2), (STEEL[2] if dim else RED[1], 0)):
            for q in (-1, 1): d.line([cx - r + 1, cy - q * (r - 1), cx + r - 1, cy + q * (r - 1)], fill=c, width=w + e)
    else: px.big(h, (cx + 1, cy), s, STEEL[2] if dim else INK, SIZE[k][2], shadow=None)
def badge(h, x, y, s, t=9e9, t0=-9, k=2, state="", ts=0, label=None, hang=None):
    if t < t0: return
    W_, H_, _ = SIZE[k]; e = en(label) if k > 1 else None; lw = int(max(FB22.getlength(label), px.cap_w(e or ""))) + 15 if label else 0; a = t - ts; dy = -int(26 * (1 - out_back(seg(t, t0, t0 + .28))))
    if state in ("win", "out") and a < 0: state = ""                                                   # 아직 바뀔 때가 아님
    if state == "hot": dy -= 3
    if state == "out": dy += int(7 * out_cubic(seg(a, 0, .2))); x += (0, 3, -3, 2, -1)[min(4, int(a * 30))] if a < .16 else 0
    if state == "win" and a < .25: dy -= int(9 * math.sin(math.pi * a / .25))
    x0, y0 = fit(x - (W_ + lw) / 2, y - H_ / 2 + dy, W_ + lw, H_); x1, y1 = x0 + W_, y0 + H_; d = ImageDraw.Draw(h)
    if hang:
        p = (max(20, min(px.SAFE_R2 - 4, hang[0])), max(104, min(475, hang[1])))
        q = (x0 + W_ // 2, y0 if p[1] < y0 else y1)
        for c, w in ((INK, 4), (GOLD[1], 1)): d.line([*p, *q], fill=c, width=w)
        d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=GOLD[1], outline=INK)
    if state == "win":
        cx, cy = (x0 + x1 + lw) / 2, (y0 + y1) / 2; rx, ry = (W_ + lw) / 2 + 6, H_ / 2 + 6
        def rays(g):
            for i in range(14):
                n = i * math.tau / 14 + .1; f = 2 + (t * 2.2 + (i % 2) * .5) % 1 * 7; c, s_ = math.cos(n), math.sin(n); e = 1 / max(abs(c) / rx, abs(s_) / ry); ln = 9 if a < .3 else 5
                for col, w in ((INK, 5), (GOLD[2 if i % 2 else 1], 2)): g.line([cx + c * (e + f), cy + s_ * (e + f), cx + c * (e + f + ln), cy + s_ * (e + f + ln)], fill=col, width=w)
        _clip(h, rays); d = ImageDraw.Draw(h)
    dim = state == "out"; paper = (NIGHT[1], NIGHT[2], STEEL[1]) if dim else GOLD if state in ("hot", "win") else CREAM
    d.rectangle([x0 + 3, y0 + 3, x1 + lw + 3, y1 + 3], fill=INK)
    if label:
        c, m = STEEL[2] if dim else GOLD[2] if state == "win" else CREAM[2], (y0 + y1) // 2; px.panel(d, [x1 - 1, y0 + 4, x1 + lw, y1 - 4], NIGHT, bevel=1); px.text(d, (x1 + 7, m + (-8 if e else 1)), label, c, FB22, "lm")
        if e: px._cap_line(d, x1 + 7, m + 4, e, e if state in ("hot", "win") else None) if not dim else px.text(d, (x1 + 7, m + 4), e, c, px.F14)
    px.panel(d, [x0, y0, x1, y1], paper, bevel=1); px.brackets(d, [x0 + 4, y0 + 4, x1 - 4, y1 - 4], RED[1] if state in ("win", "hot") else STEEL[1] if dim else GOLD[0], 5 if k > 1 else 3, 0)
    _mark(h, (x0 + x1) // 2, (y0 + y1) // 2, s, k, dim); d = ImageDraw.Draw(h)
    if dim:                                                                                            # 빨간 줄이 쓱 그어진다
        u = seg(a, .05, .2); X = x0 + 3 + (W_ + lw - 6) * u; Y = y1 - 6 - (H_ - 12) * u
        for c, w in ((INK, 7), (RED[1], 4)): d.line([x0 + 3, y1 - 6, X, Y], fill=c, width=w)
    return x0, y0, x1 + lw, y1
def ask(h, t, t0, a, b, q="Q", y=104, hl=RED[1]):
    """질문 카드 두 줄(크림 종이·금색 괄호). 윗줄 11자·아랫줄 10자쯤까지"""
    if t < t0: return
    dy = int(26 * (1 - out_back(seg(t, t0, t0 + .3)))); dy = max(0, dy); d = px.sign(h, [34, y + dy, 326, y + 86 + dy], None); d.rectangle([38, y + 4 + dy, 56, y + 18 + dy], fill=RED[1], outline=INK); px.text(d, (47, y + 6 + dy), q, CREAM[2], FB11, "mt")
    k = px.cap2(); px.text(d, (186, y + (9 if k else 11) + dy), a, INK, FB22, "mt"); px.text(d, (180, y + (36 if k else 48) + dy), b, hl, FB22, "mt")
    if k: sub(h, 180, y + 64 + dy, a + " " + b)
def timer(h, t, a, b, y=197, n=12, x0=34, x1=326):
    """고르는 시간: 칸이 하나씩 꺼지고 마지막 넷은 빨강"""
    if not a <= t < b: return
    d = ImageDraw.Draw(h); w = (x1 - x0) / n; left = math.ceil(n * (1 - seg(t, a, b))); d.rectangle([x0 - 1, y - 1, x1 + 1, y + 8], fill=INK)
    for i in range(n): d.rectangle([int(x0 + i * w) + 1, y + 1, int(x0 + (i + 1) * w) - 2, y + 6], fill=NIGHT[2] if i >= left else RED[2] if left <= 4 else GOLD[1])
def turn(t, a, n, per=.4): return int((t - a) / per) % n if t >= a else -1
def stamp(h, x, y, s, t, t0, k=1):
    """빨강 도장: 크게 나타나 쿵 찍힌다"""
    if t < t0: return
    a = t - t0; z = k + (1 if a < .07 else 0); w = int(FB22.getlength(s)) * z + 16 * z; hh = 32 * z; x0, y0 = fit(x - w / 2, y - hh / 2, w, hh); d = ImageDraw.Draw(h)
    d.rectangle([x0 + 2, y0 + 3, x0 + w + 2, y0 + hh + 3], fill=INK); px.panel(d, [x0, y0, x0 + w, y0 + hh], RED, bevel=1); d.rectangle([x0 + 3, y0 + 3, x0 + w - 3, y0 + hh - 3], outline=CREAM[1]); px.big(h, (x0 + w // 2, y0 + hh // 2), s, CREAM[2], z, shadow=RED[0])
    for i in range(9): d.point((x0 + (i * 37) % w, y0 + 1 + (i * 13) % (hh - 2)), fill=RED[0])                # 잉크가 덜 묻은 자국
def link(h, p, q, t, t0):
    """두 표 사이를 사슬이 양쪽에서 이어 붙는다(가운데서 만남)"""
    u = .5 * out_cubic(seg(t, t0, t0 + .45)); d = ImageDraw.Draw(h); n = max(2, int(math.hypot(q[0] - p[0], q[1] - p[1]) / 9)); hot = int(t * 9) % n
    for i in range(n + 1):
        f = i / n
        if f > u and f < 1 - u: continue
        x, y = p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f; a, b = (6, 3) if i % 2 else (4, 4); c = GOLD[2] if i == hot and u >= .5 else GOLD[1]; d.ellipse([x - a - 1, y - b - 1, x + a + 1, y + b + 1], fill=INK); d.ellipse([x - a, y - b, x + a, y + b], outline=c, width=2)
def gauge(h, x, y, label, val=None, unit="", u=0.0, t=9e9, t0=-9, w=104, n=14, red=.75):
    """계기판: 어두운 판에 이름·값·눈금줄. red 넘는 눈금은 빨강"""
    if t < t0: return
    w = max(w, int(FB11.getlength(label + (en(label) or ""))) + 22); hh = 57 if val is not None else 27; dy = -int(20 * (1 - out_back(seg(t, t0, t0 + .28)))); x0, y0 = fit(x - w / 2, y - hh / 2 + dy, w, hh); d = ImageDraw.Draw(h); x1, y1 = x0 + w, y0 + hh
    d.rectangle([x0 + 3, y0 + 3, x1 + 3, y1 + 3], fill=INK); px.panel(d, [x0, y0, x1, y1], NIGHT, bevel=1); px.brackets(d, [x0 + 3, y0 + 3, x1 - 3, y1 - 3], GOLD[0], 4, 0); px.text(d, (x0 + 8, y0 + 4), label, GOLD[2], FB11); px.text(d, (x0 + 13 + int(FB11.getlength(label)), y0 + 4), en(label) or "", CREAM[1], FB11)
    if val is not None:
        uw = int(FB11.getlength(unit)); px.text(d, (x1 - 8, y1 - 24), unit, CREAM[1], FB11, "ra"); px.text(d, (x1 - 12 - uw, y1 - 35), str(val), CREAM[2], FB22, "ra")
    p = (w - 14) / n; on = int(round(clamp01(u) * n))
    for i in range(n): a = int(x0 + 7 + i * p); d.rectangle([a, y1 - 9, int(a + p - 2), y1 - 5], fill=(RED[2] if (i + 1) / n > red else GOLD[1]) if i < on else NIGHT[2])
    return x0, y0, x1, y1
def clamp01(v): return max(0.0, min(1.0, v))
def step(h, t, t0, n, s, d=.95, y=112):
    """번호 붙은 짧은 질문: 왼쪽에서 탁 들어와 d초 머문다"""
    if not t0 <= t < t0 + d: return
    k = 2 if FB22.getlength(s) * 2 < 244 else 1; w = int(FB22.getlength(s)) * k + 62; e = en(s); w = max(w, int(px.cap_w(e or "")) + 66); hh = (58 if k == 2 else 44) + (20 if e else 0); u = out_back(seg(t, t0, t0 + .22)); v = in_cubic(seg(t, t0 + d - .12, t0 + d)); xc = 180 - 60 * (1 - u) + 30 * v; x0 = int(max(20, min(338 - w, xc - w / 2))); dr = ImageDraw.Draw(h); x1, y1 = x0 + w, y + hh
    dr.rectangle([x0 + 3, y + 3, x1 + 3, y1 + 3], fill=INK); px.panel(dr, [x0, y, x1, y1], NIGHT, bevel=1); px.panel(dr, [x0, y, x0 + 44, y1], RED, bevel=1); px.big(h, (x0 + 23, y + hh // 2), str(n), CREAM[2], 2, shadow=RED[0]); px.big(h, (x0 + 52 + (w - 62) // 2, y + hh // 2 - (10 if e else 0)), s, GOLD[2], k); e and sub(h, x0 + 50 + (w - 62) // 2, y1 - 24, s, CREAM[2])
def combo(h, t, t0, rows, head="댓글엔 숫자만", y=104, dt=.75, per=.42):
    """번호 조합 카드. 줄마다 (이름, [고를 것 2~3개]). 정답 없음"""
    if t < t0: return
    R = 62 if px.cap2() else 47; hh = 27 + R * len(rows); dy = max(0, int(26 * (1 - out_back(seg(t, t0, t0 + .3))))); y += dy; d = px.sign(h, [22, y, 338, y + hh], None); d.rectangle([26, y + 4, 44, y + 18], fill=RED[1], outline=INK); px.text(d, (35, y + 6), "Q", CREAM[2], FB11, "mt"); px.text(d, (52, y + 7), head + ("  Just numbers" if px.cap2() else ""), INK, FB11)
    for r, (nm, ops) in enumerate(rows):
        a = t0 + .25 + r * dt; yy = y + 25 + r * R; on = t >= a; d = ImageDraw.Draw(h); d.line([30, yy - 1, 330, yy - 1], fill=CREAM[0]); px.text(d, (32, yy + 3), nm + ("  " + en(nm) if en(nm) else ""), RED[1] if on else CREAM[0], FB11)
        ws = [int(max(FB22.getlength(o), px.F14.getlength(en(o) or "") + 1)) + 23 for o in ops]; bh = 38 if px.cap2() else 23; gap = (300 - sum(ws)) / (len(ops) + (len(ops) < 3)); gap = min(26, gap); xx = 180 - (sum(ws) + gap * (len(ops) - 1)) / 2; hot = int((t - a) / per + r) % len(ops) if on else -1
        for i, o in enumerate(ops):
            j = 2 if i == hot else 0; c = GOLD if i == hot else CREAM; x0, y0 = int(xx), yy + 18 - j
            d.rectangle([x0 + 2, y0 + 2, x0 + 20, y0 + bh + 2], fill=INK); px.panel(d, [x0, y0, x0 + 18, y0 + bh], c, bevel=1); px.text(d, (x0 + 10, y0 + bh // 2 + 1), str(i + 1), INK if on else CREAM[0], FB22, "mm"); px.text(d, (x0 + 23, y0 + 12), o, (RED[1] if i == hot else INK) if on else CREAM[0], FB22, "lm"); en(o) and [px.text(d, (x0 + 23 + q, y0 + 23), en(o), (RED[1] if i == hot else INK) if on else CREAM[0], px.F14) for q in (0, 1)]; xx += ws[i] + gap
    for r, (nm, ops) in enumerate(rows):                                                                # 숫자 자물쇠
        x0 = 330 - 21 * (len(rows) - r); on = t >= t0 + .25 + r * dt; s = str(int((t - t0) * 6 + r * 2) % len(ops) + 1) if on else "?"; px.panel(d, [x0, y + 3, x0 + 18, y + 20], NIGHT, bevel=1); px.text(d, (x0 + 10, y + 12), s, GOLD[2], FB11, "mm")
def combofx(t0, n, end, dt=.75): return [(t0, "pop_low")] + [(t0 + .25 + r * dt, "clank") for r in range(n)] + [(t0 + .25 + n * dt + i * .42, "blip_soft") for i in range(max(0, int((end - t0 - .5 - n * dt) / .42)))]
def think(a, b):
    """점점 빨라지는 틱틱"""
    o, t, g = [], a, .34
    while t < b - .05: o += [(t, "tick"), (t, "blip_soft")] if len(o) % 4 == 0 else [(t, "tick"), (t + .01, "tick")]; t += g; g = max(.12, g * .86)
    return o
def win(t): return [(t, "hit_crunch"), (t + .08, "coin_get"), (t + .3, "jingle_up")]
def out(t): return [(t, "buzz_down")]

def late(ep, row, off, start=None):
    """기존 장면줄 (시작, 그림, 카메라, 글자)을 off초 뒤로. 글자 속 ep.at도 맞춰 준다"""
    if not hasattr(ep, "_off"): ep._off = 0.0; at = ep.at; ep.at = lambda t, x, y: at(t + ep._off, x, y)
    a, fn, cam, o = row
    def ov(h, t):
        ep._off = off
        try: o(h, t - off)
        finally: ep._off = 0.0
    return (a + off if start is None else start, lambda t: fn(t - off), lambda t: cam(t - off), ov)
def pace(ep, row, n0, n1, o0, o1):
    """기존 장면줄의 옛 시각 o0~o1을 새 시각 n0~n1에 맞춰 조금 빠르거나 느리게. 소리는 pacefx"""
    if not hasattr(ep, "_off"): ep._off = 0.0; at = ep.at; ep.at = lambda t, x, y: at(t + ep._off, x, y)
    _, fn, cam, o = row; old = lambda t: o0 + (t - n0) * (o1 - o0) / (n1 - n0)
    def ov(h, t):
        q = old(t); ep._off = t - q
        try: o(h, q)
        finally: ep._off = 0.0
    return (n0, lambda t: fn(old(t)), lambda t: cam(old(t)), ov)
def pacefx(sfx, n0, n1, o0, o1): return [(n0 + (t - o0) * (n1 - n0) / (o1 - o0), n) for t, n in sfx if o0 <= t < o1]
def later(sfx, off, a, b): return [(t + off, n) for t, n in sfx if a <= t < b]
def cover(fr, fn):
    """px_thumb이 그리는 대표 그림에만 fn(h, t)의 표를 얹는다(영상에는 영향 없음)"""
    def frame(t):
        im = fr(t)
        if not px.BRAND: h = Image.new("RGB", (px.W, px.H), KEY); fn(h, t); im = px.stamp(im, h)
        return im
    return frame

def _one(a):
    q, t, view = a; sys.argv = [f"px_{q.lower()}.py"]; m = __import__(f"px_{q.lower()}"); px._CUR[0] = t
    px._REC[:] = [1]; px._KO.clear()
    try: im = m.frame(t)
    except ValueError as e: return f"⚠ {t:.2f}초 {e}"
    return (px.safe_view(im).resize((360, 640), Image.NEAREST)) if view else set(px._KO)
if __name__ == "__main__":
    import json; from multiprocessing import Pool
    sys.stdout.reconfigure(encoding="utf-8"); os.chdir(px.ROOT); q = sys.argv[1].upper(); lab = "--labels" in sys.argv
    T = json.load(open(f"mil/specs/{q}.json", encoding="utf-8"))["dur"]; n = [float(x) for x in sys.argv[2:] if x != "--labels"]; a, b = n if lab and n else (0, T); ts = [i / 10 for i in range(int(a * 10), int(b * 10))] if lab else n
    with Pool(3) as p: r = p.map(_one, [(q, t, not lab) for t in ts], 2)
    p_ = r
    seen = set()
    for x in r:                                                                                        # 같은 경고는 처음 한 번만
        if isinstance(x, str) and x.split("초 ", 1)[1] not in seen: seen.add(x.split("초 ", 1)[1]); print(x)
    r = [x for x in r if isinstance(x, Image.Image)]
    if lab and px.cap2(int(q[2:])):                                                                    # 영어 짝이 없는 한글 찾기
        s = json.load(open(f"mil/specs/{q}.json", encoding="utf-8")); okay = set(s.get("tr", {})) | {b["caption"] for b in s["beats"]} | {s["series"], s["sub"], "밀리도트", "약", "정답", "댓글엔 숫자만  Just numbers"}
        for x in sorted(set().union(*[x for x in p_ if isinstance(x, set)]) - okay):
            if not any(k in x or x in k for k in s.get("tr", {})) and not any(x in b["caption"] for b in s["beats"]) and len(x) > 1: print("⚠ 영어 짝 없음:", x)
    if lab: print("글자 자리·영어 검사 끝")
    elif r:
        c = min(5, len(r)); sh = Image.new("RGB", (c * 366, -(-len(r) // c) * 646), INK)
        for i, im in enumerate(r): sh.paste(im, (i % c * 366, i // c * 646))
        os.makedirs(f"out/{q}", exist_ok=True); sh.save(f"out/{q}/look.png"); print(f"out/{q}/look.png")
