# isi adegan 3–10 (dibaca oleh gen.py)
TAHUN = {'1605': 'seribuenamratuslima', '1575': 'seriburimaratustujuhpuluhlima'}
PILIH = sys.argv[1:] or ['3', '4', '5', '6', '7', '8', '9', '10']

PUL_CSS = '''.pul small{display:block;font:600 34px/1.2 'Cormorant Garamond',serif;letter-spacing:.3em;color:#F6C27C;margin-top:6px}'''

# ---------------------------------------------------------------- 3 · DIKEPUNG ISLAM (peta)
if '3' in PILIH: peta('selayar-03', 'Selayar · adegan 3 — Islam sudah di sekeliling', 3,
  'SELAYAR · ADEGAN 3 — "Di sekelilingnya, Islam sudah lebih dulu tiba". Titik cahaya menyala satu per satu (Ternate abad 15, Gorontalo & Buton abad 16, '
  'komunitas Melayu Muslim di Makassar), busur cahaya mengarah ke Selayar. Sumber: Rahim Yunus, Jurnal Rihlah 2014 (mengutip de Graaf & Pigeaud; Pelras).',
  '''<div class="pul" id="pSel">SELAYAR</div>
<div class="pul" id="pTer">TERNATE<small>ABAD 15</small></div>
<div class="pul" id="pGor">GORONTALO<small>ABAD 16</small></div>
<div class="pul" id="pBut">BUTON<small>ABAD 16</small></div>
<div class="pul" id="pMak">MAKASSAR<small>PEDAGANG MELAYU MUSLIM</small></div>
<div class="kick" id="kick1">SEBELUM 1605<span class="ln"></span></div>''', '',
  'Di sekelilingnya, Islam sudah lebih dulu tiba. Ternate di abad kelima belas. Gorontalo dan Buton di abad keenam belas. Di Makassar pun, pedagang Melayu Muslim sudah menetap.',
  .5, TAHUN,
  "kick: .5, ternate: kt('ternate') - .2, gorontalo: kt('gorontalo') - .2, buton: kt('buton') - .2, makassar: kt('makassar') - .2",
  "const SEL = [120.49, -6.12], AKHIR3 = MOMEN.makassar + 1.8;\nconst TITIK3 = [['#pTer', [127.37, .79], 'ternate', .16, -80], ['#pGor', [123.06, .54], 'gorontalo', -.12, -80], ['#pBut', [122.61, -5.47], 'buton', .3, 85], ['#pMak', [119.42, -5.14], 'makassar', -.35, -85]];",
  "[[0, 120.49, -6.1, 3.4, 0, 84], [2.0, 120.9, -5.2, 9, 8, 76], [MOMEN.ternate + .3, 124.6, -1.6, 15, 35, 64], [MOMEN.gorontalo + .5, 123.0, -2.2, 14, 25, 66],"
  " [MOMEN.buton + .4, 122.0, -4.4, 11, 15, 70], [MOMEN.makassar + .5, 120.6, -4.8, 10, 0, 72], [AKHIR3 - .2, 122.2, -3.0, 20, 32, 72], [MOMEN.DUR, 122.6, -2.7, 22.5, 36, 72]]",
  r'''
const B3 = TITIK3.map(([el, p, w, h, dy]) => ({el, p, dy, m: MOMEN[w], b: rapat(busur(p, SEL, h), .03)}));
function tempel2(el, lon, lat, t, a, b, c, dy) { const k1 = E.out(seg(t, a, a + .6)) * (1 - seg(t, b, b + .4)), k2 = E.out(seg(t, c, c + .6)) * (1 - seg(t, MOMEN.DUR - .6, MOMEN.DUR - .2));
  tempel(el, lon, lat, t, -9, 99, dy); el.style.opacity = Math.max(k1, k2) * (+el.style.opacity > 0 ? 1 : 0); }
function gambarAdegan(t) {
  B3.forEach((o, i) => { gambarRute(o.b, E.io(seg(t, o.m + .4, o.m + 2.2)), t, .5, .9); });
  cahaya(...SEL, t, sstep(.3, 1, t), 26);
  B3.forEach((o, i) => { cahaya(...o.p, t + i, sstep(o.m - .1, o.m + .5, t), 22); tempel2($(o.el), ...o.p, t, o.m, (B3[i + 1] ? B3[i + 1].m : AKHIR3) - .3, i < 2 ? AKHIR3 : 999, o.dy); });
  tempel2($('#pSel'), SEL[0], SEL[1], t, .6, MOMEN.ternate - .3, 999, 90);
}''',
  "['islam', 'ternate', 'gorontalo', 'buton', 'makassar', 'muslim']",
  "wIn(tl, K1, MOMEN.kick, {st: .05}); tl.to('#kick1 .ln', {width: 300, duration: .6, ease: 'power2.out'}, MOMEN.kick + .3); wOut(tl, K1, MOMEN.ternate - .4);")

