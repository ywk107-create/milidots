"""달빛 밤 화면(사용자 승인 2027-01-02, MD166부터). 3D 명암 3패스를 남색 그림자 + 창백한 달빛으로 바꾼다. 낮·노을 장면에는 쓰지 않는다.
    import px_night as N
    im = N.scene(D, "a", moon=(262, 226, 20))                 # 별하늘 + 달 + 3D 한 장(RGB 360x640). 여러 장이면 "a012"처럼 번호까지
    im = N.beam(im, [(66,190), (308,190), (262,480), (40,480)])  # 창으로 드는 빛줄기(네 꼭짓점)
- 3D 샷: amb=.10~.15, pow=3.2~3.8, sun=달 방향. 창살 그림자는 assets_px_face.gobo. 얼굴이 그늘에 묻히면 soft=True
- 결과를 day 톤의 px.limit에 넣으면 다시 밝아진다. 밤이 나오는 편은 px_tone.day()를 부르지 않는다"""
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw
import px, px_look as L, px_ppl as PP
W, H, BT = px.W, px.H, L.BT; TH = (.20, .52); PALE = ("paper", "cream", "wall")
def tone(D, n, hz=None, soft=False):
    """3D 한 장 → 밤 색 RGBA"""
    PP.setup(); im, cls, s = L.toon3(D, n, bands=TH, hz=hz, grime=.05); a = np.asarray(im).astype(float); rgb = a[..., :3]; o = rgb.copy(); b = (s > TH[0]).astype(int) + (s > TH[1]).astype(int)
    R = ((((.34, .42, .68), (8, 14, 34)) if soft else ((.20, .27, .50), (6, 12, 32))), ((.42, .52, .80), (8, 16, 34)), ((.80, .90, 1.02), (10, 18, 30)))
    for k, (m, p) in enumerate(R): o[b == k] = (rgb * np.array(m) + np.array(p))[b == k]
    f = lambda m: sum(np.roll(m.astype(np.int16), (i, j), (0, 1)) for i in range(-2, 3) for j in range(-2, 3))                 # 흰 천은 달빛에 푸르게(눈 흰자는 그대로 밝게)
    pw = (rgb.min(-1) > 150) & (b == 2) & ~(f(cls == "white") > 13) & (f(np.isin(cls, PALE)) > 12); o[pw] *= np.array((.74, .82, .92))
    return Image.fromarray(np.dstack([o.clip(0, 255), a[..., 3]]).astype(np.uint8), "RGBA")
@lru_cache(8)
def sky(moon=None, seed=3):
    a = L.steps(np.clip(.15 + L.YS / H * 1.3, 0, 1), ((10, 16, 44), (16, 26, 62), (26, 42, 86), (40, 64, 112)), .5).copy(); r = np.random.RandomState(seed)
    for x, y, z in zip(r.randint(0, W, 90), r.randint(0, H, 90), r.rand(90)): a[y, x] = (232, 236, 224) if z > .6 else (120, 146, 190)
    if not moon: return Image.fromarray(a.astype(np.uint8))
    x, y, r = moon; R = np.hypot(L.XS - x, L.YS - y); g = np.clip(1 - (R - r) / (r * 1.7), 0, 1) * .5 > BT; a = a.astype(float); a[g] = a[g] * .7 + np.array((38, 53, 77)); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); d.ellipse([x - r, y - r, x + r, y + r], fill=(250, 240, 200))
    for u, v, q in ((-.35, -.3, .2), (.25, .3, .26), (.4, -.35, .12), (-.3, .45, .13)): d.ellipse([x + (u - q) * r, y + (v - q) * r, x + (u + q) * r, y + (v + q) * r], fill=(226, 212, 170))
    return im
def scene(D, n, moon=None, hz=None, soft=False): im = sky(moon).copy(); q = tone(D, n, hz, soft); im.paste(q, (0, 0), q); return im
def beam(im, P, k=.26):
    """빛줄기: 도트 무늬로만 밝힌다(블러 없음)"""
    m = Image.new("L", (W, H)); ImageDraw.Draw(m).polygon(P, fill=255); m = (np.asarray(m) > 0) & (BT < k); a = np.asarray(im.convert("RGB")).astype(float); a[m] = a[m] * .62 + np.array((70, 82, 94)); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
