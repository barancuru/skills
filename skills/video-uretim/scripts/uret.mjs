// kullanım / usage: node uret.mjs <bölüm klasörü> [--taslak] [--kare=SN,SN,...]
// sahne.html: window.HAZIR ve window.ciz(t) tanımlar; ciz yalnız t'ye bağlıdır (Date.now, Math.random, CSS animasyonu yok).
// klip/NN.mp4 varsa NN numaralı sahnenin görüntüsünün yerine geçer (harici ya da stok klip).
import { createRequire } from 'node:module';
import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { existsSync, mkdirSync, readFileSync, writeFileSync, rmSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { pathToFileURL } from 'node:url';

const playwrightMod = process.env.PLAYWRIGHT_PATH
  ? createRequire(resolve(process.env.PLAYWRIGHT_PATH, 'package.json'))('playwright')
  : await import('playwright');
const { chromium } = playwrightMod;

const kok = resolve(process.argv[2] ?? ''), taslak = process.argv.includes('--taslak');
const kareler = process.argv.find(a => a.startsWith('--kare='))?.slice(7).split(',').map(Number);
if (!existsSync(join(kok, 'sahne.html'))) throw new Error('sahne.html yok: ' + kok);

const FPS = 24;
const ISCI = Math.max(1, Number(process.env.VIDEO_WORKERS || 4));
const olcek = taslak ? 0.5 : 1, G = 1920, Y = 1080;
const zaman = JSON.parse(readFileSync(join(kok, 'zaman.json'), 'utf8'));

const ff = (args, giris) => {
  const p = spawn('ffmpeg', ['-y', '-v', 'error', ...args], { stdio: [giris ? 'pipe' : 'ignore', 'inherit', 'inherit'] });
  const bitti = new Promise((r, x) => p.on('close', k => k ? x(new Error('ffmpeg ' + k)) : r()));
  bitti.catch(() => {});
  return { p, bitti };
};

const launchOpts = process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {};
const t0 = Date.now(), tarayici = await chromium.launch(launchOpts);

async function sayfaAc() {
  const s = await tarayici.newPage({ viewport: { width: G * olcek, height: Y * olcek } });
  s.on('pageerror', e => { console.error('sayfa hatası:', e.message); process.exit(1); });
  await s.addInitScript(z => { window.ZAMAN = z; }, zaman);
  await s.goto(pathToFileURL(join(kok, 'sahne.html')).href);
  await s.evaluate(() => Promise.all([document.fonts.ready, window.HAZIR]));
  return s;
}

const cek = (s, t) => s.evaluate(t => window.ciz(t), t).then(() => s.screenshot({ type: 'jpeg', quality: 93 }));

try {
  if (kareler) {
    mkdirSync(join(kok, 'kare'), { recursive: true });
    const s = await sayfaAc();
    for (const t of kareler) writeFileSync(join(kok, 'kare', `${t.toFixed(2)}.jpg`), await cek(s, t));
  } else {
    const gecici = join(kok, 'gecici'); mkdirSync(gecici, { recursive: true });
    const n = Math.round(zaman.sure * FPS), parca = [];
    await Promise.all(Array.from({ length: ISCI }, async (_, i) => {
      const s = await sayfaAc(), a = Math.floor(n * i / ISCI), b = Math.floor(n * (i + 1) / ISCI);
      const yol = join(gecici, `${i}.mp4`); parca[i] = yol;
      const { p, bitti } = ff(['-f', 'image2pipe', '-c:v', 'mjpeg', '-r', FPS, '-i', '-', '-vf', 'scale=out_range=tv:out_color_matrix=bt709,format=yuv420p',
        '-c:v', 'libx264', '-threads', '2', '-preset', 'veryfast', '-crf', '17', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', yol], true);
      for (let k = a; k < b; k++) if (!p.stdin.write(await cek(s, k / FPS))) await Promise.race([once(p.stdin, 'drain'), bitti]);
      p.stdin.end(); await bitti;
    }));
    writeFileSync(join(gecici, 'liste.txt'), parca.map(p => `file '${p}'`).join('\n'));
    const klip = zaman.sahneler.filter(s => existsSync(join(kok, 'klip', s.id + '.mp4')));
    const W = G * olcek, H = Y * olcek; let son = '0:v', f = '';
    klip.forEach((s, i) => {
      f += `[${i + 2}:v]fps=${FPS},scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},setsar=1,tpad=stop_mode=clone:stop_duration=${s.sure},trim=duration=${s.sure},setpts=PTS-STARTPTS+${s.bas}/TB[k${i}];`
        + `[${son}][k${i}]overlay=eof_action=pass:enable='gte(t,${s.bas})*lt(t,${s.bas + s.sure})'[v${i}];`; son = `v${i}`;
    });
    const cikti = join(kok, taslak ? 'taslak.mp4' : 'bolum.mp4');
    await ff(['-f', 'concat', '-safe', '0', '-i', join(gecici, 'liste.txt'), '-i', join(kok, 'anlatim.wav'), ...klip.flatMap(s => ['-i', join(kok, 'klip', s.id + '.mp4')]),
      ...(klip.length ? ['-filter_complex', f.slice(0, -1), '-map', `[${son}]`, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p'] : ['-map', '0:v', '-c:v', 'copy']),
      '-map', '1:a', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11,volume=3.2dB,alimiter=limit=0.84:level=false', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', cikti]).bitti;
    rmSync(gecici, { recursive: true });
    console.log(`${cikti}: ${n} kare, ${((Date.now() - t0) / 1000).toFixed(0)} sn, klip: ${klip.map(s => s.id).join(',') || 'yok'}`);
  }
} finally { await tarayici.close(); }