# ---------------------------------------------------------------- 5 · KEMBALI (peta)
if '5' in PILIH: peta('selayar-05', 'Selayar · adegan 5 — kembali tiga puluh tahun kemudian', 5,
  'SELAYAR · ADEGAN 5 — tiga perahu cahaya datang dari barat; Luwu menyala (Feb 1605), lalu Gowa–Tallo (22 Sep 1605). Garis waktu di atas. '
  'Rute = perkiraan ilustrasi, bukan catatan pelayaran. Sumber: Rahim Yunus 2014; Jurnal Al-Qalam.',
  '''<div class="pul" id="pLuwu">LUWU<small>FEBRUARI 1605</small></div>
<div class="pul" id="pGowa">GOWA–TALLO<small>22 SEPTEMBER 1605</small></div>
<div class="kick" id="kick1">30 TAHUN KEMUDIAN<span class="ln"></span></div>
<div id="lini"><div class="tr"><i id="liniIsi"></i></div><b class="d1" id="d1"></b><b class="d2" id="d2"></b>
<span class="l1">FEB 1605<small>LUWU</small></span><span class="l2">SEP 1605<small>GOWA–TALLO</small></span></div>''',
  '''#lini{position:absolute;left:0;right:0;height:170px;opacity:0;pointer-events:none}
#lini .tr{position:absolute;left:150px;right:150px;top:30px;height:5px;background:rgba(255,241,218,.28);border-radius:3px}
#liniIsi{display:block;height:100%;width:0;background:#F0B35A;border-radius:3px;box-shadow:0 0 14px rgba(240,179,90,.8)}
#lini b{position:absolute;top:18px;width:28px;height:28px;margin-left:-14px;border-radius:50%;background:#1a2230;border:4px solid #F0B35A}
#lini .d1{left:150px}#lini .d2{left:calc(100% - 150px)}
#lini span{position:absolute;top:66px;width:300px;margin-left:-150px;text-align:center;font:700 44px/1 'Cormorant Garamond',serif;letter-spacing:.14em;color:#FFF1DA;text-shadow:0 3px 14px rgba(0,0,0,.8)}
#lini span small{display:block;margin-top:8px;font:600 30px/1 'Cormorant Garamond',serif;letter-spacing:.26em;color:#F6C27C}
#lini .l1{left:150px}#lini .l2{left:calc(100% - 150px)}''',
  'Tiga puluh tahun kemudian, ia kembali bersama dua ulama lain. Februari 1605, raja Luwu memeluk Islam. September, giliran raja Gowa dan Tallo.',
  .5, TAHUN,
  "kick: .5, dua: kt('dua'), feb: kt('februari') - .2, luwu: kt('luwu') - .2, sep: kt('september') - .2, gowa: kt('gowa') - .2",
  "const LUWU = [120.19, -3.0], GOWA = [119.43, -5.2], SEL = [120.49, -6.12];\n"
  "const RUTE1 = [[111.2, -5.45], [112.6, -5.7], [115.0, -5.6], [117.6, -5.5], [119.2, -5.75], [120.0, -5.95], [120.45, -5.6], [120.55, -4.8], [120.62, -3.9], [120.35, -3.15]];\n"
  "const RUTE2 = [[120.35, -3.15], [120.62, -3.9], [120.6, -4.9], [120.6, -5.75], [120.1, -5.95], [119.6, -5.75], [119.38, -5.3]];",
  "[[0, 111.0, -5.5, 5, 72, 60], [MOMEN.dua + .5, 113.4, -5.6, 7, 66, 62], [MOMEN.feb, 119.6, -5.2, 10, 25, 64], [MOMEN.luwu + .9, 120.3, -3.7, 7.5, 5, 70],"
  " [MOMEN.sep + .3, 120.2, -4.8, 9.5, -10, 72], [MOMEN.gowa + 1, 119.6, -5.25, 6.5, -15, 74], [MOMEN.DUR, 119.8, -5.5, 8.5, -5, 76]]",
  r'''
const R1 = rapat(RUTE1, .03), R2 = rapat(RUTE2, .03);
const LINI = $('#lini'); LINI.style.top = (AMAN.atas + 30) + 'px';
function gambarAdegan(t) {
  const u1 = E.io(seg(t, .2, MOMEN.luwu - .1)), u2 = E.io(seg(t, MOMEN.sep - .2, MOMEN.gowa - .1));
  gambarRute(R1, u1, t, .8); gambarRute(R2, u2, t, .6, .8);
  const kp1 = 1 - sstep(MOMEN.luwu, MOMEN.luwu + .6, t), kp2 = sstep(MOMEN.sep - .3, MOMEN.sep, t) * (1 - sstep(MOMEN.gowa, MOMEN.gowa + .6, t));
  [0, .012, .024].forEach(o => { perahuDi(R1, u1 - o, kp1); perahuDi(R2, u2 - o, kp2); });
  cahaya(...SEL, t, .55 * sstep(MOMEN.sep, MOMEN.sep + .8, t) * (1 - sstep(MOMEN.gowa, MOMEN.gowa + 1, t)), 14);
  cahaya(...LUWU, t, sstep(MOMEN.luwu - .1, MOMEN.luwu + .5, t), 24); cahaya(...GOWA, t + 1, sstep(MOMEN.gowa - .1, MOMEN.gowa + .5, t), 24);
  tempel($('#pLuwu'), ...LUWU, t, MOMEN.luwu, MOMEN.sep, -90); tempel($('#pGowa'), ...GOWA, t, MOMEN.gowa, MOMEN.DUR - .6, -90);
  LINI.style.opacity = sstep(MOMEN.feb - .4, MOMEN.feb + .2, t) * (1 - sstep(MOMEN.DUR - .6, MOMEN.DUR - .2, t));
  const isi = .5 * sstep(MOMEN.feb, MOMEN.luwu + .4, t) + .5 * sstep(MOMEN.sep, MOMEN.gowa + .4, t); $('#liniIsi').style.width = (isi * 100) + '%';
  $('#d1').style.background = t > MOMEN.luwu ? '#F0B35A' : '#1a2230'; $('#d2').style.background = t > MOMEN.gowa ? '#F0B35A' : '#1a2230';
}''',
  "['kembali', 'luwu', 'islam', 'gowa', 'tallo']",
  "wIn(tl, K1, MOMEN.kick, {st: .05}); tl.to('#kick1 .ln', {width: 300, duration: .6, ease: 'power2.out'}, MOMEN.kick + .3); wOut(tl, K1, MOMEN.feb - .6);")

