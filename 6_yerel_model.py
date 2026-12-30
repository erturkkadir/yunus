"""Kendi ekran kartındaki yerel modele sahte Yunus yazdırır, sonra 5_sahte_yunus.py ile sınar. Ollama gerekir (https://ollama.com).

    ollama pull gemma3:27b                       # 32 GB karta sığar; elindeki başka bir model de olur
    python3 6_yerel_model.py gemma3:27b          # 30 şiir: 15 ezberden, 15 örneğe bakarak
    python3 5_sahte_yunus.py yerel_sahte         # sonuç: sonuc/sahte_yerel_sahte.json

Başka makinedeki Ollama için: OLLAMA_HOST=http://192.168.x.x:11434
Her şiir ayrı istekle yazılır. Dosyaların başına YAPAY ZEKÂ YAZDI notu düşülür; o notu silme.
"""
import json, os, random, re, sys, urllib.request
from ortak import temiz, vezin
if len(sys.argv) < 2: sys.exit(__doc__)
MODEL, N, KL = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 30, "yerel_sahte"
HOST = os.environ.get("OLLAMA_HOST", "http://localhost:11434"); HOST = HOST if HOST.startswith("http") else "http://" + HOST
random.seed(1307); K = json.load(open("kulliyat.json")); C = [k for k in K if k["grup"] == "cekirdek"]
ornek = random.sample([k for k in C if 60 < k["kelime"] < 150], 12); gercek = {temiz(x) for k in K for f in ("metin", "cevriyazi", "golp") for x in (k.get(f) or [])}
KONU = ["ölüm", "aşk", "gönül kırmamak", "dost", "yol ve erenler", "dünyanın geçiciliği", "nefis", "derviş olmak", "gurbet", "ilim ve kendini bilmek", "birlik", "sabır", "söz söylemek", "toprak", "gözyaşı"]
OLCU = [("14 heceli dizeler (7+7)", 6), ("16 heceli dizeler (8+8)", 7), ("11 heceli dizeler (6+5)", 2)]; OLCU = [o for o, n in OLCU for _ in range(n)]

def sor(istem, tohum):
    v = json.dumps({"model": MODEL, "prompt": istem, "stream": False, "options": {"temperature": 0.9, "seed": tohum, "num_ctx": 8192}}).encode()
    q = urllib.request.Request(HOST + "/api/generate", v, {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(q, timeout=900))["response"]
def ayikla(t):
    t = re.sub(r"<think>.*?</think>", "", t, flags=re.S); l = [re.sub(r"^[\s\d.)*_#>-]+|[*_]+$", "", x).strip() for x in t.split("\n")]
    return [x for x in l if 3 <= len(x.split()) <= 14 and not x.endswith(":")]
os.makedirs(KL, exist_ok=True)
for tur in ("ezberden", "ornekle"):
    out, i, deneme = [], 0, 0
    while len(out) < N // 2 and deneme < 3 * N:
        olcu, konu = OLCU[i % len(OLCU)], KONU[(i * 7 + (tur == "ornekle")) % len(KONU)]; deneme += 1
        ist = f"Yunus Emre'nin üslubunda, konusu \"{konu}\" olan özgün bir Türkçe şiir yaz. {olcu}, 12 ile 18 dize arası, beyitler hâlinde, son beyitte Yunus mahlası olsun. Bugünkü imlayı kullan, dönemin sözcükleri ve ekleri serbest. Var olan hiçbir dizeyi kullanma. Yalnız şiiri yaz; başlık, açıklama, numara ekleme."
        if tur == "ornekle": ist = "Şu Yunus Emre şiirlerinin kelimelerini, eklerini ve söyleyişini incele:\n\n" + "\n\n".join("\n".join(k["metin"]) for k in random.sample(ornek, 4)) + "\n\n" + ist
        s = ayikla(sor(ist, 1000 * (tur == "ornekle") + deneme)); kopya = sum(temiz(x) in gercek for x in s)
        if len(s) < 8 or kopya: print(f"  atlandı: {len(s)} dize, {kopya} kopya dize"); i += deneme % 3 == 0; continue
        out.append(s[:20]); i += 1; print(f"{tur} {len(out)}/{N // 2}  istenen: {olcu}, çıkan vezin: {vezin(s)}", flush=True)
    for p in (1, 2):
        with open(f"{KL}/YZ_{tur}_{p}.txt", "w", encoding="utf8") as f:
            f.write(f"# YAPAY ZEKÂ YAZDI ({MODEL}). Bu şiirler Yunus Emre'nin DEĞİLDİR. Üslup testi için üretildi.\n" + "\n---\n".join("\n".join(s) for s in out[p - 1::2]) + "\n")
json.dump([k["id"] for k in ornek], open(f"{KL}/ornek_kimlikleri.json", "w")); print(f"Hazır. Şimdi: python3 5_sahte_yunus.py {KL}")
