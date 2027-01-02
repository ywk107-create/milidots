"""캐릭터 표정(사용자 승인 2027-01-02, MD166부터). 평소에는 점 눈, 놀람·분노·졸림이 중요한 확대 장면에서만 흰자가 있는 큰 눈을 쓴다. 그날의 기록에는 쓰지 않는다.
쓰는 법(3D 편 파일):
    from assets_px_face import face
    q = person("s", pose(...), dict(..., face="none"), (), M);  face(q, "glare")          # 사람은 반드시 face="none"으로 만든다
준비된 표정: sleep 감은 눈 / sleepy 졸린 반쯤 눈 / shock 깜짝 / glare 한쪽 눈으로 노려보며 이 악물기 / tired 퀭한 눈·삐뚤어진 입 / sad 억울 / smug 씩 웃기
직접: face(q, eL=(크기, 위 눈꺼풀 0~1, 아래 눈꺼풀 0~1, 눈동자 좌우, 위아래, 눈동자 크기), eR=…, brow=((왼 기울기, 높이), (오른 …)) 기울기 +는 화남(안쪽이 내려감), -는 억울·졸림, mouth=grit|wob|o|O|smile|frown|None, mark=1 뺨 자국)
- 표정 이름 뒤에 값을 더 주면 그 부분만 바뀐다: face(q, "shock", look=(-.02, -.02)) 눈동자를 (좌우, 위아래)로. 좌우 +는 화면 오른쪽(얼굴이 카메라를 볼 때), 범위 ±.035
- L은 사람의 왼쪽(화면 오른쪽). 표정이 바뀌는 장면은 i마다 값을 이어서 바꾼다(눈꺼풀·눈동자). 얼굴 폭이 화면 120칸보다 작으면 잘 안 보이니 점 눈을 쓴다"""
from assets_px_people import *
import assets_px_people as Q
Q.S.M.setdefault("white_", (.97, .97, .95))
FACES = dict(
    sleep=dict(eL=None, eR=None, brow=((-.12, -.012), (-.12, -.012)), mouth="o"),
    sleepy=dict(eL=(1.0, .62, .0, .0, -.014, .020), eR=(1.0, .55, .0, .0, -.014, .020), brow=((-.30, .010), (-.30, .004)), mouth="wob"),
    shock=dict(eL=(1.24, .0, .0, .0, .0, .017), eR=(1.24, .0, .0, .0, .0, .017), brow=((-.18, .034), (-.18, .034)), mouth="O"),
    glare=dict(eL=(1.22, .0, .10, -.036, -.026, .024), eR=(1.10, .26, .14, .020, -.030, .022), brow=((.22, .020), (.55, .000)), mouth="grit"),
    tired=dict(eL=(1.18, .40, .20, -.012, .004, .020), eR=(1.18, .52, .20, .0, .004, .020), brow=((.10, -.010), (-.55, -.022)), mouth="wob"),
    sad=dict(eL=(1.10, .10, .0, .0, .010, .026), eR=(1.10, .10, .0, .0, .010, .026), brow=((-.62, .016), (-.62, .016)), mouth="frown"),
    smug=dict(eL=(1.0, .42, .18, -.014, .0, .021), eR=(1.0, .42, .18, -.014, .0, .021), brow=((-.25, .022), (.25, -.004)), mouth="smile"))
