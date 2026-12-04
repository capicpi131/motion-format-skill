#!/usr/bin/env python3
"""Pembangkit adegan 3–10 Selayar: memakai ulang mesin dunia 3D (adegan 1) dan peta relief (adegan 2)."""
import re, os, shutil, sys

P = '/home/user/motion-format-skill/proyek'
S1 = open(f'{P}/selayar/scene.html').read()
S2 = open(f'{P}/selayar-02/scene.html').read()

def kata(teks, mulai=.5, ganti=None):
    ganti = ganti or {}
    out, t = [], mulai
    for w in teks.split():
        core = re.sub(r'[^\w-]', '', w)
        sp = ganti.get(core, core)
        d = .05 + .056 * len(sp)
        out.append((w, t, t + d)); t += d + .05
        if w[-1] in ',;': t += .28
        elif w[-1] in '.:?!': t += .55
    js = 'const KATA = [\n  ' + ','.join("{w:'%s',t0:%.2f,t1:%.2f}" % (w.replace("'", "\\'"), a, b) for w, a, b in out) + '];'
    return js, out[-1][2]

def ganti_antara(s, a, b, baru, incl_b=True):
    i = s.index(a); j = s.index(b, i) + (len(b) if incl_b else 0)
    return s[:i] + baru + s[j:]

def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:80])
    return s.replace(a, b)

def siapkan(nama, peta=False):
    d = f'{P}/{nama}'
    os.makedirs(f'{d}/assets/lib', exist_ok=True)
    for f in ('three.min.js', 'gsap.min.js'):
        shutil.copy(f'{P}/selayar/assets/lib/{f}', f'{d}/assets/lib/{f}')
    if peta: shutil.copy(f'{P}/selayar-02/daratan-50m.js', f'{d}/daratan-50m.js')
    return d

# ====================================================================================== DUNIA 3D
HEAD3D = '''<!--@TITLE @@JUDUL@@-->
<!--@RASIO 9:16-->
<!--@HEAD-->
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Figtree:wght@700;800&display=swap">
<script src="assets/lib/gsap.min.js"></script>
<script src="assets/lib/three.min.js"></script>
<style>
#stage{background:#0b121b}
#gl{position:absolute;left:0;top:0;display:block}
#ov{position:absolute;left:0;top:0;pointer-events:none;z-index:4}
.selubung{position:absolute;left:-140px;width:1360px;height:560px;pointer-events:none;z-index:5;opacity:0;
  background:radial-gradient(ellipse 50% 44% at 50% 50%,rgba(7,11,18,.62),rgba(7,11,18,0) 100%)}
.judul{position:absolute;left:0;width:100%;text-align:center;z-index:6;opacity:0;padding:0 150px 0 70px;font-variant-numeric:lining-nums;
  font:700 230px/1 'Cormorant Garamond',serif;color:#FFF1DA;letter-spacing:.08em;
  text-shadow:0 4px 4px rgba(6,9,15,.85),0 0 34px rgba(6,9,15,.7),0 0 90px rgba(255,180,110,.28)}
.judul small{display:block;margin-top:18px;font:600 50px/1.15 'Cormorant Garamond',serif;letter-spacing:.3em;color:#F6C27C}
.kartu{font-variant-numeric:lining-nums;position:absolute;left:0;width:100%;text-align:center;z-index:6;opacity:0;padding:0 110px;
  font:700 96px/1.02 'Cormorant Garamond',serif;color:#FFF1DA;letter-spacing:.06em;
  text-shadow:0 3px 3px rgba(6,9,15,.85),0 0 30px rgba(6,9,15,.75)}
.kartu small{display:block;margin-top:22px;font:600 44px/1.25 'Cormorant Garamond',serif;letter-spacing:.24em;color:#F6C27C}
.kick{position:absolute;left:0;width:100%;text-align:center;z-index:6;opacity:0;font:700 50px/1 'Cormorant Garamond',serif;letter-spacing:.24em;color:#FFF1DA;
  text-shadow:0 2px 0 rgba(6,9,15,.6),0 4px 22px rgba(6,9,15,.75)}
.catat{position:absolute;z-index:6;opacity:0;font:600 34px/1 'Figtree',sans-serif;letter-spacing:.12em;color:rgba(255,241,218,.75);text-shadow:0 2px 8px rgba(0,0,0,.7)}
#gelap{position:absolute;inset:0;background:#04070c;opacity:0;pointer-events:none;z-index:9}
</style>
<!--@BODY-->
<div class="selubung" id="vJudul"></div>
<div class="selubung" id="vSub"></div>
@@BODY@@
<div id="gelap"></div>
<!--@SCRIPT-->
'''

