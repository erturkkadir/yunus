"""Hangi yüzyılın Türkçesi? Tarihi bilinen 40 şairle kaba bir dil saati kurar, önce onlarda sınar, sonra Yunus'a tutar. -> sonuc/yuzyil.json

Sorun: Yunus şiirlerinin karşılaştırdığımız metni günümüz diline aktarılmış, öteki şairlerinki aktarılmamış.
Çözüm: sitedeki çevriyazı/aktarım çiftlerinden "eski kelime -> aktarılmış kelime" sözlüğü öğrenilir ve tarihli şairlere de uygulanır. Böylece herkes aynı süzgeçten geçer.
"""
import collections, json, re
import numpy as np
from scipy import stats
from ortak import *
rng = np.random.default_rng(1307); K = json.load(open("kulliyat.json"))
for k in K: k["d"] = dizeler(k["metin"])
def yil(t):
    y = [int(x) for x in re.findall(r"\d{4}", t)]
    return y[-1] if y else int(np.mean([100 * int(x) - 50 for x in re.findall(r"(\d+)\.", t)]))
P = collections.defaultdict(list)
for k in K:
    if k["grup"] == "vikikaynak" and k["sair"] != "Yunus Emre": P[k["sair"]].append(k)
P = {a: v for a, v in P.items() if len(v) >= 3 and yil(v[0]["yil"]) <= 1930}; A = sorted(P, key=lambda a: yil(P[a][0]["yil"])); Y = np.array([yil(P[a][0]["yil"]) for a in A], float)
G = {n: [k for k in K if k["grup"] in s] for n, s in dict(cekirdek=("cekirdek",), dis=("dis", "asik")).items()}

def sozluk(ks):
    m = collections.defaultdict(collections.Counter)
    for k in ks:
        a, b = ([temiz(s).split() for s in k[f]] for f in ("cevriyazi", "metin"))
        if len(a) == len(b):
            for u, v in zip(a, b):
                if len(u) == len(v):
                    for p, q in zip(u, v): m[p][q] += 1
    return {w: c.most_common(1)[0][0] for w, c in m.items()}
say = lambda ds: np.array([sum(w in SEPET for d in ds for w in d.split()), sum(len(d.split()) for d in ds)], float)
cev = lambda ds, h: [" ".join(h.get(w, w) for w in d.split()) for d in ds]
cift = [k for k in K if k["grup"] in ("cekirdek", "yalniz_site") and k["cevriyazi"]]; q = rng.permutation(len(cift)); h = sozluk([cift[i] for i in q[::2]]); t = [cift[i] for i in q[1::2]]
o = lambda x: float(100 * x[..., 0].sum() / x[..., 1].sum())
R = {"suzgec_sinavi": dict(cevriyazi=o(np.array([say(dizeler(k["cevriyazi"])) for k in t])), suzgecten_gecmis=o(np.array([say(cev(dizeler(k["cevriyazi"]), h)) for k in t])), gercek_aktarim=o(np.array([say(k["d"]) for k in t])))}; print(R)
H = sozluk(cift)
ham = [np.array([say(k["d"]) for k in P[a]]) for a in A]; suz = [np.array([say(cev(k["d"], H)) for k in P[a]]) for a in A]
yg = {"cekirdek_cevriyazi": np.array([say(dizeler(k["cevriyazi"])) for k in G["cekirdek"]]), **{n: np.array([say(k["d"]) for k in s]) for n, s in G.items()}}
f = lambda r: np.log(r + .3)
def kur(X, y): b = np.polyfit(f(X), y, 1); return lambda r: np.polyval(b, f(r))
for ad, V, hedef in (("ham", ham, ["cekirdek_cevriyazi"]), ("suzgecli", suz, ["cekirdek", "dis"])):
    x = np.array([o(v) for v in V]); L = np.array([kur(np.delete(x, i), np.delete(Y, i))(x[i]) for i in range(len(Y))]); e = L - Y     # biri dışarıda
    B = np.array([np.delete(Y, i).mean() for i in range(len(Y))]) - Y; pay = np.percentile(np.abs(e), 80); m = Y < 1500
    R[ad] = dict(sair=len(Y), ort_hata=float(np.abs(e).mean()), ort_hata_saatsiz=float(np.abs(B).mean()), pay80=float(pay), spearman=float(stats.spearmanr(x, Y)[0]), en_eski_sapma=float(e[m].mean()), en_eski_n=int(m.sum()), sairler=[[a, float(y), float(r), float(l)] for a, y, r, l in zip(A, Y, x, L)])
    s = kur(x, Y); R[ad]["tahmin"] = {}
    for n in hedef: c = float(s(o(yg[n]))); R[ad]["tahmin"][n] = dict(oran=o(yg[n]), yil=c, alt=float(c - pay), ust=float(c + pay))
    print(ad, {a: b for a, b in R[ad].items() if a != "sairler"})
# iki katman arasındaki yaş farkı: şairler ve Yunus şiirleri yeniden örneklenir
x0 = np.array([o(v) for v in suz])
fk = []
for _ in range(3000):
    j = rng.integers(len(Y), size=len(Y)); s = kur(x0[j], Y[j])
    c, d = (yg[n][rng.integers(len(yg[n]), size=len(yg[n]))] for n in ("cekirdek", "dis")); fk.append(s(o(d)) - s(o(c)))
R["fark"] = dict(yil=R["suzgecli"]["tahmin"]["dis"]["yil"] - R["suzgecli"]["tahmin"]["cekirdek"]["yil"], alt=float(np.percentile(fk, 10)), ust=float(np.percentile(fk, 90)), genc_olasiligi=float(np.mean(np.array(fk) > 0))); print(R["fark"])
json.dump(R, open("sonuc/yuzyil.json", "w"), ensure_ascii=False)
