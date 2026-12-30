"""4. sahnenin verisi: şairi yazılı şiirlerde sınavın şiir şiir sonucu -> sonuc/sinav.json   (kulliyat.json ister)

2_test.py'deki 1. bölümün aynısı, yalnız tek tek tahminleri de saklar. Şiir metni yazmaz, yalnız başlık."""
import collections, json
import numpy as np
from ortak import *
W = [k for k in json.load(open("kulliyat.json")) if k["grup"] == "vikikaynak"]; say = collections.Counter(k["sair"] for k in W)
sairler = sorted(a for a in say if say[a] >= 6); w = [k for k in W if k["sair"] in sairler]; ys = np.array([sairler.index(k["sair"]) for k in w]); R = {"sairler": [[a, say[a]] for a in sairler], "siir": [[k["baslik"], int(y)] for k, y in zip(w, ys)]}
D = [dizeler(k["metin"]) for k in w]
for tur in MERCEKLER:
    X = matris(D, tur); C = np.stack([X[ys == a].sum(0) for a in range(len(sairler))]); t = []
    for i in range(len(w)):
        c = C.copy(); c[ys[i]] -= X[i]; t.append(int((c @ X[i] / np.linalg.norm(c, axis=1)).argmax()))
    R[tur] = t; print(tur, "doğru", sum(np.array(t) == ys), "/", len(w))
# 2_test.py'deki "eski" listesi: halk ve tekke şairleri
R["halk"] = [sairler.index(a) for a in ("Seyyid Nesîmî", "Eşrefoğlu Rûmî", "Şah Hatâyî", "Muhyiddin Abdal", "Yeminî", "Pir Sultan Abdal", "Karacaoğlan", "Kul Himmet", "Virânî", "Teslim Abdal",
             "Kul Nesîmî", "Kul Mustafa", "Dadaloğlu", "Ruhsatî", "Harâbî", "Âgâhî", "Sıdkı Baba", "Kul Hüseyin", "Yunus Emre")]
h = np.isin(ys, R["halk"]); d = np.array(R["harf"]) == ys; print("halk ve tekke", d[h].sum(), "/", h.sum(), "| diğerleri", d[~h].sum(), "/", (~h).sum())
R["en_kalabalik"] = max(say[a] for a in sairler); json.dump(R, open("sonuc/sinav.json", "w"), ensure_ascii=False)