# ---------------------------------------------------------------- 4 · AJAKAN YANG DITOLAK (dunia, senja, istana Gowa)
if '4' in PILIH: dunia('selayar-04', 'Selayar · adegan 4 — ajakan yang ditolak', 4,
  '''<div class="kartu" id="kNama">Khatib Abdul Makmur<small>DATUK RI BANDANG · MINANGKABAU</small></div>
<div class="judul" id="tJudul">±1575<small>ISTANA GOWA</small></div>
<div class="catat" id="cIlus">ilustrasi</div>''',
  'Ulama itu bernama Khatib Abdul Makmur, dikenal sebagai Datuk ri Bandang, dari Minangkabau. Sekitar tahun 1575, ia pernah mengajak raja Gowa memeluk Islam. Ajakannya ditolak.',
  1.0, TAHUN,
  "nama: kt('khatib') - .3, namaKeluar: kt('sekitar') - .5, tahun: kt('sekitar') - .1, tahunKeluar: kt('ajakannya') - .4, tolak: kt('ajakannya')",
  dict(zenit='#1E2448', tengah='#6E5876', cakrawala='#F08A4B', matahari='#FF9A55', kabut='#8E7380', kabutMatahari='#FFAA70'),
  '-.82, .09, -.56',
  None, r'''
MASJID.visible = false; PERAHU.forEach(p => p.visible = false); KELAPA.forEach(k => { if (Math.abs(k.x) < 30 && Math.abs(k.z) < 30) k.s = .0001; });
const IST = istana(0, -2, 19, 10, 3.2);
const ULAMA = sosok(5.5, 9.5, '#d8cfbd', '#f2ede2'), PENGAWAL = sosok(3.4, 7.0, '#3a1e18', '#7a1f1a');
ULAMA.rotation.y = Math.PI * .85; PENGAWAL.rotation.y = -Math.PI * .2;
const PERGI = perahu(-150, -120, 2.3, -.62);
const lampu = new THREE.PointLight(C('#FFA54F'), 2.4, 40, 2); lampu.position.set(0, H0 + 6, 4); S.add(lampu);
matahari.intensity = 3.4; UK.uKd.value = .0009;
Object.assign(GRADE, {ex: 1.2, bl: .7, hangat: .7, fokus: [0, 5, 0]});
const KUNCI_ADEGAN = [[0, [30, H0 + 2.4, 27], [-2, H0 + 6, -2]], [3.5, [25, H0 + 3.4, 22], [-3, H0 + 6.5, -3]], [MOMEN.tahun, [19, H0 + 7, 25], [-6, H0 + 7, -6]],
  [MOMEN.tolak - .6, [10, H0 + 15, 26], [-60, H0 + 2, -50]], [MOMEN.DUR, [4, H0 + 22, 28], [-150, Y_LAUT + 4, -118]]];
const L_IST = lbl('istana Gowa', 160, -230), L_PERAHU = lbl('ajakan ditolak', -150, -210, 58);
function ekstra(t) { const k = E.io(seg(t, 0, MOMEN.DUR)); PERGI.position.set(lerp(-150, -235, k), Y_LAUT + .25 * Math.sin(t * .8), lerp(-120, -178, k)); }
function teks(t) { subLatar(t); taruh('#kNama', AMAN.atas + 90); taruh('#tJudul', AMAN.atas + 60);
  Object.assign($('#vJudul').style, {top: (AMAN.atas - 60) + 'px', opacity: seg(t, MOMEN.nama, MOMEN.nama + .5) * (1 - seg(t, MOMEN.tahunKeluar, MOMEN.tahunKeluar + .5))});
  const [ix, iy] = proyeksi(0, H0 + 12, -2); L_IST.atur(t, MOMEN.tahun + 1.2, MOMEN.tolak - .4, ix, iy);
  const pp = PERGI.position, [px, py] = proyeksi(pp.x, pp.y + 20, pp.z); L_PERAHU.atur(t, MOMEN.tolak + .4, MOMEN.DUR - .4, px, py);
  const c = $('#cIlus'); c.style.left = (AMAN.kiri + 10) + 'px'; c.style.top = (AMAN.bawah - 40) + 'px'; c.style.opacity = .7 * sstep(.5, 1.2, t) * (1 - sstep(MOMEN.DUR - .6, MOMEN.DUR, t)); }
''',
  "['khatib', 'makmur', 'datuk', 'bandang', 'minangkabau', '1575', 'gowa', 'ditolak.']",
  "wIn(tl, $('#kNama'), MOMEN.nama, {st: .08, b: 14, d: .8}); wOut(tl, $('#kNama'), MOMEN.namaKeluar); wIn(tl, $('#tJudul'), MOMEN.tahun, {st: .1, b: 16, d: .9}); wOut(tl, $('#tJudul'), MOMEN.tahunKeluar);")

