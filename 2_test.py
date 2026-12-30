"""Bütün testler. Çıktı: sonuc/sonuclar.json ve sonuc/siir_puanlari.csv"""
import collections, csv, itertools, json, os, re, sys
import numpy as np
from scipy import stats
from ortak import *

N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
rng = np.random.default_rng(1307)
K = json.load(open("kulliyat.json")); os.makedirs("sonuc", exist_ok=True); R = {}
for k in K: k["d"] = dizeler(k["metin"])
W = [k for k in K if k["grup"] == "vikikaynak"]; Y = [k for k in K if k["grup"] != "vikikaynak"]
yaz = lambda *a: print(*a, flush=True)

# ---------- 1. DOĞRULAMA: şairi bilinen şiirler ----------
s = np.array([k["sair"] for k in W]); say = collections.Counter(s); sairler = sorted(a for a in say if say[a] >= 6)
m = np.isin(s, sairler); w = [k for k, t in zip(W, m) if t]; ys = np.array([sairler.index(k["sair"]) for k in w]); R["dogrulama"] = {"sair": len(sairler), "siir": len(w)}
eski = [a for a in ("Seyyid Nesîmî", "Eşrefoğlu Rûmî", "Şah Hatâyî", "Muhyiddin Abdal", "Yeminî", "Pir Sultan Abdal", "Karacaoğlan", "Kul Himmet",
        "Virânî", "Teslim Abdal", "Kul Nesîmî", "Kul Mustafa", "Dadaloğlu", "Ruhsatî", "Harâbî", "Âgâhî", "Sıdkı Baba", "Kul Hüseyin", "Yunus Emre")]
for tur in MERCEKLER:
    X = matris([k["d"] for k in w], tur); C = np.stack([X[ys == a].sum(0) for a in range(len(sairler))]); dog = []
    for i in range(len(w)):
        c = C.copy(); c[ys[i]] -= X[i]; dog.append((c @ X[i] / np.linalg.norm(c, axis=1)).argmax() == ys[i])
    # iki farklı şairi ayırabiliyor mu (güç) / aynı şairi ikiye bölünce yanlış alarm veriyor mu
    gu, al, A = [], [], []
    def p_deg(XX, y, n=199):
        o = ayrisma(XX, y); return o, (1 + sum(ayrisma(XX, rng.permutation(y)) >= o for _ in range(n))) / (n + 1)
    for a, b in itertools.combinations([sairler.index(e) for e in eski], 2):
        t = (ys == a) | (ys == b); o, p = p_deg(X[t], (ys[t] == a).astype(int)); A.append(o); gu.append(p <= .05)
    for a in range(len(sairler)):
        t = np.where(ys == a)[0]
        if len(t) >= 8:
            for _ in range(6):
                y = np.zeros(len(t), int); y[rng.permutation(len(t))[:len(t) // 2]] = 1; al.append(p_deg(X[t], y)[1] <= .05)
    R["dogrulama"][tur] = dict(tek_siir_dogru=float(np.mean(dog)), sans=float(max(say[a] for a in sairler) / len(w)), ikili_auc=float(np.mean(A)), ikili_yakalama=float(np.mean(gu)), yanlis_alarm=float(np.mean(al)), ikili=len(A))
    yaz("1", tur, R["dogrulama"][tur])

# ---------- 2. YUNUS: çekirdek ve dış halka ----------
g = np.array([k["grup"] for k in Y]); vz = np.array([k["vezin"] for k in Y]); uz = np.array([k["kelime"] for k in Y], float)
C, D, As, Ko, YS = g == "cekirdek", (g == "dis") | (g == "asik"), g == "asik", g == "kontrol", g == "yalniz_site"
VK = [temiz(t) for t in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "populer_basliklar.txt"), encoding="utf8").read().split("|")]
import difflib
def populer(k):
    l = [k["id"].replace("-", " ")] + [temiz(x) for x in k["metin"][:4] + (k["cevriyazi"] or [])[:4]]
    return max(difflib.SequenceMatcher(None, t, x[:len(t) + 3]).ratio() for t in VK for x in l) > .85
