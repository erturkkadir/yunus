"""Sahne 4: Önce makineyi sınava sokalım (senaryoda 2:51 - 3:28, 37 saniye).

    .venv/bin/python -m manim -ql sahne_04_sinav.py Sinav    # hızlı önizleme
    .venv/bin/python -m manim -qh sahne_04_sinav.py Sinav    # 1080p60

Bütün sayılar ve iki örnek sonuc/sinav.json ile sonuc/sonuclar.json içinden okunur. Örneklerin sonucu değişirse sahne hata verir.
"""
import json
import numpy as np
from tema import *

Q = json.load(open("sonuc/sinav.json", encoding="utf8")); R = json.load(open("sonuc/sonuclar.json", encoding="utf8"))
S = [a for a, _ in Q["sairler"]]; Y = np.array([y for _, y in Q["siir"]]); D = np.array(Q["harf"]) == Y; HALK = np.isin(Y, Q["halk"])
KISA = {"Ali Ekrem Bolayır": "A. E. Bolayır", "Celâl Sahir Erozan": "Celâl Sahir", "Cenab Şahabeddin": "C. Şahabeddin", "Mehmet Emin Yurdakul": "M. E. Yurdakul", "Mehmet Âkif Ersoy": "Mehmet Âkif",
        "Orhan Veli Kanık": "Orhan Veli", "Muhibbî (Kanuni Sultan Süleyman)": "Muhibbî"}
yuz = lambda v: f"%{100 * v:.0f}"


