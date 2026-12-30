"""Sahte Yunus testinin sızıntısız hâli (9. sahne). Çıktı: sonuc/sahte_sina.json

5_sahte_yunus.py'de iki küçük sızıntı vardı: karar eşiği sınanan sahtelerin puanlarına da bakıyordu, kelime dağarcığı sınanan şiirleri de görüyordu.
Burada kelime dağarcığı, ortalamalar ve eşik yalnız eğitim şiirlerinden çıkar. Eşik: gerçek şiirlerin %10'una yanlışlıkla sahte denecek yer (%5 ve %15 de yazılır).
Bir parçanın eşiği, öteki 9 parçadaki gerçek şiirlerin dışarıda tutulmuş puanlarından alınır; sahtelere hiç bakmaz. Çekirdek 10 parçaya bölünür, sınanan parça eğitime girmez.
Ezberden yazılan sahteleri yalnız örnekle yazılanları görmüş makine değerlendirir, tersi de öyle.
"""
import collections, glob, json, os
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from ortak import *
from ortak import _ekler

K = json.load(open("kulliyat.json")); ORNEK = set(json.load(open("sahte_yunus/ornek_kimlikleri.json")))
def oku(f):
    t = "\n".join(l for l in open(f, encoding="utf8").read().split("\n") if not l.startswith("#"))
    return [p for p in ([s.strip() for s in b.split("\n") if s.strip()] for b in ("\n" + t).split("\n---")) if len(p) >= 4]
S = [(os.path.basename(f)[3:-6], p) for f in sorted(glob.glob("sahte_yunus/YZ_*.txt")) for p in oku(f)]; tur_ = np.array([a for a, _ in S]); SM = [p for _, p in S]; SD = [dizeler(p) for p in SM]
C = [k for k in K if k["grup"] == "cekirdek" and k["id"] not in ORNEK]; site = [dizeler(k["metin"]) for k in C]; golp = [dizeler(k["golp"]) for k in C]
al = lambda *g: [dizeler(k["metin"]) for k in K if k["grup"] in g]
V = [dizeler(k["metin"]) for k in K if k["grup"] == "vikikaynak" and k["sair"] == "Yunus Emre"]; Ko, Di = al("kontrol"), al("dis", "asik")
ik = lambda *T: {q for t in T for w in [" ".join(t).split()] for q in zip(w, w[1:])}; cb = [ik(a, b) for a, b in zip(site, golp)]; es = []
for v in V: b = ik(v); q = [len(b & x) / max(1, len(b)) for x in cb]; es.append(int(np.argmax(q)) if max(q) > .2 else None)     # aynı şiirin çekirdekteki hâli

class Oz:
    """ortak.matris ile aynı öznitelikler, ama yalnız eğitim şiirlerinden öğrenir."""
    def __init__(s, T, tur):
        s.tur = tur; s.v = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 4), min_df=5, sublinear_tf=True) if tur == "harf" else TfidfVectorizer(token_pattern=r"\S+", min_df=5, sublinear_tf=True) if tur == "ek" else TfidfVectorizer(token_pattern=r"\S+", max_features=150, use_idf=False, sublinear_tf=True)
        X = s.v.fit_transform(s.m(T)).toarray(); s.o = X.mean(0); s.s = (X - s.o).std(0) + 1e-9
    def m(s, T): return [_ekler(t) if s.tur == "ek" else " ".join(t) for t in T]
    def __call__(s, T):
        X = s.v.transform(s.m(T)).toarray() - s.o
        if s.tur == "sik": X = X / s.s
        return X / (np.linalg.norm(X, axis=1, keepdims=True) + 1e-12)
bir = lambda v: v / np.linalg.norm(v)
par = np.random.default_rng(9).permutation(len(C)) % 10

def makine(ci, fd, baski):
    """ci: eğitimdeki çekirdek şiirler, fd: eğitimdeki sahteler. Döndürdüğü: puan işlevi (yüksek: sahteye benziyor)."""
    L = [[site[i] for i in ci]] + ([[golp[i] for i in ci]] if baski == 2 else []); n = len(ci); P = []
    for t in MERCEKLER:
        z = Oz(sum(L, []) + fd, t); G = [z(x) for x in L]; T = sum(G); s = T.sum(0); F = z(fd); f = F.sum(0)
        pc = np.concatenate([[x @ bir(f) - x @ bir(s - T[i]) for i, x in enumerate(g)] for g in G]); o, d = pc.mean(), pc.std()
        P.append((z, bir(f) - bir(s), o, d))
    return lambda X: sum((z(X) @ w - o) / d for z, w, o, d in P) / 3

