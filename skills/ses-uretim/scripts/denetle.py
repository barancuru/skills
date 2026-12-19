"""denetle.py <bölüm>: seslendir + Whisper ile dinle + bozuk repliği farklı süreyle yeniden üret, temizlenene dek.
Sonuç ses/denetim.json. Ağa çıkmaz. Her replik için en iyi deneme seçilir; temizlenemeyen replik varsa çıkış kodu 1.
"""
import difflib, json, os, re, subprocess, sys

os.environ["HF_HUB_OFFLINE"] = "1"
DENEME = 10  # seslendir.py DENEMELER uzunluğu


def sade(m):
    m = m.replace("İ", "i").replace("I", "ı").lower().replace("km²", "kilometrekare").replace("km2", "kilometrekare")
    return re.sub(r"[^a-zçğıöşüâîû]", "", m).translate(str.maketrans("âîû", "aiu"))


def puan(hedef, duyulan):
    """(temiz mi, hata oranı). Tek harf farkı Whisper'ın yazımıdır; 2+ harflik fazlalık ya da eksik, takılma ya da yutmadır."""
    a, b = sade(hedef), sade(duyulan)
    f = [(i2 - i1, j2 - j1) for o, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, False).get_opcodes() if o != "equal"]
    return all(abs(x - y) < 2 and max(x, y) < 3 for x, y in f) and sum(max(x) for x in f) <= max(1, .08 * len(a)), sum(max(x) for x in f) / len(a)


def kadin_orani(yol):
    """Sesli çerçevelerin 200 Hz üstünde kalan oranı. Yön vektörü kullanan replik yarı yolda tını kayması yaşayabiliyor."""
    import numpy as np
    from faster_whisper.audio import decode_audio
    w, n, g = decode_audio(yol, sampling_rate=16000), 640, []
    for i in range(0, len(w) - 2 * n, n):
        c = w[i:i + 2 * n]
        if np.sqrt((c ** 2).mean()) < .02: continue
        o = np.array([(c[:-k] * c[k:]).sum() / np.sqrt((c[:-k] ** 2).sum() * (c[k:] ** 2).sum() + 1e-9) for k in range(40, 230)])
        if o.max() > .6: g.append(16000 / (np.flatnonzero(o > .9 * o.max())[0] + 40))
    return float(np.mean(np.array(g) > 200)) if g else 1.0


def sina():
    assert puan("Sivas'a gitmemiz gerekiyor.", "Sivasa gitmemiz gerekiyor")[0] and puan("Samsun'u anlamak", "Sansun'u anlamak")[0]
    for h, d in [
        ("Herkese merhaba", "Herkese de merhaba"),
        ("orta kesiminde bir büyükşehir", "orta ata kesiminde bir büyük şehir"),
        ("Komşuları Sinop, Çorum, Amasya", "Komşuları içiyorum. Amasya"),
        ("Tokat ve Ordu", "Tokat, Tata ve Ordu"),
        ("Plakası elli beş", "Plakası eli lebeş"),
    ]:
        assert not puan(h, d)[0], d


def main(kok):
    from faster_whisper import WhisperModel
    data_dir = os.environ.get("SES_DATA_DIR", os.path.expanduser("~/.local/share/ses"))
    model_path = os.environ.get("SES_WHISPER_MODEL", os.path.join(data_dir, "modeller", "faster-whisper-medium"))
    threads = int(os.environ.get("SES_WHISPER_THREADS", "4"))
    w = WhisperModel(model_path, device="cpu", compute_type="int8", cpu_threads=threads)
    rakam = [i for t, i in w.hf_tokenizer.get_vocab().items() if re.search(r"\d", t) and not t.startswith("<")]
    dy, oy = f"{kok}/ses/deneme.json", f"{kok}/ses/denetim.json"
    oku = lambda y: json.load(open(y, encoding="utf-8")) if os.path.exists(y) else {}
    yaz = lambda y, v: json.dump(v, open(y, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sonuc = oku(oy)
    while True:
        subprocess.run([os.path.join(os.path.dirname(os.path.abspath(__file__)), "seslendir.sh"), kok], check=True)
        deneme, bozuk, degisti = oku(dy), [], False
        for r in (r for s in json.load(open(f"{kok}/zaman.json", encoding="utf-8"))["sahneler"] for r in s["replik"]):
            d = r["dosya"]
            if d not in sonuc:
                p, _ = w.transcribe(f"{kok}/ses/{d}", language="tr", beam_size=5, temperature=0, condition_on_previous_text=False, suppress_tokens=[-1, *rakam])
                m = " ".join(x.text.strip() for x in p)
                sonuc[d] = [*puan(r["okunus"], m), m]
                if isinstance(r["tohum"], str) and (k := kadin_orani(f"{kok}/ses/{d}")) > .25:
                    sonuc[d] = [False, sonuc[d][1] + k, f"{m} (tını kayması %{100 * k:.0f})"]
                yaz(oy, sonuc)
                print("temiz " if sonuc[d][0] else "BOZUK ", d, f"{sonuc[d][1]:.2f}", m, flush=True)
            if sonuc[d][0]: continue
            ad, n = d[:-4].rsplit("-", 1)
            hepsi = {i: sonuc[f"{ad}-{i}.wav"] for i in range(DENEME) if f"{ad}-{i}.wav" in sonuc}
            if len(hepsi) < DENEME:
                deneme[ad] = next(i for i in range(DENEME) if i not in hepsi)
                degisti = True
            else:
                iyi = min(hepsi, key=lambda i: hepsi[i][1])
                bozuk.append((r["okunus"], hepsi[iyi][2]))
                if iyi != int(n):
                    deneme[ad] = iyi
                    degisti = True
        yaz(dy, deneme)
        if not degisti:
            break
    for h, m in bozuk:
        print("TEMİZLENEMEDİ:", h, "->", m)
    sys.exit(bool(bozuk))


if __name__ == "__main__":
    sina()
    if len(sys.argv) > 1:
        main(os.path.abspath(sys.argv[1]))
