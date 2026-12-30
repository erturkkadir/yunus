"""Yapay zekânın Yunus tarzında yazdığı şiirleri matematik yakalayabiliyor mu?

    python3 5_sahte_yunus.py                    # sahte_yunus/YZ_*.txt dosyalarını sınar
    python3 5_sahte_yunus.py yerel_sahte        # başka klasördeki sahteleri sınar (bkz. 6_yerel_model.py)

Sahte dosya biçimi: # ile başlayan satır yorumdur, şiirler tek başına --- satırıyla ayrılır.
"""
import collections, difflib, glob, json, os, sys
import numpy as np
from ortak import *

KL = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "sahte_yunus")
CIK = "sonuc/sahte.json" if len(sys.argv) < 2 else f"sonuc/sahte_{os.path.basename(KL.rstrip('/'))}.json"
rng = np.random.default_rng(1307); K = json.load(open("kulliyat.json"))
def oku(f):
    t = "\n".join(l for l in open(f, encoding="utf8").read().split("\n") if not l.startswith("#"))
    return [p for p in ([s.strip() for s in b.split("\n") if s.strip()] for b in ("\n" + t).split("\n---")) if len(p) >= 4]
S = [dict(grup="sahte", parti=os.path.basename(f)[:-4], metin=p, golp=None) for f in sorted(glob.glob(KL + "/YZ_*.txt")) for p in oku(f)]
if len(S) < 10: sys.exit("En az 10 sahte şiir gerekiyor.")
o = os.path.join(KL, "ornek_kimlikleri.json"); ORNEK = set(json.load(open(o))) if os.path.exists(o) else set()   # modele örnek diye verilen gerçek şiirler sınava girmez
Y = [k for k in K if k["grup"] in ("cekirdek", "kontrol", "dis", "asik") and k["id"] not in ORNEK] + S
for k in Y: k["d"] = dizeler(k["metin"]); k["vezin"] = vezin(k["metin"]); k["kelime"] = sum(len(d.split()) for d in k["d"])
g = np.array([k["grup"] for k in Y]); C, F, D, Ko = g == "cekirdek", g == "sahte", (g == "dis") | (g == "asik"), g == "kontrol"
vz = np.array([k["vezin"] for k in Y]); uz = np.array([k["kelime"] for k in Y], float); parti = np.array([k.get("parti", "") for k in Y]); turu = np.array([p.rsplit("_", 1)[0] for p in parti])
R = dict(sahte=int(F.sum()), cekirdek=int(C.sum()), partiler=dict(collections.Counter(parti[F])), vezin={n: {int(a): int(b) for a, b in sorted(collections.Counter(vz[m]).items())} for n, m in (("cekirdek", C), ("sahte", F))},
         kelime={"cekirdek": float(uz[C].mean()), "sahte": float(uz[F].mean())})

# 0. Kopya denetimi: dört kelimelik dizi ya da çok benzeyen dize
gercek = [temiz(x) for k in K for f in ("metin", "cevriyazi", "golp") for x in (k.get(f) or [])]; dort = {tuple(w[i:i + 4]) for d in gercek for w in [d.split()] for i in range(len(w) - 3)}
ix = collections.defaultdict(set)
for i, d in enumerate(gercek):
    for w in set(d.split()): ix[w].add(i)
kop = []; ds = [(k["parti"], temiz(x)) for k in S for x in k["metin"]]
for p, d in ds:
    c = collections.Counter(i for w in dict.fromkeys(d.split()) if len(ix.get(w, ())) < 600 for i in ix.get(w, ())); b = max(((difflib.SequenceMatcher(None, d, gercek[i]).ratio(), gercek[i]) for i, _ in c.most_common(10)), default=(0, ""))
    w = d.split(); q = any(tuple(w[i:i + 4]) in dort for i in range(len(w) - 3))
    if b[0] > .80 or q: kop.append((p, d, b[1], round(b[0], 2), q))
R["kopya"] = dict(dize=len(ds), dort_kelime=sum(k[4] for k in kop), cok_benzer=sum(k[3] > .80 for k in kop), ornekler=kop[:12]); print("0 kopya", {a: b for a, b in R["kopya"].items() if a != "ornekler"})

# 1. Çekirdek ile sahteler ayrılıyor mu? (tek baskı, şansla karşılaştırma)
R["mercek"] = {}; XX = {tur: matris([k["d"] for k in Y], tur) for tur in MERCEKLER}
for tur, X in XX.items():
    R["mercek"][tur] = r = {}
    for ad, b, n in [("sahte", F, 1000)] + [(str(t), turu == t, 500) for t in sorted(set(turu[F]))]:
        s, nul, p = permutasyon(X, C, b, vz, uz, rng, n); r[ad] = dict(auc=float(s), sans95=float(np.percentile(nul, 95)), p=float(p))
    print("1", tur, {a: (round(b["auc"], 2), round(b["sans95"], 2), round(b["p"], 3)) for a, b in r.items()})