# potongan bersama: istana panggung, sosok, cahaya
BERSAMA = r'''
const mJendela = new THREE.MeshStandardMaterial({color: C('#120d09'), emissive: C('#FFA24A'), emissiveIntensity: 1.4, roughness: 1});
// rumah panggung bangsawan (ilustrasi umum rumah panggung Bugis-Makassar; BUKAN replika istana tertentu)
function istana(x, z, IL, ID, TT, rot = 0) { const g = new THREE.Group(); g.position.set(x, Hh(x, z), z); g.rotation.y = rot; S.add(g);
  const mDinding = new THREE.MeshStandardMaterial({map: texKayu, roughness: .82, color: C('#c9a283')});
  const nx = Math.round(IL / 2.8), nz = Math.round(ID / 2.8);
  for (let i = 0; i <= nx; i++) for (let j = 0; j <= nz; j++) tambah(new THREE.CylinderGeometry(.2, .24, TT + .4, 8), mKayu, -IL / 2 + i * IL / nx, (TT + .4) / 2 - .4, -ID / 2 + j * ID / nz, g);
  tambah(new THREE.BoxGeometry(IL + .8, .35, ID + .8), mKayu, 0, TT + .17, 0, g);
  const WD = 3.1; tambah(new THREE.BoxGeometry(IL, WD, ID), mDinding, 0, TT + .35 + WD / 2, 0, g);
  for (const sz of [-1, 1]) for (let i = 0; i < nx; i++) { const xx = -IL / 2 + (i + .5) * IL / nx; tambah(new THREE.BoxGeometry(.95, 1.35, .12), mJendela, xx, TT + 2.1, sz * (ID / 2 + .05), g);
    tambah(new THREE.BoxGeometry(1.2, .12, .2), mKayu, xx, TT + 2.84, sz * (ID / 2 + .07), g); }
  const RH = ID * .62, sh = new THREE.Shape(); sh.moveTo(-ID / 2 - 1.3, 0); sh.lineTo(0, RH); sh.lineTo(ID / 2 + 1.3, 0); sh.lineTo(-ID / 2 - 1.3, 0);
  const aG = new THREE.ExtrudeGeometry(sh, {depth: IL + 2.6, bevelEnabled: false}); aG.translate(0, 0, -(IL + 2.6) / 2); aG.rotateY(Math.PI / 2);
  const yA = TT + .35 + WD; tambah(aG, mIjuk, 0, yA, 0, g);
  // timpa laja: papan bertingkat di bidang segitiga ujung atap + tanduk silang di bubungan
  for (const sx of [-1, 1]) { for (let k = 0; k < 3; k++) { const s2 = new THREE.Shape(), w = (ID / 2 + .2) * (1 - k * .22), y0 = k * RH * .2; s2.moveTo(-w, y0); s2.lineTo(0, RH * .96); s2.lineTo(w, y0); s2.lineTo(-w, y0);
      const tg = new THREE.ShapeGeometry(s2); tg.rotateY(Math.PI / 2); const m = tambah(tg, mDinding, sx * (IL / 2 + 1.3 + .03 + k * .03), yA, 0, g); m.material = mDinding; if (sx < 0) m.rotation.y = Math.PI; }
    for (const s of [-1, 1]) { const h = tambah(new THREE.BoxGeometry(.16, 2.6, .16), mKayu, sx * (IL / 2 + 1.3), yA + RH + .9, s * .45, g); h.rotation.x = s * .55; } }
  // tangga depan (sisi +z)
  const tg = tambah(new THREE.BoxGeometry(1.8, .16, Math.hypot(TT, 3.4)), mKayu, IL * .18, TT / 2, ID / 2 + 1.7 + .4, g); tg.rotation.x = Math.atan2(TT, 3.4);
  for (const sx of [-1, 1]) { const r = tambah(new THREE.BoxGeometry(.1, .1, Math.hypot(TT, 3.4)), mKayu, IL * .18 + sx * .9, TT / 2 + .9, ID / 2 + 1.7 + .4, g); r.rotation.x = Math.atan2(TT, 3.4); }
  g.userData = {IL, ID, TT, tangga: [IL * .18, ID / 2 + 3.6]}; g.updateMatrixWorld(); return g; }
// sosok kecil tanpa wajah (siluet berjubah); peci/serban bila putih
function sosok(x, z, jubah, kepala, s = 1) { const g = new THREE.Group(); g.position.set(x, Hh(x, z), z); g.scale.setScalar(s); S.add(g);
  const mJ = new THREE.MeshStandardMaterial({color: C(jubah), roughness: .9}), mK = new THREE.MeshStandardMaterial({color: C('#3b2a1f'), roughness: .8});
  tambah(new THREE.CylinderGeometry(.17, .3, 1.32, 10), mJ, 0, .66, 0, g); tambah(new THREE.CylinderGeometry(.13, .18, .46, 10), mJ, 0, 1.52, 0, g);
  tambah(new THREE.SphereGeometry(.12, 12, 10), mK, 0, 1.86, 0, g); if (kepala) tambah(new THREE.SphereGeometry(.135, 12, 8, 0, 6.3, 0, 1.5), new THREE.MeshStandardMaterial({color: C(kepala), roughness: .9}), 0, 1.9, 0, g);
  return g; }
const kilau = (warna, s) => { const m = new THREE.SpriteMaterial({map: titikLembut, color: C(warna), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false}); m.userData.kb = 1;
  const sp = new THREE.Sprite(m); sp.scale.setScalar(s); S.add(sp); return sp; };
const lbl = (teks, dx, dy, uk = 60) => label({dx, dy, teks, warna: PAL.label, font: `'${FONT.judul}'`, ukuran: uk, tebal: 700});
const subLatar = t => Object.assign($('#vSub').style, {top: (subY - 280) + 'px', opacity: t > .4 && t < MOMEN.DUR - .4 ? 1 : 0});
const taruh = (sel, y) => { $(sel).style.top = y + 'px'; };
const GRADE = {ex: 1.15, tilt: .3, bl: .55, ry: 1, hangat: .5, sat: 1.04, fokus: [0, 6, 0]};
let GELAP = t => 1 - sstep(0, .3, t) * (1 - sstep(MOMEN.DUR - .4, MOMEN.DUR, t));
const H0 = Hh(0, 0);
'''

