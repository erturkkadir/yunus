"""ham/ içindeki kaynaklardan kulliyat.json kurar.

Yunus şiirleri (hepsi turkbitig.com'dan, sitenin günümüze aktarım metni; aktaranı yazmıyor):
  cekirdek   : hem sitede hem Gölpınarlı derlemesinin metninde bulunan şiirler
  yalniz_site: sitede akademik çevriyazısı var, Gölpınarlı metninde bulunamadı
  dis        : ikisinde de yok; Yunus adıyla dolaşan şiirler (Âşık Yunus listesindekiler 'asik' olarak işaretli)
Karşılaştırma: Türkçe Vikikaynak'tan başka şairler.
"""
import collections, difflib, glob, html, json, os, re
from ortak import dizeler, temiz, vezin

HAM = os.environ.get("YE_HAM", "ham")
YOL = dict(tb=f"{HAM}/turkbitig/yunus-emre", gp=f"{HAM}/golpinarli/yunus.txt", vk=f"{HAM}/vikikaynak/apps/siir/data/poems.txt")

# Vikikaynak'ın "Kişi:Bursalı Âşık Yunus" sayfasındaki başlıklardan sitede karşılığı bulunan 17 şiir (sayfa kaynak göstermiyor)
# Elle düzeltme (30 Aralık 2026, kaynaklar README'de). İlk ikisi derlemede var, ama site onları yarım dizelerle ya da çok yeni bir dille
# verdiği için dize araması bulamıyor. Son dördü derlemede yok, ama Gölpınarlı 1943 ya da Tatcı 2008 Yunus Emre'nin saymış: hiçbir gruba girmez.
ELLE = {"bir-kez-gonul-yiktin-ise": "kontrol", "sabah-mezarliga-vardim": "kontrol", "hey-benim-omrum-kusu": "tartismali",
        "askin-gonlum-yagmaladi": "tartismali", "beni-melamet-eyledi": "tartismali", "ey-bana-iyi-diyen-adimi-sofu-koyan": "tartismali"}
ASIK = """arayi-arayi-bulsam-izini bana-bu-ten-gerekmez ben-bu-yolu-bilmez-idim can-ve-gonulden-seversen canim-kurban-olsun-senin-yoluna
ey-canima-cananim hak-yaratti-alemi ne-zaman-anarsam-seni ismi-subhan-virdin-mi-var mulku-bekadan-gelmisim ah-nice-bir-uyursun
omur-bahcesinin-gulu-solmadan sen-burda-garip-mi-geldin su-benim-seyhimi su-cennetin-irmaklari suride-ve-seyda-kilan yuru-fani-dunya""".split()

def duz(s): return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()
def blok(t, sinif):
    m = re.search(rf'<p class="{sinif}">(.*?)</p>', t, re.S)
    if not m: return None
    l = [duz(x) for x in re.split(r"<br\s*/?>", m.group(1))]
    return [x for x in l if x and not x.startswith(("~", "(Günümüze"))]

site = []
for f in sorted(glob.glob(YOL["tb"] + "/*.html")):
    b = os.path.basename(f)[:-5]
    if b in ("index", "siirler") or b.endswith("-2"): continue      # -2: aynı şiirin ikinci kopyası
    t = open(f, encoding="utf8").read(); h = re.search(r"<h2>(.*?)</h2>", t, re.S)
    site.append(dict(id=b, baslik=duz(h.group(1)) if h else b, cevriyazi=blok(t, "siir"), metin=blok(t, "siirt") or blok(t, "siir")))

# Gölpınarlı metni OCR'lı; şiir şiir değil dize dize ara
gsat = [re.sub(r"^\d{1,4}\s*[.,]\s*", "", l.strip()) for l in open(YOL["gp"], encoding="utf8")]
gsat = [(l, temiz(l)) for l in gsat]; gsat = [(a, b) for a, b in gsat if 3 <= len(b.split()) <= 20]
ix = collections.defaultdict(set)
for i, (_, b) in enumerate(gsat):
    for w in set(b.split()): ix[w].add(i)
def bul(d):
    c = collections.Counter(i for w in set(d.split()) if len(ix.get(w, ())) < 400 for i in ix.get(w, ()))
    return max(((difflib.SequenceMatcher(None, d, gsat[i][1]).ratio(), i) for i, _ in c.most_common(8)), default=(0, None))

K = []
for p in site:
    r = [max(bul(temiz(a)), bul(temiz(b)) if b else (0, None)) for a, b in zip(p["metin"], (p["cevriyazi"] or []) + [""] * 999)]
    es = [x for x in r if x[0] > .70]; oran = len(es) / max(1, len(r))
    gp = oran >= .40
    if p["id"] in ELLE: grup = ELLE[p["id"]]
    else: grup = "asik" if p["id"] in ASIK else "cekirdek" if gp and p["cevriyazi"] else "kontrol" if gp else "yalniz_site" if p["cevriyazi"] else "dis"
    K.append(dict(sair="Yunus", grup=grup, golp_oran=round(oran, 2), golp=[gsat[i][0] for i in dict.fromkeys(x[1] for x in es)] if gp else None, **p))
ad, yil, cur = {}, {}, None
for l in open(YOL["vk"], encoding="utf8"):
    l = l.rstrip("\n"); q = l.split("\t")
    if l.startswith("@A"): ad[q[1]], yil[q[2]] = q[2], q[3]
    elif l.startswith("@P"): cur = dict(sair=ad[q[1]], yil=yil[ad[q[1]]], grup="vikikaynak", id=q[2], baslik=q[2], metin=[]); K.append(cur)
    elif cur and l.strip() and not l.startswith("#"): cur["metin"].append(l)
for k in K: k["vezin"], k["kelime"] = vezin(k["metin"]), sum(len(d.split()) for d in dizeler(k["metin"]))
json.dump(K, open("kulliyat.json", "w"), ensure_ascii=False)
for g in ("cekirdek", "yalniz_site", "kontrol", "dis", "asik", "tartismali", "vikikaynak"):
    s = [k for k in K if k["grup"] == g]
    print(f"{g:12} {len(s):4} şiir {sum(k['kelime'] for k in s):6} kelime  vezin {dict(sorted(collections.Counter(k['vezin'] for k in s).items()))}")
if __name__ == "__main__":
    import sys
    if "-v" in sys.argv:
        for k in K:
            if k["grup"] != "vikikaynak" and .1 < k["golp_oran"] < .6: print(k["grup"], k["golp_oran"], k["id"])
        print("asik:", [(k["id"], k["golp_oran"]) for k in K if k["grup"] == "asik"])
        print("kontrol:", [k["id"] for k in K if k["grup"] == "kontrol"])
