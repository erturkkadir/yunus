"""Sahne 2: İki Yunus sorunu (senaryoda 1:00 - 1:46, 46 saniye).

    .venv/bin/python -m manim -ql sahne_02_iki_yunus.py IkiYunus    # hızlı önizleme
    .venv/bin/python -m manim -qh sahne_02_iki_yunus.py IkiYunus    # 1080p60

Tarihler bilerek böyle: Âşık Yunus için ölüm yılı yazılmıyor. 843 (1439-40) "ileri sürülen" bir tarih,
Gölpınarlı en az 40-50 yıl sonrasını da düşünmüş. Kaynaklar SENARYO.md içinde.
"""
import numpy as np
from tema import *

YX = lambda yil: -5.8 + (yil - 1220) / (1500 - 1220) * 11.6


class IkiYunus(Scene):
    def kadar(self, t):
        kalan = t - self.renderer.time
        if kalan > 1 / 30: self.wait(kalan)
        elif kalan < -0.1: print(f"UYARI: {t}. saniyeye {-kalan:.1f} sn geç kalındı")

    def kaynak(self, t):
        return yazi(t, 19, SOLUK).to_corner(DR, buff=.35)

    def construct(self):
        # "Yunus Emre bir eserinin tarihini şiirle yazmış: Söze tarih yedi yüz yediydi. Bizim takvimle 1307."
        b = VGroup(yazi("Söze tarih yidi yüz yidiydi", 50, font=DIZE), yazi("Yunus cânı bu yolda fidiydi", 50, font=DIZE)).arrange(DOWN, buff=.35).move_to([0, 1.7, 0])
        k1 = self.kaynak("Risâletü’n-Nushiyye, 556. beyit (Günay-Horata neşri)")
        self.play(FadeIn(b[0]), run_time=.7); self.play(FadeIn(b[1]), FadeIn(k1), run_time=.7); self.kadar(5)
        eks = Line([-6.2, -1.2, 0], [6.2, -1.2, 0], color=SOLUK, stroke_width=3)
        cent = VGroup(*[VGroup(Line([YX(y), -1.3, 0], [YX(y), -1.1, 0], color=SOLUK, stroke_width=3), yazi(str(y), 24, SOLUK).move_to([YX(y), -1.65, 0])) for y in (1250, 1300, 1350, 1400, 1450, 1500)])
        n07 = Dot([YX(1307), -1.2, 0], radius=.13, color=METIN); y07 = yazi("1307", 40, kalin=True).move_to([YX(1307), -.65, 0]); h07 = yazi("hicrî 707", 24, SOLUK).next_to(y07, UP, buff=.15)
        self.play(Create(eks), FadeIn(cent), run_time=.7); self.play(FadeIn(n07, scale=2), FadeIn(y07), FadeIn(h07), run_time=.5); self.kadar(9)

        # "Genel kabule göre 1240 ile 1320 arasında yaşadı."
        self.play(FadeOut(b), FadeOut(k1), FadeOut(h07), FadeOut(y07), run_time=.4)
        bar1 = Line([YX(1240), -.75, 0], [YX(1320), -.75, 0], color=CEKIRDEK, stroke_width=22)
        ad1 = VGroup(yazi("Yunus Emre", 38, CEKIRDEK, True), yazi("yaklaşık 1240 - 1320", 26, SOLUK)).arrange(DOWN, buff=.15).next_to(bar1, UP, buff=.25)
        self.play(Create(bar1), FadeIn(ad1), run_time=.8); self.kadar(13)

        # "Yaklaşık yüz yıl sonra Bursa'da bir Yunus daha vardı: Âşık Yunus. Emir Sultan'ı öven şiirler yazdı."
        yil = np.linspace(1390, 1475, 60); op = np.clip(np.minimum((yil - 1390) / 22, (1475 - yil) / 30), 0, 1)
        bar2 = VGroup(*[Rectangle(width=YX(yil[1]) - YX(yil[0]) + .01, height=.22, stroke_width=0, fill_color=DIS, fill_opacity=float(o)).move_to([YX(y), -.75, 0]) for y, o in zip(yil, op)])
        ad2 = VGroup(yazi("Âşık Yunus", 38, DIS, True), yazi("Bursa, 15. yüzyıl", 26, SOLUK)).arrange(DOWN, buff=.15).move_to([YX(1430), ad1.get_y(), 0])
        dz = VGroup(yazi("Emir Sultan dervişleri", 30, font=DIZE), yazi("Tesbih ü senâ işleri", 30, font=DIZE)).arrange(DOWN, buff=.2).move_to([YX(1430), 2.1, 0])
        k2 = self.kaynak("Timurtaş, Yunus Emre Divanı, “Başka Yunus’lar”")
        self.play(FadeIn(bar2), FadeIn(ad2), run_time=.8); self.kadar(17); self.play(FadeIn(dz), FadeIn(k2), run_time=.6); self.kadar(21)

        # "İkisi de kendine Yunus dedi, Âşık Yunus dedi. Şiirleri birbirine karıştı."
        self.play(*[FadeOut(m) for m in (eks, cent, n07, bar1, bar2, dz, k2, ad1[1], ad2[1])], ad1[0].animate.move_to([-4, 2.3, 0]), ad2[0].animate.move_to([4, 2.3, 0]), run_time=.7)
        ort = ["Yunus", "Âşık Yunus", "Yunus Emrem"]; s = []
        for i, m in enumerate(ort):
            y = .9 - i * 1.0; s.append((yazi(f"“{m}”", 36, CEKIRDEK, font=DIZE).move_to([-4, y, 0]), yazi(f"“{m}”", 36, DIS, font=DIZE).move_to([4, y, 0])))
            self.play(FadeIn(s[-1][0]), FadeIn(s[-1][1]), run_time=.4)
        k3 = self.kaynak("İmzalar: Köprülü, Timurtaş"); self.play(FadeIn(k3), run_time=.3); self.kadar(24.6)
        tek = [yazi(f"“{m}”", 44, METIN, font=DIZE).move_to([0, .9 - i * 1.0, 0]) for i, m in enumerate(ort)]
        self.play(*[ReplacementTransform(a, t) for (a, _), t in zip(s, tek)], *[ReplacementTransform(c, t.copy()) for (_, c), t in zip(s, tek)], run_time=1.1)
        self.play(FadeIn(yazi("hangisi?", 40, SOLUK, True).move_to([0, -2.4, 0])), run_time=.4); self.kadar(28)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4)

        # "Uzmanlar ayırmaya çalıştı. Timurtaş 350 kadarını Yunus Emre'ye verdi, Tatcı 415'ini. Kalan 300 kadarını başka Yunusların sanıyor."
        S, x0 = 8.0 / 715, -4.0
        def cubuk(n, renk, bas, y): return Rectangle(width=n * S, height=.62, stroke_width=0, fill_color=renk, fill_opacity=1).move_to([x0 + bas * S, y, 0], aligned_edge=LEFT)
        bs = yazi("Kaçı Yunus Emre’nin?", 44, kalin=True).move_to([0, 2.8, 0])
        a1 = yazi("Timurtaş", 30).move_to([x0 - .3, 1.2, 0], aligned_edge=RIGHT); c1 = cubuk(350, CEKIRDEK, 0, 1.2); r1 = yazi("350 kadar", 32, kalin=True).next_to(c1, RIGHT, buff=.25)
        a2 = yazi("Tatcı", 30).move_to([x0 - .3, -.5, 0], aligned_edge=RIGHT); c2 = cubuk(415, CEKIRDEK, 0, -.5); r2 = yazi("415", 32, kalin=True).move_to(c2)
        c3 = cubuk(300, DIS, 415, -.5); r3 = yazi("300 kadar", 32, kalin=True).move_to(c3); n3 = yazi("“başka Yunuslara ait\nolduğunu sanıyoruz”", 28, DIS, font=DIZE).next_to(c3, DOWN, buff=.3)
        k4 = self.kaynak("Timurtaş, Yunus Emre Divanı (önsöz) · Tatcı 1991, aktaran TEİS")
        self.play(FadeIn(bs), FadeIn(k4), run_time=.5); self.kadar(30)
        self.play(FadeIn(a1), GrowFromEdge(c1, LEFT), run_time=.7); self.play(FadeIn(r1), run_time=.3); self.kadar(32.5)
        self.play(FadeIn(a2), GrowFromEdge(c2, LEFT), run_time=.7); self.play(FadeIn(r2), run_time=.3); self.kadar(34.5)
        self.play(GrowFromEdge(c3, LEFT), run_time=.6); self.play(FadeIn(r3), FadeIn(n3), run_time=.4); self.kadar(38)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4)

        # "İtiraz edenler de var: Bu şiirler ağızdan ağıza geçti, her söyleyen biraz değiştirmiş olabilir. Bunu aklında tut, sonunda geri gelecek."
        it = yazi("İtiraz: Belki şair değil, söyleyenler değişti.", 40, kalin=True).move_to([0, 2.2, 0]); N = 9; xs = np.linspace(-5.4, 5.4, N)
        kisi = VGroup(*[Circle(radius=.3, stroke_color=SOLUK, stroke_width=3).move_to([x, 0, 0]) for x in xs])
        bag = VGroup(*[Line([xs[i] + .36, 0, 0], [xs[i + 1] - .36, 0, 0], color=CIZGI, stroke_width=4) for i in range(N - 1)])
        alt = VGroup(yazi("ilk söyleyen", 24, SOLUK).move_to([xs[0] + .25, -.75, 0]), yazi("yüzyıllar sonra", 24, SOLUK).move_to([xs[-1] - .4, -.75, 0]))
        k5 = self.kaynak("Bu itirazın ayrıntısı: TEİS, Yunus Emre maddesi")
        renk = [interpolate_color(ManimColor(CEKIRDEK), ManimColor(DIS), i / (N - 1)) for i in range(N)]
        self.play(FadeIn(it), FadeIn(kisi), FadeIn(bag), FadeIn(alt), FadeIn(k5), run_time=.6)
        g = Dot([xs[0], 0, 0], radius=.2, color=renk[0]); self.play(FadeIn(g, scale=1.8), run_time=.3)
        for i in range(1, N):
            self.add(Dot([xs[i - 1], 0, 0], radius=.2, color=renk[i - 1])); self.bring_to_front(g)
            self.play(g.animate.move_to([xs[i], 0, 0]).set_color(renk[i]), run_time=.42)
        self.kadar(45.5); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.5)