# ---------------------------------------------------------------- 6 · SINGGAH DI SELAYAR (dunia, pagi, pantai → bukit)
if '6' in PILIH: dunia('selayar-06', 'Selayar · adegan 6 — mendarat di Babaere, mendaki ke Gantarang', 6,
  '''<div class="kick" id="kick1">ANTARA FEB–SEP 1605</div>
<div class="kick" id="kick2">MENURUT CERITA WARGA</div>''',
  'Di antara dua peristiwa itu, diperkirakan ia singgah di Selayar. Menurut cerita warga, ia mendarat di pantai Babaere, lalu mendaki ke kampung Gantarang Lalang Bata, di atas bukit.',
  .5, TAHUN,
  "kira: kt('diperkirakan') - .2, warga: kt('menurut') - .2, babaere: kt('babaere') - .2, mendaki: kt('mendaki') - .2, gantarang: kt('gantarang') - .2",
  {}, '.7, .26, .68',
  None, r'''
MASJID.visible = false;   // masjid tua belum digambar di sini: fokus pada kedatangan
PERAHU.forEach(p => p.visible = false);
const DGX = .7071; const dg = (d, w, dy) => { const x = d * DGX + w * DGX, z = -d * DGX + w * DGX; return [x, Math.max(Hh(x, z), Y_LAUT) + dy, z]; };
let DP = 60; while (Hh(DP * DGX, -DP * DGX) > Y_LAUT - .6 && DP < 500) DP += .5;
// pasir di garis pantai
{ const p = tanahG.attributes.position, c = tanahG.attributes.color, pasir = C('#B9A27C'); for (let i = 0; i < p.count; i++) { const y = p.getY(i), k = 1 - ss(Y_LAUT + .2, Y_LAUT + 3.2, y);
    if (k > 0) { c.setXYZ(i, lerp(c.getX(i), pasir.r, k), lerp(c.getY(i), pasir.g, k), lerp(c.getZ(i), pasir.b, k)); } } c.needsUpdate = true; }
const PB = dg(DP + 5, 3, 0), LABUH = perahu(PB[0], PB[2], 1.3, Math.PI / 4); LABUH.children[1].material.emissive = C('#000000'); LABUH.children[1].material.color = C('#8a6a48');
// jalan setapak berpasir dari pantai ke gerbang batu (d=58) lalu ke kampung
const JALAN = []; for (let d = DP - 1; d > 8; d -= 1.5) JALAN.push(dg(d, 3.5 * Math.sin(d * .045) + (d < 58 ? (58 - d) * .06 : 0), .07));
{ const P = [], I = []; JALAN.forEach((q, i) => { const n = JALAN[Math.min(i + 1, JALAN.length - 1)], m = JALAN[Math.max(i - 1, 0)], dx = n[0] - m[0], dz = n[2] - m[2], l = Math.hypot(dx, dz) || 1, ox = -dz / l * .9, oz = dx / l * .9;
    P.push(q[0] + ox, Hh(q[0] + ox, q[2] + oz) + .07, q[2] + oz, q[0] - ox, Hh(q[0] - ox, q[2] - oz) + .07, q[2] - oz); if (i) { const a = i * 2; I.push(a - 2, a - 1, a, a - 1, a + 1, a); } });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals();
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({color: C('#9C8463'), roughness: 1, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2})); m.receiveShadow = true; S.add(m); }
// gerbang batu kampung (dua tiang batu bertumpuk)
const GERBANG = dg(58, 0, 0); for (const s of [-1, 1]) for (let k = 0; k < 5; k++) { const b = new THREE.Mesh(batuG, mBatuKali); b.position.set(GERBANG[0] + s * 1.6 * DGX, GERBANG[1] + .3 + k * .42, GERBANG[2] + s * 1.6 * DGX); b.scale.setScalar(.9 - k * .06); b.rotation.y = k; b.castShadow = true; S.add(b); }
// rombongan: ulama + dua pendamping berjalan dari pantai
const ROMB = [sosok(0, 0, '#d8cfbd', '#f2ede2'), sosok(0, 0, '#6b5a44', '#e9e2d2', .95), sosok(0, 0, '#4b3a2a', '#e9e2d2', .95)];
const jalanDi = u => { const f = clamp(u) * (JALAN.length - 1), i = Math.min(JALAN.length - 2, f | 0), k = f - i, a = JALAN[i], b = JALAN[i + 1]; return [lerp(a[0], b[0], k), lerp(a[2], b[2], k), Math.atan2(b[0] - a[0], b[2] - a[2])]; };
const uAt = t => E.io(seg(t, MOMEN.babaere - 1.2, MOMEN.DUR)) * .62;
const ikut = (t, bel, sam, nai) => { const [x, z] = jalanDi(uAt(t)), d = (x - z) * DGX, w = (x + z) * DGX; return [dg(d + bel, w + sam, nai), [x, Hh(x, z) + 1.4, z]]; };
const KUNCI_ADEGAN = [[0, dg(DP + 70, 34, 18), dg(DP - 18, 0, 5)], [MOMEN.babaere - .4, ...ikut(MOMEN.babaere - .4, 44, 30, 13)], [MOMEN.mendaki + .5, ...ikut(MOMEN.mendaki + .5, 24, 18, 9)],
  [MOMEN.gantarang + .6, dg(92, 26, 22), dg(30, 0, 4)], [MOMEN.DUR, dg(84, 30, 34), dg(10, 0, 2)]];
Object.assign(GRADE, {fokus: dg(DP - 6, 0, 3)});
const L_PANTAI = lbl('Pantai Babaere', -150, -420), L_KAMPUNG = lbl('Gantarang Lalang Bata', -160, -260);
function ekstra(t) { const u = uAt(t);
  ROMB.forEach((o, i) => { const [x, z, a] = jalanDi(u - i * .02); o.position.set(x, Hh(x, z), z); o.rotation.y = a; o.position.y += Math.abs(Math.sin(t * 5 + i)) * .04; });
  LABUH.position.y = Y_LAUT + .15 * Math.sin(t * .8); const q = jalanDi(u); GRADE.fokus = [q[0], Hh(q[0], q[1]) + 2, q[1]]; }
function teks(t) { subLatar(t); taruh('#kick1', AMAN.atas + 30); taruh('#kick2', AMAN.atas + 30);
  const b = dg(DP - 1, 0, 1), [bx, by] = proyeksi(...b); L_PANTAI.atur(t, MOMEN.babaere + .2, MOMEN.gantarang - .2, bx, by);
  const [gx, gy] = proyeksi(0, H0 + 6, 0); L_KAMPUNG.atur(t, MOMEN.gantarang + .5, MOMEN.DUR - .4, gx, gy); }
''',
  "['diperkirakan', 'selayar.', 'babaere,', 'gantarang', 'lalang', 'bata,']",
  "wIn(tl, $('#kick1'), MOMEN.kira, {st: .05}); wOut(tl, $('#kick1'), MOMEN.warga - .5); wIn(tl, $('#kick2'), MOMEN.warga, {st: .05}); wOut(tl, $('#kick2'), MOMEN.mendaki + .3);")

