"""sonuc/ klasöründen grafikleri üretir. Renkler: lacivert zemin, amber = dış halka, camgöbeği = çekirdek."""
import json, os
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
R = json.load(open("sonuc/sonuclar.json")); os.makedirs("grafikler", exist_ok=True)
Z, M, S, G, CY, AM = "#0B1426", "#E8EDF5", "#9FB0C8", "#24344F", "#2E9FC4", "#D08A1E"
plt.rcParams.update({"figure.facecolor": Z, "axes.facecolor": Z, "savefig.facecolor": Z, "text.color": M, "axes.labelcolor": S, "xtick.color": S, "ytick.color": S,
    "axes.edgecolor": G, "axes.spines.top": False, "axes.spines.right": False, "font.size": 15, "font.family": "DejaVu Sans", "axes.grid": False})
def ac(b, a, w=12.8, h=7.2, **k):
    f, x = plt.subplots(figsize=(w, h), **k); f.subplots_adjust(left=.09, right=.95, top=.80, bottom=.13)
    f.text(.05, .93, b, fontsize=23, weight="bold"); f.text(.05, .875, a, fontsize=14.5, color=S); return f, x
vir = lambda v, n=2: f"{v:.{n}f}".replace(".", ",")
kay = lambda f, ad: (f.savefig(f"grafikler/{ad}.png", dpi=150), plt.close(f))

import csv
P = list(csv.DictReader(open("sonuc/siir_puanlari.csv", encoding="utf8"))); dis = ("dis", "asik"); n = R["sayi"]; B = R["birlesik"]; e = B["esik"]
# 1 şiir şiir puan
f, x = ac("Her nokta bir şiir", "Sağa gittikçe üslup dış halkaya benziyor. Her şiir, kendisi hesaba katılmadan puanlandı.")
rng = np.random.default_rng(4)
for y, (ad, gr, c) in enumerate([(f"Kontrol\n{n['kontrol']} şiir", ("kontrol",), M), (f"Dış halka\n{n['dis']} şiir", dis, AM), (f"Çekirdek\n{n['cekirdek']} şiir", ("cekirdek",), CY)]):
    v = np.array([float(p["puan"]) for p in P if p["grup"] in gr]); x.scatter(v, y + rng.uniform(-.27, .27, len(v)), s=70, color=c, edgecolor=Z, linewidth=1.2, zorder=3)
x.axvline(e, color=S, lw=1.2, ls=(0, (4, 4))); x.set_yticks(range(3), [f"Kontrol\n{n['kontrol']} şiir", f"Dış halka\n{n['dis']} şiir", f"Çekirdek\n{n['cekirdek']} şiir"], fontsize=14, color=M)
x.set_ylim(-.6, 2.6); x.set_xlabel("çekirdeğe yakın   ←   üslup puanı   →   dış halkaya yakın"); x.spines["left"].set_visible(False); x.tick_params(axis="y", length=0); f.subplots_adjust(left=.15); kay(f, "1_siir_siir")
# 2 şansla karşılaştırma
f, x = ac("Bu fark şans eseri mi?", "Gri: çekirdeğin içinden rastgele seçilen, vezni ve boyu denk sahte gruplar. Çizgi: gerçek dış halka.")
nul = np.array(R["sans_dagilimi"]["ek"]); o = R["test"]["ek"]["dis"]["auc"]; h = x.hist(nul, bins=30, color="#5C6F8E", edgecolor=Z, linewidth=1.5); x.axvline(o, color=AM, lw=3)
x.text(o - .008, h[0].max() * .92, f"gerçek dış halka\n{vir(o)}", ha="right", va="top", fontsize=16); x.text(nul.mean(), h[0].max() * 1.04, f"{len(nul)} sahte grup", ha="center", color=S)
x.set_xlabel("ayırma gücü (0,5 = yazı tura, 1 = kusursuz), kelime sonlarına bakarak"); x.set_yticks([]); x.spines["left"].set_visible(False); x.xaxis.set_major_formatter(lambda v, _: vir(v, 1)); kay(f, "2_sans_mi")
# 3 kontroller
f, x = ac("Dış halka tarafına düşen şiirlerin oranı", "Kontrol: sitede akademik metni olmayan ama Gölpınarlı derlemesinde bulunan şiirler.")
sat = [("Çekirdek", "cekirdek", CY), ("Çekirdeğin en meşhurları", "populer_cekirdek", CY), ("Kontrol", "kontrol", CY), ("Yalnız sitede akademik metni olan", "yalniz_site", "#5C6F8E"), ("Dış halka", "dis", AM), ("  içinden Âşık Yunus listesi", "asik", AM)][::-1]
for y, (ad, k, c) in enumerate(sat):
    a, b = B["dis_tarafta"][k]; x.barh(y, 100 * a / b, height=.52, color=c); x.text(100 * a / b + 1.2, y, f"%{100*a/b:.0f}   ({a} / {b})", va="center", fontsize=14)
