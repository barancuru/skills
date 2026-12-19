"""bolum.json -> ses/*.wav, anlatim.wav, zaman.json, altyazi.srt  (ses-uretim:1 kapsayıcısında, ağsız çalışır)

bolum.json: {"sahneler": [{"id": "01", "replik": [{"metin": "...", "tohum": 9, "okunus": "..."}], "bosluk": 0.4, "sure": 5, "muzik": true}]}
replik "ara": sonraki replikten önceki boşluk (sn). ses/deneme.json: denetle.py'nin bozuk bulduğu repliğin deneme sırası.
Sahne süresi = max(sure, repliklerin toplamı + bosluk). Süreyi her zaman gerçek ses belirler.
"""
import hashlib, json, os, sys, time
import numpy as np, soundfile as sf, torch

SR, ARA = 48000, 0.25
torch.set_num_threads(int(os.environ.get("SES_THREADS", "4")))


def ezgi(sure):
    """7/8 ritimde özgün, hesaplanmış jenerik ezgisi (Karplus-Strong tel sesi). Telif yok."""
    rng = np.random.default_rng(55)
    sekizlik, cikti = 0.145, np.zeros(int((sure + 2) * SR))
    def tel(f, g, boy=0.9):
        n = int(SR / f); tampon = rng.uniform(-1, 1, n); out = np.empty(int(boy * SR))
        for i in range(0, len(out), n):
            p = out[i:i + n]; p[:] = tampon[:len(p)]
            tampon = 0.4975 * (tampon + np.roll(tampon, 1))
        return g * out
    def vur(f, g):
        t = np.arange(int(0.22 * SR)) / SR
        return g * np.sin(2 * np.pi * (f * t + 6 * (1 - np.exp(-t * 30)) / 3)) * np.exp(-t * 18)
    dizi = [0, 2, 3, 5, 3, 2, 0, 3, 5, 7, 8, 7, 5, 3, 7, 5, 3, 2, 3, 2, 0]
    i = 0
    while i * sekizlik < sure - 0.9:
        for ses in [tel(293.66 * 2 ** (dizi[i % len(dizi)] / 12), 0.30)] + (
            [vur(62, 0.8), tel(146.83, 0.22)] if i % 7 in (0, 2, 4) else [vur(180, 0.10)]):
            a = int(i * sekizlik * SR); cikti[a:a + len(ses)] += ses
        i += 1
    for k in (0, 7, 12):
        ses = tel(293.66 * 2 ** (k / 12), 0.28, 1.2); a = int(i * sekizlik * SR); cikti[a:a + len(ses)] += ses
    cikti = cikti[:int(sure * SR)]; cikti[:int(.12 * SR)] *= np.linspace(.3, 1, int(.12 * SR)); f = int(0.3 * SR); cikti[-f:] *= np.linspace(1, 0, f)
    return cikti / np.abs(cikti).max() * 0.28  # konuşmanın önüne geçmesin


# Gürültüye çökme sezgisi. İnsan sesi 70-400 Hz arasında periyodiktir, gürültü değildir. Eşiklerin neden
# tam bu değerler olduğuna dair ölçüm kaydı yok; değiştirirsen örneklerle sına. Sonuç yalnız uyarı basar, asıl denetim denetle.py'deki Whisper karşılaştırmasıdır.
SESSIZLIK_RMS = .01      # altındaki çerçeve sessiz sayılır, orana katılmaz
PERIYODIK_ESIK = .45     # özilinti tepesi / toplam enerji: üstü "sesli çerçeve"
EN_AZ_SESLI_ORAN = .2    # sesli çerçeve oranı bunun altındaysa ses çökmüş sayılır