# ---------------------------------------------------------------- 7 · MENEMUI RAJA (dunia, malam, cahaya menyebar)
if '7' in PILIH: dunia('selayar-07', 'Selayar · adegan 7 — dari istana ke rakyat', 7,
  '''<div class="kick" id="kick1">RAJA GANTARANG</div>''',
  'Ia tidak berdakwah ke semua orang sekaligus. Ia lebih dulu menemui raja Gantarang, Pangali Patta Raja. Setelah raja memeluk Islam, ajaran itu menyebar dari istana ke rakyatnya.',
  .5, TAHUN,
  "lebih: kt('lebih') - .2, raja: kt('pangali') - .2, setelah: kt('setelah') - .2, sebar: kt('ajaran') - .2",
  dict(zenit='#080E24', tengah='#1C2742', cakrawala='#4A3F5C', matahari='#A9BFE8', kabut='#2B3350', kabutMatahari='#48506E'),
  '-.45, .42, .55',
  None, r'''
MASJID.visible = false; PERAHU.forEach(p => p.visible = false); KELAPA.forEach(k => { if (Math.abs(k.x) < 26 && Math.abs(k.z) < 26) k.s = .0001; });
const IST = istana(0, -1, 15, 9, 2.9);
matahari.intensity = 1.1; isi.intensity = .25; UK.uKd.value = .0011; UK.uKh.value = 22;
Object.assign(GRADE, {ex: 1.35, bl: 1.0, hangat: .2, sat: .95, ry: 0, fokus: [0, H0 + 4, 2]});
const lampuI = new THREE.PointLight(C('#FFA24A'), 1.6, 30, 2); lampuI.position.set(2, H0 + 3.6, 8); S.add(lampuI);
const ULAMA = sosok(3.6, 8.2, '#d8cfbd', '#f2ede2'), RAJA = sosok(1.8, 8.6, '#5a1a14', '#c9a24a', 1.03); ULAMA.rotation.y = -1.9; RAJA.rotation.y = 1.4;
// kampung: rumah tambahan supaya cahaya punya tujuan
const RUMAH2 = []; { const r = rng(77); for (let i = 0; i < 26; i++) { const a = r() * 6.28, d = 22 + r() * 70, x = Math.cos(a) * d, z = Math.sin(a) * d; if (Hh(x, z) < Y_LAUT + 4 || (x < -10 && z > 0 && d < 50)) continue; RUMAH2.push({x, z, r: r() * 6}); } }
const rumah2 = new THREE.InstancedMesh(rumahG, rumah.material, RUMAH2.length); RUMAH2.forEach((h, i) => { _o.position.set(h.x, Hh(h.x, h.z), h.z); _o.rotation.set(0, h.r, 0); _o.scale.setScalar(.95); _o.updateMatrix(); rumah2.setMatrixAt(i, _o.matrix); });
rumah2.castShadow = rumah2.receiveShadow = true; S.add(rumah2);
const SEMUA = RUMAH.concat(RUMAH2).map(h => ({x: h.x, z: h.z, y: Hh(h.x, h.z) + 3.1, d: Math.hypot(h.x, h.z + 1)}));
SEMUA.forEach(h => { h.sp = kilau('#FFB060', 4.2); h.sp.position.set(h.x, h.y, h.z); h.on = 0; });
const dMax = Math.max(...SEMUA.map(h => h.d)); SEMUA.forEach(h => h.on = MOMEN.sebar + .2 + (h.d / dMax) * (MOMEN.DUR - MOMEN.sebar - 1.4));
const kI = kilau('#FFC070', 3.5); kI.position.set(IST.userData.tangga[0], H0 + 3.4, 4.6);
const MOTE = Array.from({length: 120}, (_, i) => ({h: SEMUA[i % SEMUA.length], o: hash(i) * .5, sp: kilau('#FFD9A0', 1.1)}));
const KUNCI_ADEGAN = [[0, [6, H0 + 2.6, 20], [1, H0 + 4.4, 4]], [MOMEN.raja, [5, H0 + 2.6, 15.5], [2, H0 + 2.4, 8.2]], [MOMEN.setelah + .6, [10, H0 + 9, 30], [0, H0 + 3, 0]],
  [MOMEN.sebar + 2, [24, H0 + 30, 62], [0, H0, -4]], [MOMEN.DUR, [34, H0 + 52, 92], [0, H0 - 4, -10]]];
const L_RAJA = lbl('Pangali Patta Raja', -150, -250);
function ekstra(t) { kI.material.opacity = .6 + .08 * Math.sin(t * 7) * Math.sin(t * 3.1); lampuI.intensity = 1.6 + .15 * Math.sin(t * 6.3);
  SEMUA.forEach((h, i) => { const k = sstep(h.on, h.on + .6, t); h.sp.material.opacity = k * (.55 + .1 * Math.sin(t * 6 + i)); h.sp.visible = k > .01; });
  MOTE.forEach((m, i) => { const f = seg(t, m.h.on - 1.3 - m.o * .4, m.h.on + .05 - m.o * .4); m.sp.visible = f > 0 && f < 1;
    if (m.sp.visible) { const s = E.io(f); m.sp.position.set(lerp(0, m.h.x, s), lerp(H0 + 5, m.h.y, s) + Math.sin(Math.PI * s) * (6 + m.h.d * .12), lerp(3, m.h.z, s)); m.sp.material.opacity = Math.sin(Math.PI * f) * .9; } }); }
function teks(t) { subLatar(t); taruh('#kick1', AMAN.atas + 30);
  const p = RAJA.position, [rx, ry] = proyeksi(p.x, p.y + 2.1, p.z); L_RAJA.atur(t, MOMEN.raja + .3, MOMEN.setelah + 1.2, rx, ry); }
''',
  "['raja', 'gantarang,', 'pangali', 'patta', 'islam,', 'menyebar', 'rakyatnya.']",
  "wIn(tl, $('#kick1'), MOMEN.raja, {st: .05}); wOut(tl, $('#kick1'), MOMEN.setelah + 1);")

