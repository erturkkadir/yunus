"""Editör tuzağının adil ölçümü (6. sahne). Çıktı: sonuc/tuzak.json

2_test.py sitenin tam metnini Gölpınarlı'nın yalnız eşleşen dizeleriyle karşılaştırıyordu; eksik dizeler de fark sayılabilir.
Burada iki tarafa da yalnız karşılığı bulunan dizeler verilir. Bir de aynı metin iki kez verilir: o 0,5 çıkmalı.
"""
import difflib, json
import numpy as np
from ortak import *

C = [k for k in json.load(open("kulliyat.json")) if k["grup"] == "cekirdek"]; rng = np.random.default_rng(1)

def esler(a, b):
    tb, A, B = [temiz(x) for x in b], [], []
    for x in a:
        r = [difflib.SequenceMatcher(None, temiz(x), y).ratio() for y in tb]
        if max(r) > .7: A.append(x); B.append(b[int(np.argmax(r))])
    return A, B

def olc(P, Q, tur, tekrar=100):
    """Her turda şiirlerin yarısı bir metinden, öteki yarısı öbür metinden: hiçbir şiir iki tarafta birden yok."""
    Z = matris([dizeler(x) for x in P + Q], tur); n = len(P); h = n // 2; e = []
    for _ in range(tekrar):
        q = rng.permutation(n); e.append(ayrisma(Z[np.r_[q[:h], n + q[h:]]], np.r_[np.zeros(h, int), np.ones(n - h, int)]))
    return float(np.mean(e))

S, G = map(list, zip(*[esler(k["metin"], k["golp"]) for k in C])); M = [k["metin"] for k in C]
R = dict(siir=len(C), dize_orani=sum(map(len, S)) / sum(map(len, M)), iki_yayin={t: olc(S, G, t) for t in MERCEKLER}, ayni_metin={t: olc(M, M, t) for t in MERCEKLER})
json.dump(R, open("sonuc/tuzak.json", "w"), ensure_ascii=False); print(R)