PAL0 = dict(zenit='#27406A', tengah='#8E9DB5', cakrawala='#F2B07A', matahari='#FFC88A', kabut='#C2AFA6', kabutMatahari='#FFD6A4',
            lautDalam='#0B2433', lautPuncak='#2C6A6E', buih='#EDE6DA', batu='#D9C3A0', bayangan='#5E4330', rumput='#4E6B34', ijuk='#2B2118',
            teks='#FFF1DA', aksen='#F0B35A', label='#F6C27C')

def dunia(nama, judul, nomor, body, teks, mulai, ganti, momen, pal, arah, kunci, ekstra, kunci_sub, bangun, maks=4):
    s = S1
    s = HEAD3D.replace('@@JUDUL@@', judul).replace('@@BODY@@', body) + s[s.index('<!--@SCRIPT-->') + len('<!--@SCRIPT-->\n'):]
    s = rep(s, 'adegan 1 (hook ±8,6 dtk, 9:16)', f'adegan {nomor} (9:16) — dibangkitkan dari mesin adegan 1')
    kjs, akhir = kata(teks, mulai, ganti)
    s = ganti_antara(s, 'const KATA = [', 'DUR: 10.2 };', kjs + "\nconst kt = w => KATA.find(k => k.w.toLowerCase().startsWith(w)).t0;\nconst MOMEN = {" + momen + ", DUR: %.2f};" % (akhir + 1.1))
    p = dict(PAL0); p.update(pal)
    s = ganti_antara(s, 'const PAL = {', "label: '#F6C27C' };", 'const PAL = {' + ', '.join(f"{k}: '{v}'" for k, v in p.items()) + '};')
    s = rep(s, 'const ARAH_MATAHARI = V3(.7, .2, .68).normalize();', f'const ARAH_MATAHARI = V3({arah}).normalize();')
    s = ganti_antara(s, 'const KUNCI = [', 'MOMEN.DUR, [-31, 23, 37], [70, -6, -70]]];', 'let KUNCI = [];   // diisi di [EKSTRA]')
    s = ganti_antara(s, "const L_PERAHU = label(", "tebal: 700});\n", '')
    s = rep(s, '  kamera(t);\n', '  ekstra(t); kamera(t);\n')
    s = rep(s, 'U.ry.value = ry; U.fok.value = 1 - fy / H; U.tilt.value = .3; U.ex.value = 1.15; U.bl.value = .55;',
            'U.ry.value = ry * GRADE.ry; U.fok.value = 1 - fy / H; U.tilt.value = GRADE.tilt; U.ex.value = GRADE.ex; U.bl.value = GRADE.bl; U.hangat.value = GRADE.hangat; U.sat.value = GRADE.sat;')
    s = rep(s, 'const [, fy] = proyeksi(0, 6, 0)', 'const [, fy] = proyeksi(...GRADE.fokus)')
    s = rep(s, 'U.gelap.value = 1 - sstep(0, .22, t) * (1 - sstep(MOMEN.DUR - .35, MOMEN.DUR, t));', 'U.gelap.value = GELAP(t);')
    s = ganti_antara(s, "  const tj = $('#tJudul');", "MOMEN.DUR - .4 ? 1 : 0});\n", '  teks(t);\n')
    s = rep(s, 'S.traverse(o => { if (o.material) [].concat(o.material).forEach(kabutkan); });',
            '/* ============ [EKSTRA] adegan %s ============ */\n' % nomor + BERSAMA + ekstra + '\nKUNCI = KUNCI_ADEGAN;\n'
            + 'S.traverse(o => { if (o.material) [].concat(o.material).forEach(kabutkan); });')
    s = rep(s, "kunci: ['1605', 'ulama', 'laut', 'selayar'],", 'kunci: %s,' % re.sub(r"[.,]'", "'", kunci_sub))
    s = rep(s, "sub: {gaya: 'polos', maks: 4,", f"sub: {{gaya: 'polos', maks: {maks},")
    s = rep(s, "build(tl) { grainOn(.06); wIn(tl, $('#tJudul'), MOMEN.judulMasuk, {st: .1, b: 16, d: .9}); wOut(tl, $('#tJudul'), MOMEN.judulKeluar); },",
            'build(tl) { grainOn(.06); ' + bangun + ' },')
    d = siapkan(nama)
    open(f'{d}/scene.html', 'w').write(s)
    print(nama, 'DUR %.1f' % (akhir + 1.1))

