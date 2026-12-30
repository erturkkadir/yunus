"""Ortak araçlar: sadeleştirme, hece sayısı, öznitelikler, iki grubun ayrışma ölçüsü."""
import re, unicodedata
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

SAPKA = str.maketrans("âîûêôÂÎÛÊÔ", "aiueoAİUEO")
UNLU = set("aeıioöuü")
# İmzalar silinir. Yoksa makine üslubu değil, son dizedeki adı okur.
IMZA = re.compile(r"\b(yunus\w*|emre\w*|tapduk\w*|taptuk\w*|nesimi\w*|eşrefoğlu\w*|eşrefzade\w*|kaygusuz\w*|hatayi\w*|hatai\w*|"
                  r"muhyiddin\w*|muhyeddin\w*|yemini\w*|pir sultan\w*|abdal\w*|himmet\w*|virani\w*|teslim\w*|karac ?oğlan\w*|"
                  r"mustafa\w*|fuzuli\w*|dadaloğlu\w*|dadaloğlum\w*|emrah\w*|ruhsati\w*|harabi\w*|agahi\w*|hayreti\w*|necati\w*|"
                  r"zati\w*|baki\w*|nedim\w*|nabi\w*|nefi\w*|şeyhi\w*|ahmed\w*|ahmet\w*|sıdkı\w*|hüseyin\w*|miskin\w*|aşık\w*|derviş\w*|kul)\b")

# "Dil saati" sepeti: günlük Türkçeden düşmüş ya da biçimi değişmiş sözcükler. Konu sözcüğü yok.
SEPET = set("""kamu kamusu kamular kanda kandan kancaru kaçan ayrık ayruk işbu uş üş çün durur eydür eydem eyit değül degül
yavlak assı assısı sayru sayrı esrük esrik bigi dükeli issi ıssı kiçi kendözüm kendözün kendözünü gensüz kande andan anda
anun ana bular oldur dahı degme değme öküş ivedi ol şol""".split())

def temiz(s):
    s = unicodedata.normalize("NFC", s).translate(SAPKA).replace("I", "ı").replace("İ", "i").lower()
    s = re.sub(r"['’‘`]", "", s)
    return re.sub(r"\s+", " ", re.sub(r"[^a-zçğıöşü ]", " ", s)).strip()

def dizeler(satirlar):
    """İmzaları sil, tekrar eden dizeyi (nakarat) bir kez say."""
    out = []
    for s in satirlar:
        d = re.sub(r"\s+", " ", IMZA.sub(" ", temiz(s))).strip()
        if len(d.split()) >= 2 and d not in out: out.append(d)
    return out

def vezin(satirlar):
    """Ortanca hece sayısı. 7+7 ve 8+8 tek satıra yazılınca 14 ve 16 çıkar; yarım dizeye çevrilir."""
    h = [sum(c in UNLU for c in temiz(s)) for s in satirlar if len(s.split()) > 1]
    m = int(np.median(h)) if h else 0
    return {14: 7, 15: 8, 16: 8, 12: 11, 10: 11}.get(m, m)

def _ekler(ds):
    return " ".join("_" + w[-n:] for d in ds for w in d.split() for n in (2, 3) if len(w) > n)

MERCEKLER = {"harf": "harf üçlüleri ve dörtlüleri", "ek": "kelime sonları (ekler)", "sik": "en sık 150 kelime"}

def matris(T, tur):
    """T: her şiir için temiz dize listesi. Satırları birim boylu matris döndürür."""
    if tur == "harf": V, X = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 4), min_df=5, sublinear_tf=True), [" ".join(t) for t in T]
    if tur == "ek":   V, X = TfidfVectorizer(token_pattern=r"\S+", min_df=5, sublinear_tf=True), [_ekler(t) for t in T]
    if tur == "sik":  V, X = TfidfVectorizer(token_pattern=r"\S+", max_features=150, use_idf=False, sublinear_tf=True), [" ".join(t) for t in T]
    X = V.fit_transform(X).toarray(); X = X - X.mean(0)
    if tur == "sik": X = X / (X.std(0) + 1e-9)
    return X / (np.linalg.norm(X, axis=1, keepdims=True) + 1e-12)

def auc(y, s):
    """Rastgele bir '1' şiirinin rastgele bir '0' şiirinden yüksek puan alma olasılığı. 0,5 = yazı tura."""
    r = np.argsort(np.argsort(s)); n1 = y.sum(); n0 = len(y) - n1
    return (r[y == 1].sum() - n1 * (n1 - 1) / 2) / (n1 * n0)

def puanla(X, y):
    """Her şiir, KENDİSİ ÇIKARILARAK kurulan iki grup merkezine göre puanlanır (biri dışarıda)."""
    s1, s0 = X[y == 1].sum(0), X[y == 0].sum(0); G1, G0, k = X @ s1, X @ s0, (X * X).sum(1)
    n1, n0 = s1 @ s1, s0 @ s0
    a = np.where(y == 1, (G1 - k) / np.sqrt(np.maximum(n1 - 2 * G1 + k, 1e-12)), G1 / np.sqrt(n1))
    b = np.where(y == 0, (G0 - k) / np.sqrt(np.maximum(n0 - 2 * G0 + k, 1e-12)), G0 / np.sqrt(n0))
    return a - b

def ayrisma(X, y): return auc(y, puanla(X, y))

def permutasyon(X, A, B, vz, uz, rng, n=1000):
    """B grubu A'dan ne kadar ayrılıyor? Şans dağılımı: A'nın içinden, B ile aynı vezin ve benzer uzunlukta seçilen sahte gruplar."""
    a, b = np.where(A)[0], np.where(B)[0]; ii = np.r_[a, b]
    goz = ayrisma(X[ii], np.r_[np.zeros(len(a), int), np.ones(len(b), int)]); nul = []
    G = X[a] @ X[a].T; k = np.diag(G); yer = {j: t for t, j in enumerate(a)}
    for _ in range(n):
        hav, sec = set(a.tolist()), []
        for i in rng.permutation(b):
            c = [j for j in hav if vz[j] == vz[i]] or list(hav)
            c = sorted(c, key=lambda j: abs(np.log(uz[j] / uz[i])))[:max(8, len(c) // 3)]
            j = c[rng.integers(len(c))]; sec.append(j); hav.discard(j)
        y = np.zeros(len(a), int); y[[yer[j] for j in sec]] = 1
        G1, G0 = G @ y, G @ (1 - y); n1, n0 = y @ G1, (1 - y) @ G0
        p = np.where(y == 1, (G1 - k) / np.sqrt(np.maximum(n1 - 2 * G1 + k, 1e-12)), G1 / np.sqrt(n1)) - \
            np.where(y == 0, (G0 - k) / np.sqrt(np.maximum(n0 - 2 * G0 + k, 1e-12)), G0 / np.sqrt(n0))
        nul.append(auc(y, p))
    nul = np.array(nul)
    return goz, nul, (1 + (nul >= goz).sum()) / (n + 1)