# ---------------------------------------------------------------- 8 · MASJID BATU (dunia, sinar-x 17 tiang)
if '8' in PILIH: dunia('selayar-08', 'Selayar · adegan 8 — masjid batu dan tujuh belas tiang', 8,
  '''<div class="kartu" id="kTiang">17 tiang<small>= 17 RAKAAT SALAT WAJIB SEHARI</small></div>
<div class="kick" id="hitung" style="font-size:150px;letter-spacing:.02em"></div>
<div class="catat" id="cIlus">rekonstruksi · tata letak tiang ilustratif</div>''',
  'Di Gantarang berdiri sebuah masjid tua. Dindingnya ribuan batu kali, disusun tanpa perekat. Di dalamnya ada tujuh belas tiang, sama dengan jumlah rakaat salat wajib sehari. Tiang utamanya bahkan tidak menyentuh lantai.',
  .5, TAHUN,
  "dinding: kt('dindingnya') - .2, dalam: kt('dalamnya') - .3, tujuh: kt('tujuh') - .2, rakaat: kt('rakaat'), utama: kt('utamanya') - .4, lantai: kt('lantai')",
  dict(cakrawala='#F4BE86', kabut='#C9B7AA'), '.62, .34, .7',
  None, r'''
PERAHU.forEach(p => p.visible = false);
// 16 tiang + 1 tiang utama (menggantung pada rangka, tak menapak lantai). Tata letak = ilustrasi.
const TIANG = [], mT = i => new THREE.MeshStandardMaterial({map: texKayu, roughness: .8, emissive: C('#FFB24A'), emissiveIntensity: 0});
[-4.2, -1.4, 1.4, 4.2].forEach(x => [-3.6, -1.2, 1.2, 3.6].forEach(z => { const dalam = Math.abs(x) < 2 && Math.abs(z) < 2, h = dalam ? WH + 3.6 : WH;
  const m = tambah(new THREE.CylinderGeometry(.17, .19, h - .5, 10), mT(), x, .5 + (h - .5) / 2, z); TIANG.push(m); }));
const UTAMA = tambah(new THREE.CylinderGeometry(.24, .26, WH + 3.6 - 1.15, 12), mT(), 0, 1.15 + (WH + 3.6 - 1.15) / 2, 0); TIANG.push(UTAMA);
[[1.4, 1.2], [-1.4, 1.2], [1.4, -1.2], [-1.4, -1.2]].forEach(([x, z]) => { const b = tambah(new THREE.BoxGeometry(Math.hypot(x, z), .22, .22), mKayu, x / 2, WH + 1.6, z / 2); b.rotation.y = -Math.atan2(z, x); });
const CELAH = kilau('#FFD27A', 1.6); CELAH.position.set(0, H0 + .82, 0); CELAH.material.opacity = 0;
// garis rangka "sinar-x"
const mGaris = new THREE.LineBasicMaterial({color: C('#FFD9A0'), transparent: true, opacity: 0, depthWrite: false, fog: false}); mGaris.userData.kb = 1;
MASJID.children.slice().forEach(m => { if (!m.isMesh || TIANG.includes(m)) return; const l = new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry, 25), mGaris); l.position.copy(m.position); l.rotation.copy(m.rotation); l.scale.copy(m.scale); MASJID.add(l); });
const PUDAR = [mBatuD, mIjuk, mBatu, mGelap, mKayu]; PUDAR.forEach(m => { m.transparent = true; });
const KUNCI_ADEGAN = [[0, [-26, H0 + 4, 24], [0, H0 + 4.5, 0]], [MOMEN.dinding - .2, [-8.5, H0 + 2.2, 11], [-3, H0 + 1.8, 5.3]], [MOMEN.dalam - .4, [-6.5, H0 + 2.6, 10.5], [1, H0 + 2.2, 5.3]],
  [MOMEN.tujuh + .3, [-14, H0 + 12, 15], [0, H0 + 3, 0]], [MOMEN.utama + .2, [-10, H0 + 7, 11], [0, H0 + 2.2, 0]], [MOMEN.DUR, [-8.5, H0 + 3.8, 9.8], [0, H0 + 1.5, 0]]];
const L_BATU = lbl('batu kali tanpa perekat', 150, -280), L_CELAH = lbl('tak menyentuh lantai', 150, -240);
let NYALA = 0;
function ekstra(t) { const x = sstep(MOMEN.dalam - .2, MOMEN.dalam + 1.2, t);
  [[mBatuD, .1], [mIjuk, .06], [mBatu, .35], [mGelap, .1], [mKayu, .25]].forEach(([m, lo]) => { m.opacity = lerp(1, lo, x); m.depthWrite = x < .5; });
  mGaris.opacity = .55 * x; GRADE.ex = 1.15 + .1 * x;
  const t0 = MOMEN.tujuh, t1 = MOMEN.rakaat + .6; NYALA = 0;
  TIANG.forEach((m, i) => { const on = i < 16 ? lerp(t0, t1, i / 15) : t1 + .5, k = sstep(on, on + .25, t); if (t > on) NYALA = i + 1;
    m.material.emissiveIntensity = k * (i === 16 ? .35 + .2 * sstep(MOMEN.utama, MOMEN.utama + .6, t) : .22) * (1 - .4 * sstep(MOMEN.utama, MOMEN.utama + .6, t) * (i < 16)); });
  CELAH.material.opacity = .45 * sstep(MOMEN.utama + .3, MOMEN.utama + 1, t) * (.85 + .15 * Math.sin(t * 5)); }
function teks(t) { subLatar(t); taruh('#kTiang', AMAN.atas + 70); taruh('#hitung', AMAN.atas + 60);
  const [bx, by] = proyeksi(-3.5, H0 + 2.2, 5.3); L_BATU.atur(t, MOMEN.dinding + .2, MOMEN.dalam - .3, bx, by);
  const [cx, cy] = proyeksi(0, H0 + .85, 0); L_CELAH.atur(t, MOMEN.lantai - .3, MOMEN.DUR - .4, cx, cy);
  const h = $('#hitung'); h.textContent = NYALA; h.style.opacity = sstep(MOMEN.tujuh, MOMEN.tujuh + .3, t) * (1 - sstep(MOMEN.rakaat - .2, MOMEN.rakaat, t));
  const c = $('#cIlus'); c.style.left = (AMAN.kiri + 10) + 'px'; c.style.top = (AMAN.bawah - 40) + 'px'; c.style.opacity = .7 * sstep(MOMEN.dalam, MOMEN.dalam + 1, t) * (1 - sstep(MOMEN.DUR - .6, MOMEN.DUR, t)); }
''',
  "['masjid', 'batu', 'kali,', 'perekat.', 'tujuh', 'belas', 'tiang,', 'rakaat', 'lantai.']",
  "wIn(tl, $('#kTiang'), MOMEN.rakaat - .1, {st: .08, b: 14, d: .8}); wOut(tl, $('#kTiang'), MOMEN.utama - .2);")

