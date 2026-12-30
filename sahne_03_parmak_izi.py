"""Sahne 3: Kelimelerin parmak izi (senaryoda 1:46 - 2:51, 65 saniye).

    .venv/bin/python -m manim -ql sahne_03_parmak_izi.py ParmakIzi    # hızlı önizleme
    .venv/bin/python -m manim -qh sahne_03_parmak_izi.py ParmakIzi    # 1080p60

Sayılar gerçek: 40 şairde "aşk/ışk" 36, "gönül/gönl" 34 şairde geçiyor. Çubuklar "Aşk Erine" (62 kelime) ile
"Miskinlikte Buldular" (104 kelime) şiirlerinin sayımı, imza ve nakarat silindikten sonra. Oklar temsilî, ekranda da yazıyor.
"""
import numpy as np
from tema import *


class ParmakIzi(Scene):
    def kadar(self, t):
        kalan = t - self.renderer.time
        if kalan > 1 / 30: self.wait(kalan)
        elif kalan < -0.1: print(f"UYARI: {t}. saniyeye {-kalan:.1f} sn geç kalındı")

    def dize(self, kelimeler, boy, y):
        """Kelime kelime yazar; hepsi ortak taban çizgisinde durur."""
        tam = yazi(" ".join(kelimeler), boy, font=DIZE).move_to([0, y, 0]); g, i = [], 0
        for k in kelimeler:
            n = len(k); g.append(VGroup(*tam[i:i + n])); i += n     # Text boşlukları saymaz
        assert i == len(tam), (i, len(tam)); return g

    def construct(self):
        # "Bir insanı yazısından nasıl tanırsın? Büyük kelimelerden değil."
        A = self.dize("Aşk erine dünyada, ne ipekli ne palas,".split(), 47, 1.9); B = self.dize("Zira ki gönül onun, tutmaz kibir ile pas.".split(), 47, .9)
        hep = VGroup(*A, *B); nt = VGroup(yazi("Günümüz diline aktarılmış metin. Gölpınarlı’daki hâli:", 20, SOLUK), yazi("Aşk erine dünyâda ne harir ü ne palas / Zira kim gönlü onun kibr ile tutmadı pas", 20, SOLUK, font=DIZE)).arrange(DOWN, buff=.13).move_to([0, -3.35, 0])
        self.play(FadeIn(hep), FadeIn(nt), run_time=.8); self.kadar(4.6)

        # "Aşk, gönül neredeyse herkeste var."
        ask, gon = A[0], B[2]
        self.play(ask.animate.set_color(KIRMIZI), gon.animate.set_color(KIRMIZI), run_time=.4)
        n1 = yazi("“aşk”: 40 şairin 36’sında", 34, SOLUK).move_to([0, -1.2, 0]); n2 = yazi("“gönül”: 40 şairin 34’ünde", 34, SOLUK).move_to([0, -1.9, 0])
        self.play(FadeIn(n1), run_time=.4); self.play(FadeIn(n2), run_time=.4); self.kadar(8.6)
        self.play(FadeOut(n1), FadeOut(n2), ask.animate.set_color(SOLUK).set_opacity(.25), gon.animate.set_color(SOLUK).set_opacity(.25), run_time=.5)

        # "Asıl iz küçük şeylerde. Hangi eki ne sıklıkta kullandığın. Araya kaç tane ile ya da ki koyduğun. Bunları yazarken düşünmezsin."
        kucuk = [A[3], A[5], B[1], B[6]]                      # ne, ne, ki, ile
        ek = [VGroup(*A[1][-2:]), VGroup(*A[2][-3:-1]), VGroup(*B[3][-3:-1])]   # er-ine, dünya-da, on-un
        kalan = VGroup(*[A[4], A[6], B[0], B[4], B[5], B[7]], VGroup(*A[1][:-2]), VGroup(*A[2][:-3]), A[2][-1], VGroup(*B[3][:-3]), B[3][-1])
        self.play(kalan.animate.set_opacity(.25), run_time=.6); self.kadar(11)
        self.play(*[e.animate.set_color(DIS) for e in ek], run_time=.5); te = yazi("kelime sonları", 34, DIS, True).move_to([-2.8, -1.2, 0]); self.play(FadeIn(te), run_time=.4); self.kadar(14.5)
        self.play(*[k.animate.set_color(CEKIRDEK) for k in kucuk], run_time=.5); tk = yazi("küçük kelimeler", 34, CEKIRDEK, True).move_to([2.8, -1.2, 0]); self.play(FadeIn(tk), run_time=.4); self.kadar(20)

        # "Her şiiri bu sayılardan oluşan bir oka çevirdim."
        self.play(FadeOut(hep), FadeOut(te), FadeOut(tk), FadeOut(nt), run_time=.4)
        SAY = [("ile", 2, 0), ("ki", 2, 1), ("ne", 2, 2), ("ise", 0, 9)]; NA, NB = 62, 104
        def tablo(ad, sutun, n, renk, x):
            g = VGroup(yazi(ad, 30, renk, font=DIZE).move_to([x, 2.2, 0]), yazi("100 kelimede", 21, SOLUK).move_to([x, 1.7, 0]))
            for i, s in enumerate(SAY):
                v = 100 * s[sutun] / n; y = .9 - i * .75
                g.add(yazi(s[0], 28, font=DIZE).move_to([x - 1.7, y, 0], aligned_edge=RIGHT), Rectangle(width=max(v * .3, .03), height=.34, stroke_width=0, fill_color=renk, fill_opacity=1).move_to([x - 1.5, y, 0], aligned_edge=LEFT))
                g.add(yazi(vir(v, 1), 23, SOLUK).next_to(g[-1], RIGHT, buff=.15))
            return g
        t1, t2 = tablo("Aşk erine dünyada", 1, NA, CEKIRDEK, -3.6), tablo("Miskinlikte buldular", 2, NB, METIN, 3.6)
        self.play(FadeIn(t1), run_time=.6); self.play(FadeIn(t2), run_time=.6); self.kadar(24)
        O = np.array([-1.6, -3.3, 0]); yon = lambda a, r=3.0: O + r * np.array([np.cos(a * DEGREES), np.sin(a * DEGREES), 0])
        ok = lambda a, c: Arrow(O, yon(a), buff=0, stroke_width=7, color=c, tip_length=.26)
        tem = yazi("oklar temsilî", 20, SOLUK).to_corner(DR, buff=.35)
        self.play(FadeOut(t1), FadeOut(t2), run_time=.4); O[1] = -2.3; O[0] = -2.6
        yon = lambda a, r=4.4: O + r * np.array([np.cos(a * DEGREES), np.sin(a * DEGREES), 0])
        o1, o2, o3 = ok(62, CEKIRDEK), ok(50, METIN), ok(8, DIS)
        self.play(GrowArrow(o1), FadeIn(tem), run_time=.6); self.kadar(26.3)

        # "Benzer şiirlerin okları aynı yöne bakar."
        self.play(GrowArrow(o2), run_time=.6)
        y1 = Arc(radius=2.0, start_angle=50 * DEGREES, angle=12 * DEGREES, arc_center=O, color=SOLUK, stroke_width=5); b1 = yazi("küçük açı: benziyor", 28).move_to([2.6, 2.3, 0])
        self.play(Create(y1), FadeIn(b1), run_time=.5); self.kadar(28.8)
        self.play(GrowArrow(o3), run_time=.6); y2 = Arc(radius=1.4, start_angle=8 * DEGREES, angle=42 * DEGREES, arc_center=O, color=DIS, stroke_width=5); b2 = yazi("büyük açı: benzemiyor", 28, DIS).move_to([3.4, -.5, 0])
        self.play(Create(y2), FadeIn(b2), run_time=.5); self.kadar(33)

        # "Yunus adını, miskin, âşık, derviş gibi sözleri sildim. Yoksa makine üslubu değil, imzayı okur."
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=.4)
        C = self.dize("Gel şimdi miskin Yunus, tut erenler eteğin,".split(), 44, 1.3); self.play(FadeIn(VGroup(*C)), run_time=.5); self.kadar(35)
        for k in (C[3], C[2]):
            z = Line(k.get_left() + LEFT * .08, k.get_right() + RIGHT * .08, color=KIRMIZI, stroke_width=7); self.play(Create(z), k.animate.set_opacity(.3), run_time=.35)
        sil = yazi("Yunus   Emre   miskin   âşık   derviş   Taptuk", 32, SOLUK).move_to([0, -.6, 0])
        self.play(FadeIn(yazi("silinen imzalar", 24, KIRMIZI, True).move_to([0, .05, 0])), LaggedStart(*[FadeIn(x) for x in sil], lag_ratio=.4), run_time=1.6); self.kadar(40)
        self.play(FadeIn(yazi("İmzayı değil, üslubu okusun.", 42, kalin=True).move_to([0, -2.2, 0])), run_time=.6); self.kadar(44.5)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=.5)

        # "Sonra her grubun oklarının ortalamasını aldım. Yeni bir şiir gelince tek soru var: Oku hangi ortalamaya daha yakın?"
        rng = np.random.default_rng(3); O = np.array([-3.4, -2.7, 0])
        uc = lambda a, r: O + r * np.array([np.cos(a * DEGREES), np.sin(a * DEGREES), 0])
        kol = lambda a, c, r=4.6, en=8, op=1.0: Arrow(O, uc(a, r), buff=0, stroke_width=en, color=c, tip_length=.26 if en > 4 else .16, max_stroke_width_to_length_ratio=99).set_opacity(op)
        ac_a, ac_b = 66 + np.array([-13, -7, -2, 3, 8, 12.]), 16 + np.array([-12, -7, -1, 4, 7, 10.])
        ga = VGroup(*[kol(a, CEKIRDEK, 3.9 + rng.uniform(-.3, .3), 3, .5) for a in ac_a]); gb = VGroup(*[kol(a, DIS, 3.9 + rng.uniform(-.3, .3), 3, .5) for a in ac_b])
        # birim okların ortalamasının yönü
        ort = lambda v: float(np.degrees(np.arctan2(np.sin(np.radians(v)).mean(), np.cos(np.radians(v)).mean())))
        ma, mb = ort(ac_a), ort(ac_b); oa, ob = kol(ma, CEKIRDEK), kol(mb, DIS)
        ea = yazi("A grubunun ortalaması", 28, CEKIRDEK, True).next_to(uc(ma, 4.6), UP, buff=.2).shift(RIGHT * .6); eb = yazi("B grubunun ortalaması", 28, DIS, True).next_to(uc(mb, 4.6), RIGHT, buff=.25)
        self.play(LaggedStart(*[GrowArrow(o) for o in (*ga, *gb)], lag_ratio=.06), FadeIn(tem), run_time=1.6)
        self.play(GrowArrow(oa), GrowArrow(ob), FadeIn(ea), FadeIn(eb), run_time=.9); self.kadar(49)
        y = 50; yn = kol(y, METIN); ey = yazi("yeni şiir", 28, kalin=True).next_to(uc(y, 4.6), RIGHT, buff=.2)
        self.play(GrowArrow(yn), FadeIn(ey), run_time=.7)
        ka = Arc(radius=2.6, start_angle=y * DEGREES, angle=(ma - y) * DEGREES, arc_center=O, color=CEKIRDEK, stroke_width=8); kb = Arc(radius=2.1, start_angle=mb * DEGREES, angle=(y - mb) * DEGREES, arc_center=O, color=DIS, stroke_width=8)
        self.play(Create(kb), run_time=.6); self.play(Create(ka), run_time=.5); self.kadar(52.6)
        kr = yazi("küçük açı: A", 40, CEKIRDEK, True).move_to([4.4, 2.9, 0]); self.play(yn.animate.set_color(CEKIRDEK), FadeIn(kr), run_time=.6); self.kadar(54.5)

        # "Kendi oku o ortalamaya katılmıyor, yoksa cevabı önceden görmüş olur."
        self.play(FadeOut(VGroup(yn, ey, ka, kb, kr)), run_time=.5); sn = ga[0]; m2 = ort(ac_a[1:])
        self.play(sn.animate.set_color(METIN).set_opacity(1).set_stroke(width=6), run_time=.5)
        et = yazi("sınanan şiir ortalamaya katılmaz", 30, kalin=True).move_to([3.3, 2.9, 0])
        self.play(Rotate(oa, (m2 - ma) * DEGREES, about_point=O), FadeIn(et), run_time=.9); self.kadar(59)

        # "Ne yapay sinir ağı var ne büyük dil modeli. Saymak ve açı ölçmek yetiyor."
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=.5)
        yk = VGroup(yazi("yapay sinir ağı", 38, SOLUK), yazi("büyük dil modeli", 38, SOLUK)).arrange(RIGHT, buff=1.4).move_to([0, 1.1, 0]); self.play(FadeIn(yk), run_time=.5)
        self.play(*[Create(Line(m.get_left() + LEFT * .1, m.get_right() + RIGHT * .1, color=KIRMIZI, stroke_width=6)) for m in yk], run_time=.6); self.kadar(61.8)
        self.play(FadeIn(yazi("saymak + açı ölçmek", 54, kalin=True).move_to([0, -.8, 0]), shift=UP * .15), run_time=.6); self.kadar(64.5)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=.5)