# ====================================================================================== PETA
PETA_LIB = r'''
/* ---------------- [G] LAPIS CAHAYA ---------------- */
function gambarRute(pts, muncul, t, tebal = 1, a = 1) { if (muncul <= 0) return; const ps = garisLayar(pts, muncul).filter(p => p.ok); if (ps.length < 2) return;
  OV.lineCap = OV.lineJoin = 'round'; OV.globalAlpha = .95 * a;
  goresan(ps, 22 * tebal, 'rgba(255,190,90,.16)'); goresan(ps, 8 * tebal, 'rgba(255,205,120,.38)'); goresan(ps, 3.2 * tebal, '#fff1cf', [18, 16], -t * 60); OV.globalAlpha = 1; }
function perahuDi(pts, u, k, sk = 13) { if (k <= 0 || u <= 0 || u >= 1) return; const a = titikDi(pts, u), b = titikDi(pts, Math.min(1, u + .004));
  const P = layar(keDunia(a[0], a[1], .002)), Q = layar(keDunia(b[0], b[1], .002)); if (!P.ok) return; const dx = Q.x - P.x, dy = Q.y - P.y, l = Math.hypot(dx, dy) || 1, ux = dx / l, uy = dy / l;
  OV.globalAlpha = k; const g = OV.createLinearGradient(P.x, P.y, P.x - ux * sk * 5, P.y - uy * sk * 5); g.addColorStop(0, 'rgba(235,252,255,.8)'); g.addColorStop(1, 'rgba(235,252,255,0)');
  OV.strokeStyle = g; OV.lineWidth = sk * .5; OV.beginPath(); OV.moveTo(P.x, P.y); OV.lineTo(P.x - ux * sk * 5, P.y - uy * sk * 5); OV.stroke();
  OV.fillStyle = 'rgba(255,200,110,.35)'; OV.beginPath(); OV.arc(P.x, P.y, sk * 1.2, 0, 7); OV.fill();
  OV.strokeStyle = '#fff6e2'; OV.lineWidth = sk * .5; OV.beginPath(); OV.moveTo(P.x - ux * sk * .6, P.y - uy * sk * .6); OV.lineTo(P.x + ux * sk * .6, P.y + uy * sk * .6); OV.stroke(); OV.globalAlpha = 1; }
function cahaya(lon, lat, t, k, r = 24) { if (k <= 0) return; const S = layar(keDunia(lon, lat, .004)); if (!S.ok) return; const R = r * (1 + .08 * Math.sin(t * 3));
  const g = OV.createRadialGradient(S.x, S.y, 0, S.x, S.y, R * 3); g.addColorStop(0, 'rgba(255,244,210,.98)'); g.addColorStop(.25, 'rgba(255,196,110,.55)'); g.addColorStop(1, 'rgba(255,170,70,0)');
  OV.globalAlpha = k; OV.fillStyle = g; OV.beginPath(); OV.arc(S.x, S.y, R * 3, 0, 7); OV.fill();
  for (let j = 0; j < 2; j++) { const u = (t * .6 + j * .5) % 1; OV.globalAlpha = k * (1 - u) * .9; OV.strokeStyle = '#F0B35A'; OV.lineWidth = 4; OV.beginPath(); OV.ellipse(S.x, S.y, R + 90 * u, (R + 90 * u) * .72, 0, 0, 7); OV.stroke(); }
  OV.globalAlpha = 1; }
function busur(a, b, h) { const o = [], dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy); for (let i = 0; i <= 40; i++) { const u = i / 40, s = Math.sin(Math.PI * u) * h * L; o.push([a[0] + dx * u - dy / L * s, a[1] + dy * u + dx / L * s]); } return o; }
function tempel(el, lon, lat, t, a, b, dy = 0) { const p = layar(keDunia(lon, lat, tinggiDi(lon, lat) + .02)), k = E.out(seg(t, a, a + .6)) * (1 - seg(t, b, b + .4));
  const w2 = el.offsetWidth / 2, x = clamp(p.x, AMAN.kiri + w2, AMAN.kanan - w2), y = clamp(p.y + dy, AMAN.atas + 200, AMAN.bawah - 330);
  el.style.opacity = p.ok ? k : 0; el.style.transform = `translate(${x - w2}px,${y - el.offsetHeight / 2 + (1 - k) * 24}px)`; }
const SUBY = Math.min(H * .8, AMAN.bawah - 90);
const muatPeta = () => { const DAR = bacaDaratan(); if (!DAR) { $('#galat').style.display = 'block'; __errs.push('daratan-50m.js tidak ditemukan'); return; }
  panggang(DAR); siapkanGL(); G.siap = true; grainOn(.08);
  return Promise.all([document.fonts.load("700 60px 'Cormorant Garamond'"), document.fonts.load("800 62px 'Figtree'")]); };
function petaDasar(t) { OV.clearRect(0, 0, W, H); AW.clearRect(0, 0, W, H); $('#tilt').style.opacity = .8;
  $('#gelap').style.opacity = Math.max(1 - sstep(0, .5, t), sstep(MOMEN.DUR - .4, MOMEN.DUR, t));
  kameraMedan(t); R3.U.uT.value = t; R3.U.uPantai.value = .5; R3.ren.render(R3.sm, R3.cam); }
const K1 = $('#kick1'); if (K1) { K1.style.left = AMAN.kiri + 'px'; K1.style.right = (W - AMAN.kanan) + 'px'; K1.style.top = (AMAN.atas + 20) + 'px'; }
'''

