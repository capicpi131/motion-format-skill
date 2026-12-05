"""Campur ulang audio sebuah adegan ke MP4 yang sudah dirender, tanpa render ulang gambar.
Pakai: MF_PORT=9444 python3 alat/campur.py selayar-03 [selayar-04 ...]   (dijalankan dari folder proyek/)
"""
import os, pathlib, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / '.claude/skills/motion-format/scripts'))
import mf  # noqa: E402

for nama in sys.argv[1:]:
    p = mf.proyek_dari(nama)
    ff = mf.cari_ffmpeg()
    html = mf.rakit(p)
    hal = mf.Halaman(html, 80)
    try:
        dur, plan = float(hal.info['d']), hal.info.get('a')
    finally:
        hal.tutup()
    video = p / f'{p.name}.mp4'
    mix, tmp = p / '.mix.m4a', p / '.campur.mp4'
    if not mf.campur_audio(p, plan, dur, mix, ff):
        sys.exit(f'{nama}: tidak ada audio')
    subprocess.run([ff, '-y', '-loglevel', 'error', '-i', str(video), '-i', str(mix), '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart', str(tmp)], check=True)
    mix.unlink(); os.replace(tmp, video)
    print('audio baru ->', video)
