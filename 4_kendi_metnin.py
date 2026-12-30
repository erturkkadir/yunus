"""İki metin dosyasını karşılaştırır: bu iki şiir grubu aynı kalemden çıkmış gibi mi?

    python3 4_kendi_metnin.py A.txt B.txt

Dosya biçimi: her dize bir satır, şiirlerin arasında tek başına --- olan bir satır.
İKİ GRUBU DA AYNI EDİTÖRÜN BASKISINDAN AL. Yoksa makine şairi değil editörü ayırır (grafikler/5_editor_tuzagi.png).
Grup başına en az 15 şiir önerilir.
"""
import sys
import numpy as np
from ortak import *

def oku(f):
    b = [[s.strip() for s in p.split("\n") if s.strip()] for p in ("\n" + open(f, encoding="utf8").read()).split("\n---")]
    return [p for p in b if len(p) >= 4]
if len(sys.argv) != 3: sys.exit(__doc__)
A, B = oku(sys.argv[1]), oku(sys.argv[2]); T = [dizeler(p) for p in A + B]
if min(len(A), len(B)) < 5: sys.exit(f"Çok az şiir: A={len(A)}, B={len(B)}. Aralara --- koyduğundan emin ol.")
if len(B) > len(A) * .6: print("Not: B grubu A'ya göre büyük; daha sağlam sonuç için büyük grubu A yap.")
y = np.r_[np.zeros(len(A), int), np.ones(len(B), int)]; rng = np.random.default_rng(1307)
vz = np.array([vezin(p) for p in A + B]); print(f"A: {len(A)} şiir, B: {len(B)} şiir\n")
for tur, ad in MERCEKLER.items():
    X = matris(T, tur); o = ayrisma(X, y); nul = []
    for _ in range(1000):                       # etiketleri yalnız aynı vezindeki şiirler arasında karıştır
        z = y.copy()
        for v in set(vz): t = np.where(vz == v)[0]; z[t] = rng.permutation(y[t])
        nul.append(ayrisma(X, z))
    p = (1 + (np.array(nul) >= o).sum()) / 1001
    print(f"{ad:32} ayırma gücü {o:.2f}  (şans sınırı {np.percentile(nul, 95):.2f}, p = {p:.3f})  {'AYRILIYOR' if p <= .05 else 'ayrım gösterilemedi'}")
e = lambda t: 100 * sum(w in SEPET for p in t for d in p for w in d.split()) / sum(len(d.split()) for p in t for d in p)
print(f"\nEskimiş sözcük, 100 kelimede: A {e(T[:len(A)]):.2f}, B {e(T[len(A):]):.2f}")