# ---------------------------------------------------------------- 9 · MISTERI MAKAM (dunia, kabut tebal)
if '9' in PILIH: dunia('selayar-09', 'Selayar · adegan 9 — misteri makam', 9,
  '''<canvas id="ov"></canvas>
<div class="kick" id="kick1">DIYAKINI WARGA</div>''',
  'Di dekatnya ada makam yang diyakini warga sebagai makam Datuk ri Bandang. Tapi sumber Gowa menyebut makamnya di Tallo. Sejarawan menduga, makam di Gantarang milik muridnya.',
  .5, TAHUN,
  "makam: kt('makam') - .2, tapi: kt('tapi') - .2, tallo: kt('tallo') - .3, sejarawan: kt('sejarawan') - .2, murid: kt('muridnya') - .3",
  dict(zenit='#4A5670', tengah='#9AA2AE', cakrawala='#D6B89C', matahari='#FFD2A0', kabut='#B5B0AC', kabutMatahari='#E8CDB0'),
  '.7, .14, .68',
  None, r'''
PERAHU.forEach(p => p.visible = false);
UK.uKd.value = .02; UK.uKh.value = 10; matahari.intensity = 2.2; KELAPA.forEach(k => { if (k.x < 5 && Math.abs(k.z) < 34) k.s = .0001; });
Object.assign(GRADE, {ex: 1.1, sat: .86, hangat: .3, tilt: .45});
const GX = -21, GZ = -3, GY = Hh(GX, GZ);
const mNisan = new THREE.MeshStandardMaterial({color: C('#8f8b7e'), roughness: .95, map: texTanah, bumpMap: texTanah, bumpScale: .6});
const MAKAM = new THREE.Group(); MAKAM.position.set(GX, GY, GZ); MAKAM.rotation.y = .25; S.add(MAKAM);
tambah(new THREE.BoxGeometry(1.5, .45, 3.0), mBatu, 0, .22, 0, MAKAM); tambah(new THREE.BoxGeometry(1.1, .2, 2.6), mBatu, 0, .52, 0, MAKAM);
for (const z of [-1.05, 1.05]) { const g = new THREE.CylinderGeometry(.16, .26, z < 0 ? 1.05 : .8, 4); g.rotateY(Math.PI / 4); const n = tambah(g, mNisan, 0, .62 + (z < 0 ? .52 : .4), z, MAKAM); n.scale.z = .45;
  tambah(new THREE.SphereGeometry(.17, 10, 8), mNisan, 0, .62 + (z < 0 ? 1.08 : .84), z, MAKAM); }
{ const r = rng(9); for (let i = 0; i < 44; i++) { const u = i / 44 * 10.4, b = new THREE.Mesh(batuG, mBatu); let x, z;
    if (u < 3.6) { x = -1.8 + u; z = -1.9; } else if (u < 5.2) { x = 1.8; z = -1.9 + (u - 3.6) * 2.4; } else if (u < 8.8) { x = 1.8 - (u - 5.2); z = 1.9; } else { x = -1.8; z = 1.9 - (u - 8.8) * 2.4; }
    b.position.set(x, .15, z); b.scale.setScalar(.45 + r() * .2); b.rotation.y = r() * 6; b.castShadow = b.receiveShadow = true; MAKAM.add(b); } }
const OVC = $('#ov'); OVC.width = W; OVC.height = H; const OV = OVC.getContext('2d');
const KUNCI_ADEGAN = [[0, [GX - 9, GY + 1.3, GZ + 9], [GX, GY + .9, GZ]], [MOMEN.tapi - .3, [GX - 6, GY + 2.2, GZ + 6.5], [GX, GY + 1, GZ]],
  [MOMEN.tallo + .4, [GX + 6, GY + 12, GZ + 14], [GX - 60, GY + 4, GZ - 60]], [MOMEN.murid - .2, [GX + 5, GY + 9, GZ + 11], [GX - 20, GY, GZ - 16]], [MOMEN.DUR, [GX + 4, GY + 6, GZ + 8.5], [GX, GY + .5, GZ]]];
Object.assign(GRADE, {fokus: [GX, GY + 1, GZ]});
const L_MAKAM = lbl('makam Datuk ri Bandang?', 140, -300, 50), L_TALLO = lbl('Tallo, Makassar?', -150, -150, 64), L_MURID = lbl('makam muridnya?', 150, -260);
function ekstra(t) {}
function teks(t) { subLatar(t); OV.clearRect(0, 0, W, H); taruh('#kick1', AMAN.atas + 30); $('#kick1').style.opacity = sstep(MOMEN.makam, MOMEN.makam + .5, t) * (1 - sstep(MOMEN.tapi - .3, MOMEN.tapi + .2, t));
  const [mx, my] = proyeksi(GX, GY + 1.5, GZ); L_MAKAM.atur(t, MOMEN.makam + .3, MOMEN.tapi + .2, mx, my); L_MURID.atur(t, MOMEN.murid + .2, MOMEN.DUR - .4, mx, my);
  // garis putus-putus ke arah Tallo (barat laut, jauh di luar bingkai)
  const k = E.io(seg(t, MOMEN.tallo - .4, MOMEN.tallo + 1.6)), hilang = 1 - sstep(MOMEN.murid - .6, MOMEN.murid, t);
  if (k > 0 && hilang > 0) { const [ax, ay] = proyeksi(GX, GY + 1.2, GZ); const bx = AMAN.kiri + 190, by = AMAN.atas + 430;
    const cx = (ax + bx) / 2, cy = Math.min(ay, by) - 220; OV.save(); OV.globalAlpha = hilang; OV.lineCap = 'round'; OV.beginPath(); const N = 60;
    for (let i = 0; i <= N * k; i++) { const u = i / N, x = (1 - u) * (1 - u) * ax + 2 * u * (1 - u) * cx + u * u * bx, y = (1 - u) * (1 - u) * ay + 2 * u * (1 - u) * cy + u * u * by; i ? OV.lineTo(x, y) : OV.moveTo(x, y); }
    OV.strokeStyle = 'rgba(255,205,120,.35)'; OV.lineWidth = 12; OV.stroke(); OV.setLineDash([20, 18]); OV.lineDashOffset = -t * 50; OV.strokeStyle = '#FFF1CF'; OV.lineWidth = 4; OV.stroke(); OV.restore();
    L_TALLO.atur(t, MOMEN.tallo + 1.2, MOMEN.murid - .6, bx, by); } else L_TALLO.atur(t, 999, 999, 0, 0); }
''',
  "['makam', 'datuk', 'bandang.', 'gowa', 'tallo.', 'muridnya.']",
  "")

