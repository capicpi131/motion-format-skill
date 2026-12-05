"""Gabungkan adegan 1-10 jadi satu MP4: video disambung, suara (VO + efek) per adegan disambung,
lalu SATU alur musik menerus di bawahnya (mengecil otomatis saat narator bicara).
Pakai (dari folder proyek/): MF_PORT=9444 python3 alat/gabung.py
Hasil: proyek/selayar-final.mp4
"""
import pathlib, subprocess, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / '.claude/skills/motion-format/scripts'))
import mf  # noqa: E402

ADEGAN = ['selayar'] + [f'selayar-{i:02d}' for i in range(2, 11)]
MUSIK = pathlib.Path('selayar/assets/audio/musik.mp3')
VOL_MUSIK = .12
ff = mf.cari_ffmpeg()
tmp = pathlib.Path(tempfile.mkdtemp(prefix='gabung-'))

# 1) suara per adegan tanpa musik
durs, suara = [], []
for n in ADEGAN:
    p = mf.proyek_dari(n)
    hal = mf.Halaman(mf.rakit(p), "")
    try:
        d, plan = float(hal.info['d']), dict(hal.info.get('a') or {})
    finally:
        hal.tutup()
    plan['music'] = None
    out = tmp / f'{n}.m4a'
    if not mf.campur_audio(p, plan, d, out, ff):
        subprocess.run([ff, '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-t', f'{d:.3f}',
                        '-c:a', 'aac', str(out)], check=True)
    durs.append(d); suara.append(out)
    print(f'{n}: {d:.2f} dtk')
total = sum(durs)

# 2) video disambung (tanpa encode ulang)
daftar = tmp / 'video.txt'
daftar.write_text(''.join(f"file '{pathlib.Path(n, n + '.mp4').resolve()}'\n" for n in ADEGAN))
video = tmp / 'video.mp4'
subprocess.run([ff, '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(daftar), '-map', '0:v', '-c', 'copy', str(video)], check=True)

# 3) suara disambung tepat sesuai durasi tiap adegan
ins = sum([['-i', str(s)] for s in suara], [])
fc = ''.join(f'[{i}:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{d:.3f},apad=whole_dur={d:.3f},asetpts=N/SR/TB[s{i}];'
             for i, d in enumerate(durs))
fc += ''.join(f'[s{i}]' for i in range(len(durs))) + f'concat=n={len(durs)}:v=0:a=1[suara]'
suara_all = tmp / 'suara.wav'
subprocess.run([ff, '-y', '-loglevel', 'error', *ins, '-filter_complex', fc, '-map', '[suara]', '-c:a', 'pcm_s16le', str(suara_all)], check=True)

# 4) musik menerus: dari awal sampai adegan 9 selesai, lalu adegan 10 kembali ke tema pembuka (crossfade 2 dtk)
a9 = sum(durs[:-1])
fc = (f'[1:a]atrim=0:{a9 + 1:.3f},asetpts=N/SR/TB[m1];[2:a]atrim=0:{durs[-1] + 1:.3f},asetpts=N/SR/TB[m2];'
      f'[m1][m2]acrossfade=d=2:c1=tri:c2=tri,atrim=0:{total:.3f},afade=t=in:d=0.5,afade=t=out:st={total - 2.5:.3f}:d=2.4,'
      f'volume={VOL_MUSIK}[mus];'
      f'[0:a]asplit=2[s][kunci];[mus][kunci]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=500[musd];'
      f'[s][musd]amix=inputs=2:normalize=0:dropout_transition=0,atrim=0:{total:.3f}[mix]')
mix_wav = tmp / 'mix.wav'
subprocess.run([ff, '-y', '-loglevel', 'error', '-i', str(suara_all), '-i', str(MUSIK), '-i', str(MUSIK),
                '-filter_complex', fc, '-map', '[mix]', '-c:a', 'pcm_s16le', str(mix_wav)], check=True)
mix = tmp / 'mix.m4a'
subprocess.run([ff, '-y', '-loglevel', 'error', '-i', str(mix_wav), '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', '44100',
                '-c:a', 'aac', '-b:a', '192k', str(mix)], check=True)

# 5) satukan
hasil = pathlib.Path('selayar-final.mp4')
subprocess.run([ff, '-y', '-loglevel', 'error', '-i', str(video), '-i', str(mix), '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-c:a', 'copy', '-shortest', '-movflags', '+faststart', str(hasil)], check=True)
print(f'selesai -> {hasil.resolve()} · {total:.1f} dtk')
