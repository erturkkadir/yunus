"""Etiket vermeden: makine çekirdek ile dış halkayı kendi başına bulabiliyor mu? (10. sahne) Çıktı: sonuc/etiketsiz.json

Üç ölçü, üç kümeleme yöntemi, hepsi yazılır. ARI: 1 = gruplar aynen bulundu, 0 = rastgele.
"""
import json
import numpy as np
from sklearn.cluster import AgglomerativeClustering, KMeans, SpectralClustering
from sklearn.metrics import adjusted_rand_score
from ortak import *

Y = [k for k in json.load(open("kulliyat.json")) if k["grup"] in ("cekirdek", "dis", "asik")]; g = np.array([k["grup"] for k in Y]); H = g != "cekirdek"; D = [dizeler(k["metin"]) for k in Y]
R = []; X3 = {t: matris(D, t) for t in MERCEKLER}; X3["hepsi"] = np.hstack(list(X3.values()))
for t, X in X3.items():
    B = X @ X.T; B = np.clip((B / B.max() + 1) / 2, 0, None)
    for ad, m in (("kmeans", KMeans(2, n_init=50, random_state=0)), ("ward", AgglomerativeClustering(2)), ("spektral", SpectralClustering(2, affinity="precomputed", random_state=0))):
        k = m.fit_predict(B if ad == "spektral" else X); k = k if H[k == 1].mean() >= H[k == 0].mean() else 1 - k        # 1: dış halkanın oranca çok olduğu küme
        R.append(dict(olcu=t, yontem=ad, ari=float(adjusted_rand_score(H, k)), kume=[[int((~H & (k == j)).sum()), int((H & (k == j)).sum())] for j in (0, 1)])); print(R[-1])
S = json.load(open("sonuc/sonuclar.json"))["test"]
json.dump(dict(denemeler=R, en_iyi=max(r["ari"] for r in R), asik_dis={t: S[t]["asik_dis_arasi"] for t in S}), open("sonuc/etiketsiz.json", "w"), ensure_ascii=False)