def peta(nama, judul, nomor, komentar, body, css, teks, mulai, ganti, momen, data, km, frame, kunci_sub, bangun):
    s = S2
    s = rep(s, '<!--@TITLE Selayar · adegan 2 — jalur pelayaran & genderang perunggu-->', f'<!--@TITLE {judul}-->')
    s = rep(s, '#galat{', css + '\n#galat{')
    s = ganti_antara(s, '<div class="pul" id="pSel">', '<span class="ln"></span></div>\n', body + '\n')
    s = ganti_antara(s, '/* ====', '===== */', '/* ' + komentar + ' */')
    kjs, akhir = kata(teks, mulai, ganti)
    s = ganti_antara(s, 'const KATA = [', 'DUR: 16.0};', kjs + "\nconst kt = w => KATA.find(k => k.w.toLowerCase().startsWith(w.toLowerCase())).t0;\nconst MOMEN = {" + momen + ", DUR: %.2f};" % (akhir + 1.1))
    s = s.replace("const kt = w => KATA.find(k => k.w.toLowerCase().startsWith(w.toLowerCase())).t0;\nconst kt = w", "const kt = w", 1)
    s = ganti_antara(s, '// jalur pelayaran (perkiraan', 'const JALUR = [], CABANG = [];', data + '\nconst JALUR = [], CABANG = [];')
    s = rep(s, '\n  siapkanGenderang();\n', '\n')
    s = ganti_antara(s, 'const KM = [', '[MOMEN.drum, 120.5, -6.1, 3.0, 10, 80]];', 'const KM = ' + km + ';')
    s = s[:s.index('/* ---------------- [G] JALUR EMAS')] + PETA_LIB + frame + '''
const SCENE = {
  dur: MOMEN.DUR, kata: KATA,
  sub: {gaya: 'polos', maks: 3, font: "800 62px 'Figtree'", warna: '#FFF1DA', aksen: '#F0B35A', kunci: ''' + re.sub(r"[.,]'", "'", kunci_sub) + ''', y: () => ({x: W / 2, y: SUBY})},
  audio: {vo: [], sfx: [], music: null},
  muat: muatPeta,
  build(tl) { ''' + bangun + ''' },
  frame(t) { if (!G.siap) return; petaDasar(t); gambarAdegan(t); }
};
'''
    d = siapkan(nama, peta=True)
    open(f'{d}/scene.html', 'w').write(s)
    print(nama, 'DUR %.1f' % (akhir + 1.1))

exec(open(os.path.join(os.path.dirname(__file__), 'adegan.py')).read())