x.set_yticks(range(len(sat)), [q[0] for q in sat], color=M); x.set_xlim(0, 112); x.set_xticks([]); x.spines["bottom"].set_visible(False); x.tick_params(axis="y", length=0); f.subplots_adjust(left=.32, bottom=.05); kay(f, "3_kontroller")
# 4 dil saati
D = R["dil_saati"]; f, (x, z) = plt.subplots(1, 2, figsize=(12.8, 7.2), gridspec_kw={"width_ratios": [1.75, 1]}); f.subplots_adjust(left=.08, right=.96, top=.76, bottom=.13, wspace=.28)
f.text(.05, .93, "Dil saati: eskimiş sözcükler", fontsize=23, weight="bold"); f.text(.05, .875, "Her 100 kelimede kamu, kanda, işbu, uş, durur gibi bugün kullanmadığımız sözcüklerin sayısı", fontsize=14.5, color=S)
q = D["sairler"]; x.scatter([a[0] for a in q], [a[2] for a in q], s=75, color="#8FA3C2", edgecolor=Z, linewidth=1.5, zorder=3)
for a in q:
    if a[1] in ("Eşrefoğlu Rûmî", "Kadı Burhaneddin", "Karacaoğlan", "Dadaloğlu", "Pir Sultan Abdal", "Nedîm"): x.annotate(a[1], (a[0], a[2]), xytext={"Karacaoğlan": (-30, 12), "Dadaloğlu": (-34, 10), "Pir Sultan Abdal": (-60, -16)}.get(a[1], (9, 5)), textcoords="offset points", fontsize=12)
x.set_title(f"Tarihi bilinen {len(q)} şair", loc="left", fontsize=15, color=M); x.set_xlabel("ölüm yılı (yalnız yüzyılı bilinende yüzyıl ortası)"); x.set_ylim(-.15, 6); x.yaxis.set_major_formatter(lambda v, _: vir(v, 0))
for i, (ad, k, c) in enumerate([("Çekirdek", "cekirdek", CY), ("Dış halka", "dis", AM)]):
    v, l, u = D["gruplar"][k]; z.bar(i, v, width=.5, color=c); z.plot([i, i], [l, u], color=M, lw=2); z.text(i, u + .04, vir(v), ha="center", fontsize=17)
z.set_xticks([0, 1], ["Çekirdek", "Dış halka"], color=M); z.set_xlim(-.6, 1.6); z.set_ylim(0, 1.6); z.set_yticks([]); z.spines["left"].set_visible(False); z.set_title("Yunus şiirleri (günümüz diline\naktarılmış metin, ayrı ölçek)", loc="left", fontsize=14, color=M); kay(f, "4_dil_saati")
# 5 editör tuzağı
f, x = ac("Tuzak: aynı şiir, iki editör", "Şairi aynı şiirleri iki ayrı baskıdan verince makine 'iki kişi' diyor. Ayırdığı şey editör.")
L = [("harf", "Harf dizileri"), ("ek", "Kelime sonları"), ("sik", "Sık kelimeler")]
for i, (k, ad) in enumerate(L):
    for dx, v, c in ((-.17, R["test"][k]["editor_etkisi"], "#5C6F8E"), (.17, R["test"][k]["dis"]["auc"], AM)): x.bar(i + dx, v - .5, bottom=.5, width=.31, color=c); x.text(i + dx, v + .008, vir(v), ha="center", fontsize=15)
