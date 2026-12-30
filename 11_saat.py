"""Dil saatinin bağımsız sınaması (8. sahne). Çıktı: sonuc/saat.json

ortak.py'deki eski kelime listesi (SEPET) iki Yunus grubunun kelime sıklıklarına bir kez bakıldıktan sonra elle kurulmuştu: veri sızıntısı.
Burada liste kuralla çıkarılır, Yunus şiirlerine hiç bakılmaz. İki kural, toplam 13 ayar; hepsi yazılır:
  A: 1650 öncesi en az N şairde geçen, 1800 sonrası hiçbir şairde geçmeyen kelimeler (N = 3, 4, 5, 6)
  B: 1650 öncesi en az N şairde geçen, bugünkü Türkçede en sık R kelimenin dışında kalan kelimeler (N = 2, 3, 4; R = 10, 20, 50 bin)
Bugünkü Türkçe: OpenSubtitles kelime sıklıkları (hermitdave/FrequencyWords, tr_50k).
"""
import collections, json
import numpy as np
from scipy.stats import spearmanr
from ortak import *

rng = np.random.default_rng(8); K = json.load(open("kulliyat.json"))
for k in K: k["s"] = [w for d in dizeler(k["metin"]) for w in d.split()]
yil = {a: y for y, a, *_ in json.load(open("sonuc/sonuclar.json"))["dil_saati"]["sairler"]}
W = collections.defaultdict(set)
for k in K:
    if k["grup"] == "vikikaynak" and k["sair"] in yil:
        for w in k["s"]: W[w].add(k["sair"])
F = {}
for i, l in enumerate(open("ham/frekans/tr_50k.txt", encoding="utf8")): F.setdefault(temiz(l.split()[0]), i + 1)
g = np.array([k["grup"] for k in K]); C, H, Kt = g == "cekirdek", np.isin(g, ["dis", "asik"]), g == "kontrol"
sm = {a: np.array([k["sair"] == a for k in K]) for a in yil}; n = np.array([len(k["s"]) for k in K], float)
eski = lambda w, N: sum(yil[x] <= 1650 for x in W[w]) >= N

def olc(S, tekrar=5000):
    q = np.array([sum(w in S for w in k["s"]) for k in K], float); o = lambda m: float(100 * q[m].sum() / n[m].sum())
    def p(a, b):
        """Tek yönlü karıştırma sınaması: şiirler gruplara rastgele dağıtılsa a - b farkı en az bu kadar olur muydu?"""
        i = np.where(a | b)[0]; f = o(a) - o(b); s = 0
        for _ in range(tekrar): y = rng.permutation(i); s += o(y[:a.sum()]) - o(y[a.sum():]) >= f
        return (1 + s) / (tekrar + 1)
    return dict(kelime=len(S), cekirdek=o(C), dis=o(H), kontrol=o(Kt), p=p(C, H), p_kontrol_dis=p(Kt, H), saat_rho=float(spearmanr(list(yil.values()), [o(sm[a]) for a in yil])[0]))

R = dict(elle=olc(SEPET), otomatik=[])
for N in (3, 4, 5, 6): R["otomatik"].append(dict(kural="A", N=N, **olc({w for w in W if eski(w, N) and not any(yil[x] >= 1800 for x in W[w])})))
for N in (2, 3, 4):
    for r in (10000, 20000, 50000): R["otomatik"].append(dict(kural="B", N=N, R=r, **olc({w for w in W if eski(w, N) and F.get(w, 10**9) > r})))
R["ayrisan"] = sum(x["p"] <= .05 for x in R["otomatik"])
json.dump(R, open("sonuc/saat.json", "w"), ensure_ascii=False)
for x in [R["elle"]] + R["otomatik"]: print({a: round(b, 4) if isinstance(b, float) else b for a, b in x.items()})
print("farkı gören", R["ayrisan"], "/", len(R["otomatik"]))
