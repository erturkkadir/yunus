"""7. sahnenin iki kontrolü, ikiz şiirler çıkarılmış hâliyle. Çıktı: sonuc/kontrol.json

İkiz: ortak dört harflik dizileri çok (benzerlik > .5) ya da dizelerinin üçte birinden fazlası ortak iki şiir.
Kontrol şiirinin çekirdekte ikizi varsa makine onu kolayca çekirdeğe koyar. Dış halkadaki ikizlere de aynı süzgeç uygulanır.
"""
import difflib, json
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from ortak import *

Y = [k for k in json.load(open("kulliyat.json")) if k["grup"] != "vikikaynak"]; D = [dizeler(k["metin"]) for k in Y]
S = json.load(open("sonuc/sonuclar.json")); esik = S["birlesik"]["esik"]; g = np.array([k["grup"] for k in Y])
C, H, K = g == "cekirdek", np.isin(g, ["dis", "asik"]), g == "kontrol"; L = [set(d) for d in D]
B = TfidfVectorizer(analyzer="char_wb", ngram_range=(4, 4)).fit_transform([" ".join(d) for d in D]); B = (B @ B.T).toarray()
ikiz = np.array([[i != j and (B[i, j] > .5 or len(L[i] & L[j]) / max(1, min(len(L[i]), len(L[j]))) > .3) for j in range(len(Y))] for i in range(len(Y))])

def puan(c, d):
    """2_test.py'deki birleşik puan: her şiir kendisi çıkarılarak iki merkeze göre puanlanır, üç ölçünün ortalaması."""
    top = np.zeros(len(Y))
    for t in MERCEKLER:
        X = matris(D, t); s1, s0 = X[d].sum(0), X[c].sum(0); b = lambda v: v / np.linalg.norm(v)
        p = np.array([X[i] @ b(s1 - d[i] * X[i]) - X[i] @ b(s0 - c[i] * X[i]) for i in range(len(Y))]); top += (p - p[c].mean()) / p[c].std() / 3
    return top, (np.median(top[c]) + np.median(top[d])) / 2

p, e = puan(C, H); assert abs(e - esik) < .02, (e, esik)
Kt = K & ~ikiz[:, C].any(1)                    # çekirdekte ikizi olmayan kontroller
# sıkı sınama: ikizi olan her şiirin eşlerinden yalnız ilki kalsın, merkezler de onlarla kurulsun
tek = np.array([not ikiz[i, :i][(C | H | K)[:i]].any() for i in range(len(Y))]); p2, e2 = puan(C & tek, H & tek)
# bilinen şiirler: başlığı Vikikaynak'ın Yunus Emre sayfasındakilere benzeyenler (2_test.py ile aynı kural)
VK = [temiz(t) for t in open("populer_basliklar.txt", encoding="utf8").read().split("|")]
def bilinen(k):
    l = [k["id"].replace("-", " ")] + [temiz(x) for x in k["metin"][:4] + (k["cevriyazi"] or [])[:4]]
    return max(difflib.SequenceMatcher(None, t, x[:len(t) + 3]).ratio() for t in VK for x in l) > .85
Po = C & np.array([bilinen(k) for k in Y]); assert Po.sum() == S["sayi"]["populer_cekirdek"]
eski = np.array([bool(k["cevriyazi"]) for k in Y])
R = dict(bilinen=[float(v) for v in p[Po]], cekirdek_kalani=[float(v) for v in p[C & ~Po]], dis=[float(v) for v in p[H]], eski_yazimi_olan=dict(cekirdek=int((C & eski).sum()), dis=int((H & eski).sum()), kontrol=int((K & eski).sum())),
         kontrol=dict(hepsi=[int((p[K] <= e).sum()), int(K.sum())], ikizsiz=[int((p[Kt] <= e).sum()), int(Kt.sum())], cikan=[Y[i]["baslik"] for i in np.where(K & ~Kt)[0]],
                      siirler=[[Y[i]["baslik"], float(p[i]), bool(Kt[i])] for i in np.where(K)[0]]),
         esik=float(e), ikizli_dis=int(ikiz[np.ix_(H, H)].any(1).sum()), ikizli_cekirdek=int(ikiz[np.ix_(C, C)].any(1).sum()), dis_cekirdek_ikizi=int(ikiz[np.ix_(H, C)].any(1).sum()),
         siki=dict(auc=float(auc(H[(C | H) & tek].astype(int), p2[(C | H) & tek])), dis=[int((p2[H & tek] > e2).sum()), int((H & tek).sum())], kontrol=[int((p2[Kt] <= e2).sum()), int(Kt.sum())]))
json.dump(R, open("sonuc/kontrol.json", "w"), ensure_ascii=False); print(R['kontrol']['hepsi'], R['kontrol']['ikizsiz'], R['siki'], R['eski_yazimi_olan'], len(R['bilinen']))