# ---------------------------------------------------------------- 10 · PENUTUP (dunia, emas, atap seng)
if '10' in PILIH: dunia('selayar-10', 'Selayar · adegan 10 — 1605?', 10,
  '''<div class="judul" id="tJudul">1605<small>HARI JADI SELAYAR</small></div>
<div class="judul" id="tTanya">1605?</div>
<div class="catat" id="cIlus">ilustrasi rekonstruksi</div>''',
  'Kini, tahun 1605 menjadi dasar hari jadi Selayar. Masjid Tua Gantarang masih berdiri, meski atapnya kini seng. Dan satu pertanyaan tetap terbuka: mungkinkah Islam sudah tiba di Selayar, jauh sebelum itu?',
  1.0, TAHUN,
  "kini: kt('kini') - .2, masjid: kt('masjid') - .2, seng: kt('seng') - .2, dan: kt('dan') - .2, tanya: kt('mungkinkah') - .2",
  dict(zenit='#2C3F6C', tengah='#A49AA4', cakrawala='#F7A462', matahari='#FFB863', kabut='#CDAE98', kabutMatahari='#FFC890'),
  '.74, .15, .66',
  None, r'''
// atap kini seng (lembaran bergelombang)
const texSeng = (() => { const c = kanvas(512, 512), x = c.getContext('2d'); x.fillStyle = '#8d8f8c'; x.fillRect(0, 0, 512, 512); const r = rng(10);
  for (let i = 0; i < 512; i += 8) { const g = x.createLinearGradient(i, 0, i + 8, 0); g.addColorStop(0, 'rgba(255,255,255,.18)'); g.addColorStop(.5, 'rgba(0,0,0,.2)'); g.addColorStop(1, 'rgba(255,255,255,.18)'); x.fillStyle = g; x.fillRect(i, 0, 8, 512); }
  for (let k = 0; k < 900; k++) { x.fillStyle = `rgba(${120 + r() * 60 | 0},${70 + r() * 30 | 0},40,${r() * .14})`; x.fillRect(r() * 512, r() * 512, 2 + r() * 14, 2 + r() * 30); }
  return tekstur(c, [5, 2]); })();
const mSeng = new THREE.MeshStandardMaterial({map: texSeng, bumpMap: texSeng, bumpScale: .8, metalness: .45, roughness: .5, side: THREE.DoubleSide});
MASJID.traverse(o => { if (o.material === mIjuk) o.material = mSeng; });
UK.uKd.value = .0002; Object.assign(GRADE, {ex: 1.18, hangat: .75, bl: .7});
GELAP = t => 1 - sstep(0, .3, t) * (1 - sstep(MOMEN.DUR - .9, MOMEN.DUR, t));
const KUNCI_ADEGAN = [[0, [-18, H0 + 3, 16], [0, H0 + 5, 0]], [MOMEN.masjid, [-17, H0 + 4.5, 17], [0, H0 + 6, 0]], [MOMEN.seng + .6, [-24, H0 + 13, 26], [0, H0 + 5, 0]],
  [MOMEN.dan + .6, [-62, H0 + 38, 74], [20, H0 - 6, -20]], [MOMEN.DUR, [-140, H0 + 92, 165], [60, Y_LAUT, -60]]];
const L_SENG = lbl('atap kini seng', 160, -260), L_MASJID = lbl('Masjid Tua Gantarang', -160, -260);
function ekstra(t) { GRADE.fokus = [0, H0 + 6 - 20 * sstep(MOMEN.dan, MOMEN.DUR, t), 0]; }
function teks(t) { subLatar(t); taruh('#tJudul', AMAN.atas + 60); taruh('#tTanya', AMAN.atas + 120);
  Object.assign($('#vJudul').style, {top: (AMAN.atas - 40) + 'px', opacity: Math.max(seg(t, MOMEN.kini, MOMEN.kini + .5) * (1 - seg(t, MOMEN.masjid - .3, MOMEN.masjid + .2)), seg(t, MOMEN.tanya, MOMEN.tanya + .5))});
  const [sx, sy] = proyeksi(4, H0 + 7.5, 3); L_SENG.atur(t, MOMEN.seng, MOMEN.dan - .2, sx, sy);
  const [mx, my] = proyeksi(-2, H0 + 10, 0); L_MASJID.atur(t, MOMEN.masjid + .2, MOMEN.seng - .1, mx, my);
  const c = $('#cIlus'); c.style.left = (AMAN.kiri + 10) + 'px'; c.style.top = (AMAN.bawah - 40) + 'px'; c.style.opacity = .75 * sstep(MOMEN.dan, MOMEN.dan + 1, t) * (1 - sstep(MOMEN.DUR - .9, MOMEN.DUR - .4, t)); }
''',
  "['1605', 'selayar.', 'gantarang', 'seng.', 'mungkinkah', 'islam']",
  "wIn(tl, $('#tJudul'), MOMEN.kini, {st: .1, b: 16, d: .9}); wOut(tl, $('#tJudul'), MOMEN.masjid - .3); wIn(tl, $('#tTanya'), MOMEN.tanya, {st: .1, b: 18, d: 1.1});")