# 2. Asıl sınav: şiir şiir. Sahteyi, yalnız ÖTEKİ türden sahteleri görmüş makine değerlendirir. Gerçek şiir, kendisi çıkarılarak değerlendirilir.
#    Makine gerçeği üç ayrı biçimde öğrenir: yalnız site baskısı, yalnız Gölpınarlı baskısı, ikisi birden. Vikikaynak hiç görmediği üçüncü baskıdır.
et = turu if len(set(turu[F])) > 1 else parti; ts = sorted(set(et[F])); fi, ci = np.where(F)[0], np.where(C)[0]
if len(ts) < 2: et = np.array([str(i % 2) if F[i] else "" for i in range(len(Y))]); ts = ["0", "1"]
V = [k for k in K if k["grup"] == "vikikaynak" and k["sair"] == "Yunus Emre"]
ik = lambda *l: {q for x in l for w in [" ".join(dizeler(x or [])).split()] for q in zip(w, w[1:])}
cb = [ik(Y[i]["metin"], Y[i]["golp"]) for i in ci]; es = []
for v in V: b = ik(v["metin"]); q = [len(b & x) / max(1, len(b)) for x in cb]; es.append(int(np.argmax(q)) if max(q) > .2 else None)   # aynı şiir eğitimdeyse onu da çıkar
bir = lambda v: v / np.linalg.norm(v); n = len(ci); ad = ("site", "golp", "sahte", "viki", "kontrol", "dis"); R["sinav"] = {}
gr = [[Y[i]["d"] for i in ci], [dizeler(Y[i]["golp"]) for i in ci], [Y[i]["d"] for i in fi], [dizeler(v["metin"]) for v in V], [Y[i]["d"] for i in np.where(Ko)[0]], [Y[i]["d"] for i in np.where(D)[0]]]
for eg in ("site", "golp", "iki_baski"):
    top = {a: 0. for a in ad}; A = {}
    for tur in MERCEKLER:
        P = dict(zip(ad, np.split(matris(sum(gr, []), tur), np.cumsum([len(x) for x in gr])[:-1])))
        T = {"site": P["site"], "golp": P["golp"], "iki_baski": P["site"] + P["golp"]}[eg]; s = T.sum(0); f = {t: P["sahte"][et[fi] != t].sum(0) for t in ts}; fo = np.mean([bir(x) for x in f.values()], 0)
        pu = lambda x, i=None: x @ fo - x @ bir(s - (T[i] if i is not None else 0))
        q = {a: np.array([pu(x, i if a in ("site", "golp") else es[i] if a == "viki" else None) for i, x in enumerate(P[a])]) for a in ad if a != "sahte"}
        q["sahte"] = np.array([x @ bir(f[et[j]]) - x @ bir(s) for j, x in zip(fi, P["sahte"])]); ref = np.r_[q["site"], q["golp"]] if eg == "iki_baski" else q[eg]
        for a in ad: top[a] = top[a] + (q[a] - ref.mean()) / ref.std() / 3
    ref = np.r_[top["site"], top["golp"]] if eg == "iki_baski" else top[eg]; e = (np.median(ref) + np.median(top["sahte"])) / 2
    R["sinav"][eg] = dict(esik=float(e), auc={a: float(auc(np.r_[np.ones(len(fi), int), np.zeros(len(top[a]), int)], np.r_[top["sahte"], top[a]])) for a in ad if a != "sahte"}, sahte_sanilan={a: [int((top[a] > e).sum()), len(top[a])] for a in ad},
                          tur={str(t): [int((top["sahte"][turu[fi] == t] > e).sum()), int((turu == t).sum())] for t in sorted(set(turu[F]))})
    print("2", eg, R["sinav"][eg])
R["puan"] = {a: [round(float(x), 3) for x in top[a]] for a in ad}

e = lambda m: 100 * sum(w in SEPET for i in np.where(m)[0] for d in Y[i]["d"] for w in d.split()) / uz[m].sum()
R["eski_sozcuk"] = dict(cekirdek=float(e(C)), sahte=float(e(F)), dis=float(e(D)), **{t: float(e(turu == t)) for t in sorted(set(turu[F]))}); print(R["eski_sozcuk"], R["vezin"], R["kelime"])
# Makineyi ele veren kelimeler: sahtede, gerçek şiirlerin HER İKİ baskısına göre de fazla ya da az olanlar (1000 kelimede)
sayim = lambda T: collections.Counter(w for x in T for d in x for w in d.split()); wf, w1, w2 = sayim(gr[2]), sayim(gr[0]), sayim(gr[1]); nf, n1, n2 = (sum(x.values()) for x in (wf, w1, w2))
z = lambda w, y, m: (np.log((wf[w] + .5) / nf) - np.log((y[w] + .5) / m)) / np.sqrt(1 / (wf[w] + .5) + 1 / (y[w] + .5))
zz = {w: (min if z(w, w1, n1) > 0 else max)(z(w, w1, n1), z(w, w2, n2)) if z(w, w1, n1) * z(w, w2, n2) > 0 else 0 for w in sorted(set(wf) | set(w1))}; s = sorted(zz, key=zz.get); u = lambda w: (w, round(1000 * wf[w] / nf, 1), round(1000 * w1[w] / n1, 1), round(1000 * w2[w] / n2, 1))
R["ele_veren"] = {"fazla": [u(w) for w in s[::-1][:15]], "az": [u(w) for w in s[:15]]}; print(R["ele_veren"])
os.makedirs("sonuc", exist_ok=True); json.dump(R, open(CIK, "w"), ensure_ascii=False); print("->", CIK)
