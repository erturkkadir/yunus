"""Kendi şairinle dene: iki şiir grubunun üslubu ayrılıyor mu?

    python3 4_kendi_metnin.py A.txt B.txt                              kendi metinlerin (hiçbir şey indirmek gerekmez)
    python3 4_kendi_metnin.py A.txt B.txt --imza "Veysel,Mahzuni"      imzaları sil (önemli, aşağıya bak)
    python3 4_kendi_metnin.py A.txt B.txt --kimin C.txt                C'deki her şiir A'ya mı benziyor, B'ye mi?
    python3 4_kendi_metnin.py --liste                                  indirilen külliyattaki şairler (önce veri_indir.sh ve 1_veri.py)
    python3 4_kendi_metnin.py --sair "Karacaoğlan" "Pir Sultan Abdal"  o külliyattan iki şair

Dosya biçimi: her dize bir satır, şiirlerin arasında tek başına --- olan bir satır. # ile başlayan satır yorumdur.

Üç uyarı:
  1. İki grubu da aynı kitaptan ya da aynı siteden al. Yoksa makine şairi değil, yayına hazırlayanı ayırır.
  2. Şairlerin adını ve mahlasını --imza ile ver. Yoksa makine üslubu değil, son dizedeki adı okur.
  3. Grup başına en az 15 şiir önerilir. "Ayrım gösterilemedi", "aynı kişi" demek değildir.
"""
import argparse, json, os, re, sys
import numpy as np
from ortak import *

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument("dosya", nargs="*", help="A.txt B.txt"); a.add_argument("--sair", nargs=2, metavar=("A", "B")); a.add_argument("--liste", action="store_true")
a.add_argument("--imza", default="", help="silinecek adlar, virgülle"); a.add_argument("--kimin", metavar="C.txt"); a = a.parse_args()

def oku(f):
    if not os.path.exists(f): sys.exit(f"Dosya bulunamadı: {f}")
    t = "\n".join(l for l in open(f, encoding="utf-8-sig").read().split("\n") if not l.lstrip().startswith("#"))
    return [p for p in ([s.strip() for s in b.split("\n") if s.strip()] for b in re.split(r"(?m)^\s*---+\s*$", t)) if len(p) >= 4]
def kulliyat():
    if not os.path.exists("kulliyat.json"): sys.exit("Önce metinleri indir: bash veri_indir.sh && python3 1_veri.py")
    s = {}
    for k in json.load(open("kulliyat.json", encoding="utf8")):
        if k["grup"] == "vikikaynak": s.setdefault(k["sair"], []).append(k["metin"])
    return s

if a.liste:
    for ad, p in sorted(kulliyat().items(), key=lambda x: -len(x[1])): print(f"{len(p):4} şiir  {ad}")
    sys.exit()
if a.sair:
    s = kulliyat(); yok = [x for x in a.sair if x not in s]
    if yok: sys.exit(f"Külliyatta yok: {', '.join(yok)}. Adları görmek için --liste")
    adlar = a.sair; A, B = (s[x] for x in adlar); a.imza += "," + ",".join(w for x in adlar for w in re.sub(r"[()]", " ", x).split())
elif len(a.dosya) == 2: adlar = [os.path.basename(f) for f in a.dosya]; A, B = map(oku, a.dosya)
else: sys.exit(__doc__)
if min(len(A), len(B)) < 5: sys.exit(f"Çok az şiir: A={len(A)}, B={len(B)}. Aralara --- koyduğundan emin ol.")

ek = [temiz(x) for x in a.imza.split(",") if temiz(x)]; EK = re.compile(r"\b(" + "|".join(re.escape(x) + r"\w*" for x in ek) + r")\b") if ek else None
def hazirla(p): return [d for d in dizeler([EK.sub(" ", temiz(s)) if EK else s for s in p])]
C = oku(a.kimin) if a.kimin else []; T, TC = [hazirla(p) for p in A + B], [hazirla(p) for p in C]; n = len(T)
if any(not t for t in T + TC): sys.exit("İmzalar silinince boş kalan şiir var. --imza listesini kısalt.")
y = np.r_[np.zeros(len(A), int), np.ones(len(B), int)]; rng = np.random.default_rng(1307); vz = np.array([vezin(p) for p in A + B])
print(f"A: {adlar[0]}, {len(A)} şiir\nB: {adlar[1]}, {len(B)} şiir\nSilinen ek imzalar: {', '.join(ek) or 'yok (şairlerin adını --imza ile ver)'}")
if min(len(A), len(B)) < 15: print("Not: 15'ten az şiir var, sonuç kaba.")
print(); sonuc, oy = 0, []
for tur, ad in MERCEKLER.items():
    X = matris(T + TC, tur); X, XC = X[:n], X[n:]; o = ayrisma(X, y); nul = []
    for _ in range(1000):                       # etiketleri yalnız aynı vezindeki şiirler arasında karıştır
        z = y.copy()
        for v in set(vz): t = np.where(vz == v)[0]; z[t] = rng.permutation(y[t])
        nul.append(ayrisma(X, z))
    p = (1 + (np.array(nul) >= o).sum()) / 1001; sonuc += p <= .05
    print(f"{ad:32} ayırma gücü {o:.2f}  (şans sınırı {np.percentile(nul, 95):.2f}, p = {p:.3f})  {'AYRILIYOR' if p <= .05 else 'ayrım gösterilemedi'}")
    if len(C): bir = lambda v: v / np.linalg.norm(v); oy.append(XC @ bir(X[y == 1].sum(0)) - XC @ bir(X[y == 0].sum(0)))
print(f"\n{sonuc} / {len(MERCEKLER)} ölçüde ayrılıyor. Ayırma gücü: 0,5 yazı tura, 1 kusursuz.")
if C and not sonuc: print("\nİki grup birbirinden ayrılmadı, bu yüzden aşağıdaki oylara anlam yükleme.")
if C:
    print(f"\n{a.kimin}: hangisine daha çok benziyor? (üç ölçünün oyu)")
    for i, p in enumerate(C): b = sum(q[i] > 0 for q in oy); print(f"  {'B' if b >= 2 else 'A'}  ({max(b, 3 - b)}/3)  {p[0][:60]}")
    print("Bu bir benzerlik oyu, kanıt değil. Bu projede tek şiirden şairi bulma doğruluğu 40 şair arasında %43'tü.")
