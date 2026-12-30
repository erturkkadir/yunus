"""Sahne 8: Dil saati (senaryoda 6:33 - 7:33, 60 saniye).

    .venv/bin/python -m manim -ql sahne_08_saat.py DilSaati    # hızlı önizleme
    .venv/bin/python -m manim -qh sahne_08_saat.py DilSaati    # 1080p60

Sayılar sonuc/sonuclar.json ve sonuc/saat.json (11_saat.py) dosyalarından okunur.
self.kadar(t): sahne t. saniyeye gelene kadar bekler. Ses kaydı farklı akarsa yalnız bu sayıları değiştir.
"""
import json
import numpy as np
from tema import *

R = json.load(open("sonuc/sonuclar.json", encoding="utf8"))["dil_saati"]; Q = json.load(open("sonuc/saat.json", encoding="utf8"))
SAIR = R["sairler"]; ELLE, OTO = Q["elle"], Q["otomatik"]


class DilSaati(Scene):
    def kadar(self, t):
        kalan = t - self.renderer.time
        if kalan > 1 / 30: self.wait(kalan)
        elif kalan < -0.1: print(f"UYARI: {t}. saniyeye {-kalan:.1f} sn geç kalındı")

    def hepsini_sil(self, haric=()): self.play(*[FadeOut(m) for m in self.mobjects if m not in haric], run_time=.6)

    def construct(self):
        # "Peki dış halkanın dili daha mı genç? Diller yaşlanır. Kamu bir zamanlar "herkes" demekti. Esrik, "sarhoş"."
        bas = yazi("Dil saati", 46, kalin=True).to_corner(UL, buff=.6); self.play(FadeIn(bas), run_time=.6); self.kadar(2.8)
        cift = VGroup()
        for a, b, y in (("kamu", "herkes, bütün", .9), ("esrik", "sarhoş", -.7)):
            e = yazi(a, 54, font=DIZE).move_to([-1.3, y, 0], aligned_edge=RIGHT); o = Arrow([-.8, y, 0], [.8, y, 0], buff=0, color=SOLUK, stroke_width=4, tip_length=.22); cift.add(VGroup(e, o, yazi(b, 40, SOLUK).move_to([1.3, y, 0], aligned_edge=LEFT)))
        self.play(FadeIn(cift[0]), run_time=.7); self.kadar(6); self.play(FadeIn(cift[1]), run_time=.7); self.kadar(8.5); self.play(FadeOut(cift), run_time=.5)

        # "49 eski kelimelik bir liste yaptım. Tarihi bilinen 40 şairde saydım. Zaman ilerledikçe azalıyorlar. Elimde kaba bir saat var."
        assert len(SAIR) == 40 and ELLE["kelime"] == 49
        px = lambda t: -5.2 + (t - 1380) / 560 * 10.8; py = lambda v: -2.5 + v / 5 * 4.3
        eks = VGroup(Line([-5.3, -2.5, 0], [5.7, -2.5, 0], color=SOLUK, stroke_width=2), Line([-5.3, -2.5, 0], [-5.3, 2, 0], color=SOLUK, stroke_width=2),
                     *[yazi(str(t), 23, SOLUK).move_to([px(t), -2.8, 0]) for t in range(1400, 1901, 100)], *[yazi(str(v), 23, SOLUK).move_to([-5.6, py(v), 0]) for v in range(0, 6)])
        ey = yazi("100 kelimede eski kelime", 24, SOLUK).move_to([-5.3, 2.35, 0], aligned_edge=LEFT); ex = yazi("şairin ölüm yılı", 24, SOLUK).move_to([-5.3, -3.25, 0], aligned_edge=LEFT)
        kay = yazi("40 şair, Vikikaynak. Yalnız yüzyılı bilinenler yüzyılın ortasına kondu.", 19, SOLUK).to_corner(DR, buff=.25)
        nk = VGroup(*[Dot([px(s[0]), py(s[2]), 0], radius=.09, color=METIN) for s in SAIR])
        self.play(FadeIn(eks), FadeIn(ey), FadeIn(ex), FadeIn(kay), run_time=.7); self.kadar(11)
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * .3) for d in nk], lag_ratio=.06), run_time=3)
        b, a = np.polyfit([s[0] for s in SAIR], [np.log(s[2] + .3) for s in SAIR], 1)      # 7_yuzyil.py'deki dönüşümün aynısı
        eg = VMobject(color=DIS, stroke_width=6).set_points_smoothly([[px(t), py(max(np.exp(a + b * t) - .3, 0)), 0] for t in np.linspace(1398, 1928, 30)]).set_color(SOLUK)
        self.play(Create(eg), run_time=1.2); self.kadar(19.5); self.hepsini_sil((bas,))

        # "Saati Yunus'a tuttum. Çekirdekte yüz kelimede 1,14 eski kelime, dış halkada 0,38. Üçte biri. Demek dış halka daha genç!"
        def cubuk(cek, dis, x, olcek, gen=1.3, boy=40):
            T0 = -2.2; g = VGroup()
            for i, (v, c) in enumerate(((cek, CEKIRDEK), (dis, DIS))):
                r = Rectangle(width=gen, height=v * olcek, stroke_width=0, fill_color=c, fill_opacity=1).move_to([x + (i - .5) * gen * 1.5, T0, 0], aligned_edge=DOWN); g.add(VGroup(r, yazi(vir(v), boy, c, True).next_to(r, UP, buff=.18)))
            return g
        cb = cubuk(ELLE["cekirdek"], ELLE["dis"], -2.4, 2.8); al = VGroup(yazi("çekirdek", 27, SOLUK).next_to(cb[0][0], DOWN, buff=.2), yazi("dış halka", 27, SOLUK).next_to(cb[1][0], DOWN, buff=.2)); us = yazi("100 kelimede eski kelime", 25, SOLUK).move_to([-2.4, 2.35, 0])
        self.play(FadeIn(us), FadeIn(al), run_time=.5)
        for c in cb: self.play(GrowFromEdge(c[0], DOWN), FadeIn(c[1]), run_time=.9); self.wait(.6)
        self.kadar(25.5); pv = yazi("p = " + f"{ELLE['p']:.4f}".replace(".", ","), 30, SOLUK).move_to([3.3, -.55, 0])
        idd = yazi("Dış halka daha genç!", 42, kalin=True).move_to([3.3, .3, 0]); self.play(FadeIn(idd, scale=1.15), run_time=.5); self.play(FadeIn(pv), run_time=.3); self.kadar(29.5)

        # "Güzel sonuç. Ama bir hata yapmışım: Listeyi kurarken iki grubun kelimelerine önceden bakmıştım."
        self.play(*[m.animate.set_opacity(.25) for m in (cb, al, us, idd, pv)], run_time=.5)
        def kutu(t, renk, yer):
            m = yazi(t, 30, renk, True); return VGroup(RoundedRectangle(width=m.width + .7, height=1, corner_radius=.18, color=renk, stroke_width=4, fill_color=ZEMIN, fill_opacity=1), m).move_to(yer)
        self.play(*[FadeOut(m) for m in (cb, al, us, idd, pv)], run_time=.4)
        k1, k2, k3 = kutu("kelime listesi", METIN, [-4, .6, 0]), kutu("Yunus şiirleri", CEKIRDEK, [4, .6, 0]), kutu("sonuç", METIN, [0, -2, 0])
        o1 = Arrow(k1.get_bottom(), k3.get_left(), buff=.15, color=SOLUK, stroke_width=4, tip_length=.22); o2 = Arrow(k2.get_bottom(), k3.get_right(), buff=.15, color=SOLUK, stroke_width=4, tip_length=.22)
        self.play(FadeIn(k1), FadeIn(k2), run_time=.5); self.play(GrowArrow(o1), GrowArrow(o2), FadeIn(k3), run_time=.7); self.kadar(33.5)
        siz = CurvedArrow(k2.get_top() + UP * .1, k1.get_top() + UP * .1, angle=.9, color=KIRMIZI, stroke_width=7, tip_length=.28); ts = yazi("önceden baktım", 28, KIRMIZI, True).move_to([0, 1.35, 0])
        self.play(Create(siz), FadeIn(ts), run_time=.9); self.kadar(36.5)
        # "Cevabı görüp soruyu yazmak gibi. Bu da bir veri sızıntısı."
        vs = yazi("veri sızıntısı", 44, KIRMIZI, True).move_to([0, .2, 0]); self.play(FadeIn(vs, scale=1.2), run_time=.5); self.kadar(41); self.hepsini_sil((bas,))

        # "Baştan yaptım. Listeyi, Yunus'a hiç bakmadan, kuralla bilgisayara kurdurdum. 13 ayrı ayar denedim. 11'inde fark şanstan ayrılmadı."
        n, ay = len(OTO), Q["ayrisan"]; assert (n, ay) == (13, 2) and max(x["saat_rho"] for x in OTO) < -.65
        b2 = yazi("Yunus’a bakmadan kurulan listeler", 34, kalin=True).move_to([0, 2.3, 0]); self.play(FadeIn(b2), run_time=.5); self.kadar(45.5)
        ort = yazi("çekirdekteki oran = 1", 23, SOLUK).move_to([0, 1.7, 0]); T0, ol, g = -1.75, 2.6, VGroup()
        for i, x in enumerate([ELLE] + sorted(OTO, key=lambda x: x["p"])):
            X = -5.7 + i * .82 + (.55 if i else 0); r = x["dis"] / x["cekirdek"]; belli = x["p"] <= .05
            c = Rectangle(width=.27, height=ol, stroke_width=0, fill_color=CEKIRDEK, fill_opacity=1).move_to([X - .15, T0, 0], aligned_edge=DOWN); d = Rectangle(width=.27, height=r * ol, stroke_width=0, fill_color=DIS, fill_opacity=1).move_to([X + .15, T0, 0], aligned_edge=DOWN)
            g.add(VGroup(c, d, yazi("fark" if belli else "şans", 20, METIN if belli else SOLUK, belli).move_to([X, T0 - .3, 0])))
        t1 = yazi("ilk liste", 21, KIRMIZI, True).next_to(g[0], DOWN, buff=.15)
        self.play(FadeIn(g[0]), FadeIn(t1), FadeIn(ort), run_time=.5); self.play(LaggedStart(*[FadeIn(x, shift=UP * .2) for x in g[1:]], lag_ratio=.25), run_time=3); self.kadar(50.3)
        s = yazi(f"{n} listenin {n - ay}’inde fark şanstan ayrılmıyor", 34, kalin=True).move_to([0, -3.15, 0]); self.play(FadeIn(s), run_time=.5); self.kadar(54); self.hepsini_sil()

        # "Bu sonucu çöpe attım. Dış halka farklı, orası sağlam. Ama daha genç mi? Bilmiyorum."
        u = yazi("Farklı mı? Evet.", 50, font=DIZE).move_to([0, .6, 0]); v = yazi("Daha genç mi? Bilmiyorum.", 50, font=DIZE).move_to([0, -.6, 0])
        self.play(FadeIn(u), run_time=.6); self.kadar(57); self.play(FadeIn(v), run_time=.6); self.kadar(59.4); self.play(FadeOut(u), FadeOut(v), run_time=.6)