class Sinav(Scene):
    def kadar(self, t):
        kalan = t - self.renderer.time
        if kalan > 1 / 30: self.wait(kalan)
        elif kalan < -0.1: print(f"UYARI: {t}. saniyeye {-kalan:.1f} sn geç kalındı")

    def ornek(self, baslik, dize, gercek, tahmin, bit):
        i = [b for b, _ in Q["siir"]].index(baslik); assert S[Y[i]] == gercek and S[Q["harf"][i]] == tahmin, baslik
        dogru = gercek == tahmin; renk = CEKIRDEK if dogru else KIRMIZI; hedef = self.ad[S.index(tahmin)]
        t = yazi(dize, 36, font=DIZE).move_to([0, 3.3, 0]); self.play(FadeIn(t), run_time=.5); self.wait(1.7)
        p = Dot([0, 2.85, 0], radius=.12, color=METIN); k = SurroundingRectangle(hedef, buff=.1, corner_radius=.08, color=renk, stroke_width=5)
        self.play(FadeIn(p, scale=2), run_time=.2); self.play(p.animate.move_to(hedef.get_top() + UP * .16), run_time=.8); self.play(Create(k), p.animate.set_color(renk), run_time=.35)
        ek = [k, p, t]
        if not dogru:
            k2 = SurroundingRectangle(self.ad[S.index(gercek)], buff=.1, corner_radius=.08, color=METIN, stroke_width=4); ek.append(k2)
        s = yazi(f"Makine: {tahmin}. " + ("Doğru." if dogru else f"Yanlış, {gercek}."), 32, renk, True).move_to([0, -3.4, 0]); ek.append(s)
        self.play(FadeIn(s), *([Create(ek[3])] if not dogru else []), run_time=.4); self.kadar(bit); self.play(*[FadeOut(m) for m in ek], run_time=.3)

    def construct(self):
        # "Önce makineyi sınadım. Vikikaynak'tan, şairi yazılı 343 şiir, 40 şair. Her seferinde bir şiirin imzasını gizleyip sordum: Bu kimin?"
        self.ad, kume = VGroup(), VGroup()
        for a, (s, n) in enumerate(Q["sairler"]):
            x, y = -6.05 + (a % 8) * 1.73, 2.0 - (a // 8) * 1.08
            t = yazi(KISA.get(s, s), 15, METIN).move_to([x, y, 0]); assert t.width < 1.68, (s, t.width); self.ad.add(t)
            kume.add(VGroup(*[Dot(radius=.036, color=SOLUK) for _ in range(n)]).arrange_in_grid(cols=10, buff=.05).move_to([x, y - .3, 0], aligned_edge=UP).shift(UP * .04))
        assert len(S) == 40 and len(Y) == 343 and sum(map(len, kume)) == 343
        bas = yazi("40 şair, 343 şiir", 44, kalin=True).move_to([0, 3.3, 0]); kay = yazi("Metinler ve şair adları: Türkçe Vikikaynak", 19, SOLUK).to_corner(DR, buff=.3)
        self.play(FadeIn(bas), run_time=.5); self.play(LaggedStart(*[FadeIn(VGroup(t, k)) for t, k in zip(self.ad, kume)], lag_ratio=.05), FadeIn(kay), run_time=2.2); self.kadar(7.6)
        self.play(FadeOut(bas), FadeOut(kay), run_time=.3)

        # "Tahammül mülkünü yıktın, Hülâgû Han mısın kâfir. Nedîm dedi. Doğru."
        self.ornek("Tahammül Mülkünü Yıktın Hülâgû Han mısın Kâfir", "Tahammül mülkünü yıktın Hülâgû Han mısın kâfir", "Nedîm", "Nedîm", 13.3)
        # "Kalktı göç eyledi Avşar illeri. Karacaoğlan dedi. Yanlış, Dadaloğlu."
        self.ornek("Kalktı Göç Eyledi Avşar İlleri", "Kalktı göç eyledi Avşar illeri", "Dadaloğlu", "Karacaoğlan", 19)

        # "Toplamda yüzde 43 tutturdu. Hep en kalabalık şairi söylesen yüzde 6 tutardı."
        nk = VGroup(*[d for k in kume for d in k])
        self.play(FadeOut(self.ad), *[d.animate.set_color(CEKIRDEK if o else SANS).set_opacity(1 if o else .45) for d, o in zip(nk, D)], run_time=.8); self.play(FadeOut(nk), run_time=.4)
        B, x0 = 9.0, -2.7
        def satir(ad, v, renk, y):
            return VGroup(yazi(ad, 27).move_to([x0 - .3, y, 0], aligned_edge=RIGHT), Rectangle(width=v * B, height=.6, stroke_width=0, fill_color=renk, fill_opacity=1).move_to([x0, y, 0], aligned_edge=LEFT), yazi(yuz(v), 38, renk if renk != SANS else SOLUK, True).move_to([x0 + v * B + .7, y, 0]))
        b2 = yazi("Tek şiire bakıp şairini bulma", 40, kalin=True).move_to([0, 3.0, 0]); st = [satir("40 şair, hepsi", D.mean(), CEKIRDEK, 1.5), satir("hep en kalabalık şair", Q["en_kalabalik"] / len(Y), SANS, .5), satir("halk ve tekke şairleri", D[HALK].mean(), DIS, -.9)]
        for u in st: u[0].scale(min(1, 4.0 / u[0].width)).move_to([x0 - .3, u[0].get_y(), 0], aligned_edge=RIGHT)
        ac = lambda u: self.play(FadeIn(u[0]), GrowFromEdge(u[1], LEFT), FadeIn(u[2]), run_time=.8)
        nt = yazi("en iyi ölçü: harf dizileri", 21, SOLUK).to_corner(DR, buff=.35)
        self.play(FadeIn(b2), FadeIn(nt), run_time=.3); ac(st[0]); self.kadar(22.7); ac(st[1]); self.kadar(25)
        # "Yunus'un dünyasında, halk ve tekke şairlerinde, yüzde 28'e iniyor. Birbirlerine benziyorlar."
        ac(st[2]); self.play(FadeIn(yazi("Yunus Emre de bu grupta", 25, DIS).move_to([x0, -1.55, 0], aligned_edge=LEFT)), run_time=.4); self.kadar(30)

        # "Demek ki tek bir şiire bakıp "bu Yunus'undur" diyemem. Ama şiirleri gruplar hâlinde karşılaştırabilirim."
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4); h = R["dogrulama"]["harf"]
        tek = VGroup(Dot(radius=.16, color=METIN), yazi("Tek şiir: “Bu Yunus’undur” diyemem.", 38)).arrange(RIGHT, buff=.5)
        gr = VGroup(VGroup(*[Dot(radius=.1, color=CEKIRDEK) for _ in range(12)]).arrange_in_grid(3, 4, buff=.08), VGroup(*[Dot(radius=.1, color=DIS) for _ in range(12)]).arrange_in_grid(3, 4, buff=.08), yazi("Grup: Karşılaştırabilirim.", 38, kalin=True)).arrange(RIGHT, buff=.45)
        tek.move_to([0, 1.5, 0]); gr.move_to([0, -.4, 0]); self.play(FadeIn(tek), run_time=.5); self.kadar(33)
        dip = yazi(f"19 halk ve tekke şairi, ikişerli gruplar: {yuz(h['ikili_yakalama'])} ayırdı, yanlış alarm {yuz(h['yanlis_alarm'])}", 22, SOLUK).move_to([0, -2.4, 0])
        self.play(tek.animate.set_opacity(.4), FadeIn(gr), run_time=.6); self.play(FadeIn(dip), run_time=.4); self.kadar(36.5); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.5)