R = {}
for baski, ad in ((1, "yalniz_site"), (2, "iki_baski")):
    p = {a: np.full((len(x), 20), np.nan) for a, x in dict(site=site, golp=golp, sahte=SD, viki=V, kontrol=Ko, dis=Di).items()}; j = 0
    for t in ("ezberden", "ornekle"):
        fd = [d for d, u in zip(SD, tur_) if u != t]; sn = np.where(tur_ == t)[0]
        for k in range(10):
            h = makine(np.where(par != k)[0], fd, baski); te = np.where(par == k)[0]
            p["site"][te, j] = h([site[i] for i in te]); p["golp"][te, j] = h([golp[i] for i in te]); p["sahte"][sn, j] = h([SD[i] for i in sn]); p["kontrol"][:, j] = h(Ko); p["dis"][:, j] = h(Di)
            q = h(V)
            for i in range(len(V)):
                if es[i] is None or par[es[i]] == k: p["viki"][i, j] = q[i]
            j += 1
    # eşik: aynı sahte türüyle eğitilmiş öteki 9 parçanın dışarıda tutulmuş gerçek şiirleri
    for a in p: p[a] = np.repeat(p[a][:, :, None], 3, 2)
    E = np.zeros((20, 3))
    for j in range(20):
        ote = [q for q in range(j // 10 * 10, j // 10 * 10 + 10) if q != j]; v = np.concatenate([p[a][:, ote, 0].ravel() for a in (("site", "golp") if baski == 2 else ("site",))]); E[j] = np.percentile(v[~np.isnan(v)], [95, 90, 85])
    p = {a: x - E[None] for a, x in p.items()}
    m = {a: np.nanmean(x, 1) for a, x in p.items()}; R[ad] = {}
    for i, y in enumerate(("5", "10", "15")):
        r = {a: [int((x[:, i] > 0).sum()), len(x)] for a, x in m.items()}; r["ezberden"], r["ornekle"] = ([int((m["sahte"][tur_ == t, i] > 0).sum()), int((tur_ == t).sum())] for t in ("ezberden", "ornekle")); R[ad][y] = r
    R[ad]["auc"] = {a: float(auc(np.r_[np.ones(len(SD), int), np.zeros(len(x), int)], np.r_[m["sahte"][:, 1], x[:, 1]])) for a, x in m.items() if a != "sahte"}
    if baski == 2: R["puan"] = {a: x[:, 1].round(3).tolist() for a, x in m.items()}
# hiç sahte görmeden: yalnız çekirdeğe uzaklık (iki baskı, 10 parça)
d = {"site": np.zeros(len(C)), "sahte": np.zeros(len(SD))}
for k in range(10):
    tr, te = np.where(par != k)[0], np.where(par == k)[0]
    for t in MERCEKLER:
        T = [site[i] for i in tr] + [golp[i] for i in tr]; z = Oz(T, t); z.o = 0 if t != "sik" else z.o; X = z(T); s = X.sum(0); n = len(tr); pr = np.array([X[i] @ bir(s - X[i] - X[(i + n) % (2 * n)]) for i in range(2 * n)])
        d["site"][te] -= (z([site[i] for i in te]) @ bir(s) - pr.mean()) / pr.std() / 3; d["sahte"] -= (z(SD) @ bir(s) - pr.mean()) / pr.std() / 30
R["sahte_gormeden_auc"] = float(auc(np.r_[np.ones(len(SD), int), np.zeros(len(C), int)], np.r_[d["sahte"], d["site"]]))

# "bir" ve "ise": redif şişiriyor mu? Bir şiirde aynı dize sonu en az 3 kez geçiyorsa son iki kelime redif sayılır ve bütün dizelerinden atılır.
def redifsiz(T):
    c = collections.Counter(d.split()[-1] for d in T); r = {w for w, n in c.items() if n >= 3}; return [" ".join(d.split()[:-2]) if d.split()[-1] in r else d for d in T]
R["kelime"] = {}
rng = np.random.default_rng(1)
for w in ("bir", "ise", "kimi", "imiş"):
    R["kelime"][w] = {}
    for ad, f in (("ham", lambda T: T), ("redifsiz", redifsiz)):
        o = {}
        for a, X in (("sahte", SD), ("site", site), ("golp", golp), ("dis", Di)):
            q = np.array([[sum(u == w for d in f(T) for u in d.split()), sum(len(d.split()) for d in f(T))] for T in X], float); b = q[rng.integers(len(q), size=(2000, len(q)))].sum(1)
            o[a] = dict(bin=float(1000 * q[:, 0].sum() / q[:, 1].sum()), alt=float(np.percentile(1000 * b[:, 0] / b[:, 1], 2.5)), ust=float(np.percentile(1000 * b[:, 0] / b[:, 1], 97.5)), siir=int((q[:, 0] > 0).sum()), toplam=len(X))
        R["kelime"][w][ad] = o
json.dump(R, open("sonuc/sahte_sina.json", "w"), ensure_ascii=False)
for a in ("yalniz_site", "iki_baski"):
    for y, r in R[a].items(): print(a, y, r)
print("sahte görmeden", R["sahte_gormeden_auc"])
for w, r in R["kelime"].items():
    for a, o in r.items(): print(w, a, {x: (round(y["bin"], 1), round(y["alt"], 1), round(y["ust"], 1), f"{y['siir']}/{y['toplam']}") for x, y in o.items()})