x.bar(0, 0, color="#5C6F8E", label="Aynı şiirler, iki editör"); x.bar(0, 0, color=AM, label="Çekirdek ve dış halka"); x.set_xticks(range(3), [a[1] for a in L], color=M); x.set_ylim(.5, 1.06); x.yaxis.set_major_formatter(lambda v, _: vir(v, 1) if v <= 1 else ""); x.set_ylabel("ayırma gücü (0,5 = yazı tura)")
x.legend(frameon=False, loc="upper center", bbox_to_anchor=(.5, 1.03), ncol=2, fontsize=14); f.subplots_adjust(left=.11); kay(f, "5_editor_tuzagi")
# 6 sahte Yunus (5_sahte_yunus.py çalıştıysa)
if os.path.exists("sonuc/sahte.json"):
    Q = json.load(open("sonuc/sahte.json")); p, s = Q["puan"], Q["sinav"]["iki_baski"]; n = s["sahte_sanilan"]; VI = "#8FA3C2"
    f, x = ac("Yapay zekâ Yunus'u taklit etti. Matematik fark etti mi?", "Amber: YAPAY ZEKÂ YAZDI, Yunus'un değildir. Makine gerçeği iki ayrı baskıdan öğrendi.")
    sat = [("Hiç görmediği\nüçüncü baskı", p["viki"], n["viki"], VI), ("Sahte\n(yapay zekâ)", p["sahte"], n["sahte"], AM), ("Gerçek çekirdek\n(iki baskı)", p["site"] + p["golp"], [n["site"][0] + n["golp"][0], n["site"][1] + n["golp"][1]], CY)]
    for y, (ad, v, o, c) in enumerate(sat):
        x.scatter(v, y + rng.uniform(-.27, .27, len(v)), s=52, color=c, edgecolor=Z, linewidth=1, zorder=3); x.text(1.0, y + .36, f"sahte dedi: {o[0]} / {o[1]}", transform=x.get_yaxis_transform(), ha="right", fontsize=14)
    x.axvline(s["esik"], color=S, lw=1.2, ls=(0, (4, 4))); x.set_yticks(range(3), [a[0] for a in sat], fontsize=14, color=M); x.set_ylim(-.6, 2.6); x.spines["left"].set_visible(False); x.tick_params(axis="y", length=0)
    x.set_xlabel("gerçeğe yakın   ←   üslup puanı   →   sahteye yakın"); f.subplots_adjust(left=.18); kay(f, "6_sahte_yunus")
# 7 yüzyıl (7_yuzyil.py çalıştıysa)
if os.path.exists("sonuc/yuzyil.json"):
    U = json.load(open("sonuc/yuzyil.json"))["suzgecli"]; t = U["tahmin"]
    f, x = ac("Dil hangi yüzyıla yakın?", f"Çizgi: hata payı. Tarihi bilinen {U['sair']} şairde her beş tahminden dördü ±{U['pay80']:.0f} yıl içinde kaldı.")
    for y, (ad, k, c) in enumerate([("Dış halka", "dis", AM), ("Çekirdek", "cekirdek", CY)]):
        q = t[k]; x.plot([q["alt"], q["ust"]], [y, y], color=c, lw=9, solid_capstyle="round", alpha=.45); x.scatter([q["yil"]], [y], s=260, color=c, edgecolor=Z, linewidth=2, zorder=3)
        x.text(q["yil"], y + .17, f"{round(q['yil'], -1):.0f} dolayı", ha="center", fontsize=17); x.text(q["alt"], y - .2, f"{round(q['alt'], -1):.0f}", ha="center", color=S, fontsize=13); x.text(q["ust"], y - .2, f"{round(q['ust'], -1):.0f}", ha="center", color=S, fontsize=13)
    x.axvline(1307, color=M, lw=1.6, ls=(0, (4, 4))); x.text(1300, 1.62, "Yunus'un bilinen\ntarihi: 1307", ha="right", va="top", fontsize=14)
    x.set_yticks([0, 1], ["Dış halka", "Çekirdek"], fontsize=16, color=M); x.set_ylim(-.5, 1.65); x.set_xlim(1180, 1900); x.spines["left"].set_visible(False); x.tick_params(axis="y", length=0); x.set_xlabel("saatin gösterdiği yıl"); f.subplots_adjust(left=.13); kay(f, "7_yuzyil")