def sesli(dalga):
    """Modelin gürültüye çöktüğünü yakalar: 40 ms çerçevelerde 70-400 Hz özilinti tepesi."""
    boy = int(.04 * SR)
    cerceve = dalga[:len(dalga) // boy * boy].reshape(-1, boy)
    cerceve = cerceve[np.sqrt((cerceve ** 2).mean(1)) > SESSIZLIK_RMS]
    if not len(cerceve):
        return False
    ozilinti = np.fft.irfft(np.abs(np.fft.rfft(cerceve, 2 * boy)) ** 2)[:, :boy]
    tepe = ozilinti[:, SR // 400:SR // 70].max(1) / ozilinti[:, 0]
    return bool((tepe > PERIYODIK_ESIK).mean() >= EN_AZ_SESLI_ORAN)


# n. deneme: (harf/sn, yön vektörü dozu, tohum farkı). Süre modelin kendi tahmininden değil harf
# sayısından gelir: tahmin çoğu cümlede uzundu ve model boşluğu sözcük tekrarıyla dolduruyordu. Sıradaki
# deneme, öncekini denetle.py bozuk bulursa kullanılır. Doz: .12 altı sesi değiştirmiyor, .3 üstü bozuyor; 0 = örnekten sürdürme.
DENEMELER = [(16, .20, 0), (18, .22, 0), (14.5, .20, 0), (17, .25, 0), (16.6, .20, 1), (15.3, .25, 2), (17.5, .22, 3), (13.5, .22, 4), (18, 0, 0), (15.5, 0, 0)]


def uret(tts, metin, tohum, n):
    """Tek parça sentez. Sayısal tohum sesi başlangıç gürültüsünden üretir; string ad /sesler/<ad>.npy yön vektörü ekler."""
    from freyatts.pipeline import normalize
    hiz, doz, ek = DENEMELER[n]; yon = P = 0; on = ""
    if isinstance(tohum, str):
        if doz: yon = doz * torch.from_numpy(np.load(f"/sesler/{tohum}.npy"))
        else: ornek = torch.from_numpy(np.load(f"/sesler/{tohum}-ornek.npy")); P = ornek.shape[1]; on = open(f"/sesler/{tohum}-ornek.txt", encoding="utf-8").read().strip() + " "
        tohum = 9 + ek
    ids = tts._ids(normalize(metin)); L = ids.shape[1]; T = max(tts.t_floor, L + 4, round(25 * (L / hiz + .3))) + P; ids = tts._ids(on + normalize(metin)) if P else ids
    with torch.no_grad():
        ctx, m = tts.model.text_encode(ids), torch.ones_like(ids, dtype=torch.bool)
        x0 = torch.randn(1, T, tts.model.feat, generator=torch.Generator().manual_seed(tohum)) + yon; x = x0.clone()
        for i in range(32):
            if P: x[:, :P] = (1 - i / 32) * x0[:, :P] + i / 32 * ornek
            x = x + tts.model(x, torch.full((1,), i / 32), ctx, None, m) / 32
        if P: x[:, :P] = ornek
        return tts.vae.decode(x.transpose(1, 2).float()).squeeze().float().numpy()[P * 1920:]


def esitle(w):
    """Konuşmacılar arası düzey farkını giderir: sesli çerçevelerin RMS'i -20 dBFS."""
    n = int(.04 * SR); r = np.sqrt((w[:len(w) // n * n].reshape(-1, n) ** 2).mean(1)); r = r[r > r.max() * .1]
    w = w * 0.1 / np.sqrt((r ** 2).mean()); t = np.abs(w).max()
    return w * min(1, .89 / t)


def kirp(w):
    s = np.flatnonzero(np.abs(w) > 0.01)
    return w if not len(s) else w[max(0, s[0] - 1200):s[-1] + 3600]


def srt(t):
    ms = round(t * 1000); return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"


def main(kok):
    with open(f"{kok}/bolum.json", encoding="utf-8") as f:
        bolum = json.load(f)
    os.makedirs(f"{kok}/ses", exist_ok=True)
    dy = f"{kok}/ses/deneme.json"
    deneme = json.load(open(dy, encoding="utf-8")) if os.path.exists(dy) else {}
    tts = None; parca, zaman, alt = [], [], []; t = 0.0; uretim = uretilen = 0.0
    for s in bolum["sahneler"]:
        bas, rs, kanal = t, [], []
        imlec = s.get("giris", 0.15)
        ara = ARA
        for r in s.get("replik", []):
            metin, tohum = r.get("okunus", r["metin"]).replace("!", "."), r.get("tohum", 9)  # sözlükte ünlem yok
            if len(metin.split()) > 11: sys.exit(f"sahne {s['id']}: 11 kelimeden uzun, repliği böl: {metin}")
            ad = f"{s['id']}-{hashlib.sha1(f'{metin}|{tohum}'.encode()).hexdigest()[:10]}"; kacinci = deneme.get(ad, 0)
            yol = f"{kok}/ses/{ad}-{kacinci}.wav"
            if not os.path.exists(yol):
                if tts is None:
                    from freyatts.pipeline import FreyaTTS, normalize
                    tts = FreyaTTS.from_pretrained("/model", device="cpu")
                bilinmeyen = {c for c in normalize(metin) if c not in tts.char_to_id}
                if bilinmeyen: sys.exit(f"sahne {s['id']}: modelin okuyamadığı karakter {bilinmeyen}; 'okunus' yaz")
                a = time.time(); w = esitle(kirp(uret(tts, metin, tohum, kacinci))); uretim += time.time() - a; uretilen += len(w) / SR
                if not sesli(w): print(f"uyarı, sahne {s['id']}: ses gürültüye çökmüş olabilir: {metin}")
                sf.write(yol, w, SR)
            w, sr = sf.read(yol); assert sr == SR
            rs.append({"metin": r["metin"], "bas": round(bas + imlec, 3), "sure": round(len(w) / SR, 3), "dosya": os.path.basename(yol), "okunus": metin, "tohum": tohum})
            alt.append((bas + imlec, bas + imlec + len(w) / SR, r["metin"])); kanal.append((imlec, w)); ara = r.get("ara", ARA); imlec += len(w) / SR + ara
        sure = max(s.get("sure", 0), imlec - ara + s.get("bosluk", 0.4) if rs else 0)
        sure = round(sure * 24) / 24  # sahne sınırı kareye otursun
        tampon = np.zeros(round(sure * SR))
        if s.get("muzik"): tampon += ezgi(sure)[:len(tampon)]
        for a, w in kanal:
            a = int(a * SR); tampon[a:a + len(w)] += w[:len(tampon) - a]
        parca.append(tampon); zaman.append({"id": s["id"], "bas": round(bas, 4), "sure": round(sure, 4), "replik": rs}); t += sure
    sf.write(f"{kok}/anlatim.wav", np.concatenate(parca).clip(-1, 1), SR)
    with open(f"{kok}/zaman.json", "w", encoding="utf-8") as f:
        json.dump({"sure": round(t, 4), "sahneler": zaman}, f, ensure_ascii=False, indent=1)
    with open(f"{kok}/altyazi.srt", "w", encoding="utf-8") as f:
        f.write("".join(f"{i}\n{srt(a)} --> {srt(b)}\n{m}\n\n" for i, (a, b, m) in enumerate(alt, 1)))
    print(f"toplam {t:.1f} sn; yeni ses {uretilen:.1f} sn, üretim {uretim:.1f} sn" + (f", RTF {uretim/uretilen:.2f}" if uretilen else ""))


if __name__ == "__main__":
    main(sys.argv[1])