Po = C & np.array([populer(k) for k in Y]); R["sayi"] = {n: int(x.sum()) for n, x in dict(cekirdek=C, dis=D, asik=As, kontrol=Ko, yalniz_site=YS, populer_cekirdek=Po).items()}
R["test"] = {}; topla = np.zeros(len(Y)); NUL = {}
for tur in MERCEKLER:
    X = matris([k["d"] for k in Y], tur); r = {}
    for ad, a, b, n in [("dis", C, D, N), ("asik", C, As, N // 2), ("asik_haric_dis", C, g == "dis", N // 2), ("kontrol", C, Ko, N // 2), ("yalniz_site", C, YS, N // 2),
                        ("populer_cekirdek", C & ~Po, Po, N // 2), ("asik_dis_arasi", g == "dis", As, N // 2), ("populer_dis_arasi", D, Po, N // 2), ("kontrol_dis_arasi", D, Ko, N // 2)]:
        o, nul, p = permutasyon(X, a, b, vz, uz, rng, n); r[ad] = dict(auc=float(o), sans95=float(np.percentile(nul, 95)), p=float(p))
        if ad == "dis": NUL[tur] = nul.round(4).tolist()
    # aynı şiirin iki editördeki hâli: şairi AYNI, editörü FARKLI
    cc = [k for k in Y if k["golp"] and C[Y.index(k)]]; T = [k["d"] for k in cc] + [dizeler(k["golp"]) for k in cc]; Z = matris(T, tur); n = len(cc); e = []
    for _ in range(30):
        q = rng.permutation(n); e.append(ayrisma(Z[np.r_[q[:n // 2], n + q[n // 2:]]], np.r_[np.zeros(n // 2, int), np.ones(n - n // 2, int)]))
    r["editor_etkisi"] = float(np.mean(e))
    s1, s0 = X[D].sum(0), X[C].sum(0)
    p = np.array([X[i] @ (s1 - D[i] * X[i]) / np.linalg.norm(s1 - D[i] * X[i]) - X[i] @ (s0 - C[i] * X[i]) / np.linalg.norm(s0 - C[i] * X[i]) for i in range(len(Y))])
    p = (p - p[C].mean()) / p[C].std(); topla += p / 3; r["puan"] = p.round(3).tolist(); R["test"][tur] = r
    yaz("2", tur, {a: (round(b["auc"], 2), round(b["sans95"], 2), round(b["p"], 3)) if isinstance(b, dict) else round(b, 2) for a, b in r.items() if a != "puan"})
esik = (np.median(topla[C]) + np.median(topla[D])) / 2
R["birlesik"] = dict(auc=float(auc(D[C | D].astype(int), topla[C | D])), esik=float(esik), dis_tarafta={n: [int((topla[x] > esik).sum()), int(x.sum())] for n, x in dict(cekirdek=C, populer_cekirdek=Po, kontrol=Ko, yalniz_site=YS, dis=D, asik=As).items()})
yaz("2 birlesik", R["birlesik"])
with open("sonuc/siir_puanlari.csv", "w", newline="", encoding="utf8") as f:
    q = csv.writer(f); q.writerow(["siir", "grup", "vezin", "kelime", "puan", "hangi_yana_yakin"])
    for i in np.argsort(topla): q.writerow([Y[i]["baslik"], g[i], vz[i], int(uz[i]), round(topla[i], 2), "dis" if topla[i] > esik else "cekirdek"])

# ---------- 3. DİL SAATİ ----------
def oran(ks, B=4000, S=SEPET):
    q = np.array([[sum(x in S for d in k["d"] for x in d.split()), k["kelime"]] for k in ks], float); b = q[rng.integers(len(q), size=(B, len(q)))].sum(1)
    return [float(100 * q[:, 0].sum() / q[:, 1].sum())] + [float(x) for x in np.percentile(100 * b[:, 0] / b[:, 1], [2.5, 97.5])]
def yil(t):
    y = [int(x) for x in re.findall(r"\d{4}", t)]
    if y: return y[-1]
    y = [int(x) for x in re.findall(r"(\d+)\.", t)]; return int(np.mean([100 * a - 50 for a in y]))   # yalnız yüzyıl biliniyorsa ortası
sec = [a for a in say if say[a] >= 3 and yil(next(k["yil"] for k in W if k["sair"] == a)) <= 1930 and a != "Yunus Emre"]
saat = sorted((yil(next(k["yil"] for k in W if k["sair"] == a)), a, *oran([k for k in W if k["sair"] == a])) for a in sec); sp = stats.spearmanr([x[0] for x in saat], [x[2] for x in saat])
R["dil_saati"] = dict(sairler=saat, spearman=float(sp[0]), p=float(sp[1]), gruplar={n: oran([Y[i] for i in np.where(x)[0]]) for n, x in dict(cekirdek=C, populer_cekirdek=Po, kontrol=Ko, yalniz_site=YS, dis=D, asik=As).items()})
O = np.array([sum(x in SEPET for d in k["d"] for x in d.split()) for k in Y], float); fark = lambda m: O[C & ~m].sum() / uz[C & ~m].sum() - O[m].sum() / uz[m].sum()
i = np.where(C | D)[0]; f0 = O[C].sum() / uz[C].sum() - O[D].sum() / uz[D].sum(); say2 = 0
for _ in range(5000):
    q = rng.permutation(i)[:D.sum()]; h = np.setdiff1d(i, q); say2 += O[h].sum() / uz[h].sum() - O[q].sum() / uz[q].sum() >= f0
R["dil_saati"]["cekirdek_dis_p"] = (1 + say2) / 5001
# hiçbir sözcük tek başına sonucu taşıyor mu: her seferinde birini çıkar
R["dil_saati"]["birer_cikar_en_kucuk_kat"] = min(oran([Y[j] for j in np.where(C)[0]], 10, SEPET - {x})[0] / max(oran([Y[j] for j in np.where(D)[0]], 10, SEPET - {x})[0], 1e-9) for x in SEPET)
yaz("3", {a: b for a, b in R["dil_saati"].items() if a != "sairler"})

# ---------- 4. İMZA ----------
imza = lambda k: any(re.search(r"\başık yunus", temiz(x)) for x in k["metin"] + (k["cevriyazi"] or []))
im = np.array([imza(k) for k in Y]); t = [[int((im & D).sum()), int((~im & D).sum())], [int((im & C).sum()), int((~im & C).sum())]]
R["imza_asik_yunus"] = dict(dis=t[0], cekirdek=t[1], yalniz_site=[int((im & YS).sum()), int((~im & YS).sum())], fisher_p=float(stats.fisher_exact(t)[1])); yaz("4", R["imza_asik_yunus"])

# ---------- 5. ETİKETSİZ: makine grupları kendi başına bulabiliyor mu ----------
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
i = np.where(C | D)[0]; R["etiketsiz_ari"] = {tur: float(adjusted_rand_score(D[i], KMeans(2, n_init=10, random_state=0).fit_predict(matris([Y[j]["d"] for j in i], tur)))) for tur in MERCEKLER}; yaz("5", R["etiketsiz_ari"])
R["sans_dagilimi"] = NUL
json.dump(R, open("sonuc/sonuclar.json", "w"), ensure_ascii=False)