def skull(p, g=0.): return smin(ell(p, T3(0, 0, .02), (.232 + g, .238 + g, .215 + g)), ell(p, T3(.012, 0, -.065), (.208 + g, .214 + g, .155 + g)), .06)
def face(q, name="shock", look=None, mark=0, nm="fx", **kw):
    """person() 결과 q의 머리에 표정을 붙인다"""
    f = {**FACES[name], **kw}; o0 = set(bpy.data.objects); S_ = q["Mh"] @ Matrix.Scale(q["U"], 4)
    def pt(n, y, z, r, fn, g, c): nets(nm + n, lambda p: np.maximum(skull(p, g), fn(p)), (.02, y - r, z - r), (.30, y + r, z + r), c, .005)
    el = lambda y, z, ry, rz: (lambda p: (np.sqrt(((p[..., 1] - y) / ry) ** 2 + ((p[..., 2] - z) / rz) ** 2) - 1) * min(ry, rz))
    for s, e in ((1, f["eL"]), (-1, f["eR"])):
        y, z = s * .088, -.035
        if e is None: pt(f"c{s}", y, z, .09, lambda p: np.maximum(np.abs(p[..., 2] - z + .016 - 5 * (p[..., 1] - y) ** 2) - .008, np.abs(p[..., 1] - y) - .050), .009, "eye")     # 감은 눈
        else:
            k, up, lo, dx, dz, pr = e
            if look: dx, dz = look
            ry, rz = .060 * k, .066 * k; E0 = el(y, z, ry, rz); E1 = el(y, z, ry + .011, rz + .011)
            pt(f"w{s}", y, z, .11, E0, .006, "white_"); pt(f"p{s}", y, z, .11, lambda p: np.maximum(E0(p), el(y + dx, z + dz, pr, pr * 1.1)(p)), .010, "eye"); pt(f"h{s}", y, z, .11, lambda p: np.maximum(E0(p), el(y + dx + .010, z + dz + .012, .008, .009)(p)), .014, "cream")
            if up > 0: pt(f"u{s}", y, z, .11, lambda p: np.maximum(E1(p), z + rz - 2 * rz * up - p[..., 2]), .017, "skind")
            if lo > 0: pt(f"l{s}", y, z, .11, lambda p: np.maximum(E1(p), p[..., 2] - (z - rz + 2 * rz * lo)), .017, "skind")
        a, h = f["brow"][0 if s == 1 else 1]; zb = z + .088 + h
        pt(f"b{s}", y, zb, .10, lambda p: np.maximum(np.abs(p[..., 2] - zb - s * (p[..., 1] - y) * a) - .014, np.abs(p[..., 1] - y) - .056), .016, "hair")
    m = f["mouth"]; mz = lambda p: np.abs(p[..., 2] + .142 + .9 * p[..., 1] ** 2)
    if m == "grit": b = lambda p: np.maximum(mz(p) - .024, np.abs(p[..., 1]) - .070); pt("m", 0, -.145, .11, b, .006, "white_"); pt("t", 0, -.145, .11, lambda p: np.maximum(b(p), np.minimum(mz(p) - .0035, np.abs(np.mod(p[..., 1] + .0125, .025) - .0125) - .0028)), .009, "eye")
    if m == "wob": pt("m", 0, -.145, .11, lambda p: np.maximum(np.abs(p[..., 2] + .146 - .012 * np.sin(p[..., 1] * 95)) - .008, np.abs(p[..., 1]) - .062), .008, "eye")
    if m in ("o", "O"): r = .018 if m == "o" else .038; pt("m", 0, -.150, .11, el(0, -.150, r, r * 1.15), .007, "eye"); m == "O" and pt("t", 0, -.150, .11, lambda p: np.maximum(el(0, -.150, r, r * 1.15)(p), p[..., 2] + .166), .010, "red")
    if m in ("smile", "frown"): u = 5 if m == "smile" else -5; pt("m", 0, -.145, .11, lambda p: np.maximum(np.abs(p[..., 2] + .146 - u * (p[..., 1] ** 2 - .0015)) - .008, np.abs(p[..., 1]) - .055), .008, "eye")
    if mark: pt("mk", -.150, -.10, .11, el(-.150, -.105, .034, .026), .012, "red")
    bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o not in o0]: o.matrix_world = S_ @ o.matrix_world
    return q
def gobo(d, c, r=.34, far=5):
    """창살 그림자: 빛이 오는 방향 d 쪽, 화면 밖 far m에 창틀을 세워 c 둘레에 창 모양 빛을 떨어뜨린다. 샷의 sun에도 같은 d를 준다"""
    d = V(d).normalized(); M_ = Matrix.Translation(V(c) + d * far) @ d.to_track_quat("X", "Z").to_matrix().to_4x4()
    for s in (-1, 1): bx(f"gb{s}", M_ @ T3(0, s * (r * 2 + .95), 0), (.02, .95, 3), "wood"); bx(f"gz{s}", M_ @ T3(0, 0, s * (r * 2.3 + .95)), (.02, 3, .95), "wood")
    bx("gbm", M_, (.02, .028, 2), "wood"); bx("gbn", M_ @ T3(0, 0, -.10), (.02, 2, .028), "wood")
def s_test():
    for j, n in enumerate(FACES): face(person(n, pose(), dict(top="khaki", bot="uni2", hat="hair", face="none"), (), T3(0, (j % 3 - 1) * .62, (1 - j // 3) * .66), cut=("legs", "boot0", "boot1", "top", "hand0", "hand1")), n, nm=n)
    return dict(cam=((9, 0, 1.45), (0, 0, 1.45), 92))
if __name__ == "__main__": main(dict(test=s_test))
