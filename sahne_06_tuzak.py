"""Sahne 6: Tuzak (senaryoda 4:43 - 5:38, 55 saniye).

    .venv/bin/python -m manim -ql sahne_06_tuzak.py Tuzak    # hızlı önizleme
    .venv/bin/python -m manim -qh sahne_06_tuzak.py Tuzak    # 1080p60

Sayılar sonuc/tuzak.json (9_tuzak.py) ve sonuc/sonuclar.json dosyalarından okunur.
self.kadar(t): sahne t. saniyeye gelene kadar bekler. Ses kaydı farklı akarsa yalnız bu sayıları değiştir.
"""
import json
import numpy as np
from tema import *

R = json.load(open("sonuc/sonuclar.json", encoding="utf8")); T = json.load(open("sonuc/tuzak.json", encoding="utf8"))
# (metin, iki yayında farklı mı)
KITAP = [[("Aşk erine dünyâda", 0), ("ne", 0), ("harir ü", 1), ("ne palas", 0)], [("Zira", 0), ("kim", 1), ("gönlü onun", 1), ("kibr ile tutmadı", 1), ("pas", 0)]]
SITE = [[("Aşk erine dünyada,", 0), ("ne", 0), ("ipekli", 1), ("ne palas", 0)], [("Zira", 0), ("ki", 1), ("gönül onun,", 1), ("tutmaz kibir ile", 1), ("pas", 0)]]
yuzde = lambda v: int(round(100 * v))


class Tuzak(Scene):
    def kadar(self, t):
        kalan = t - self.renderer.time
        if kalan > 1 / 30: self.wait(kalan)
        elif kalan < -0.1: print(f"UYARI: {t}. saniyeye {-kalan:.1f} sn geç kalındı")

    def beyit(self, satirlar, boy=38):
        """Parçalar tek satırda dizilir, taban çizgisi ortak kalsın diye satır tek Text olarak çizilir."""
        g = VGroup(); g.fark = VGroup()
        for s in satirlar:
            m = yazi(" ".join(p for p, _ in s), boy, font=DIZE); i = 0
            for p, f in s:
                n = len(p.replace(" ", ""))
                if f: g.fark.add(m[i:i + n])
                i += n
            assert i == len(m), (i, len(m)); g.add(m)
        return g.arrange(DOWN, buff=.28, aligned_edge=LEFT)

    def construct(self):
        # "Çünkü makineyi kandırmak kolay. Çekirdekteki 197 şiirin iki ayrı metnini aldım. Şair aynı, şiir aynı."
        bas = yazi("Tuzak", 46, kalin=True).to_corner(UL, buff=.6)
        self.play(FadeIn(bas, shift=UP * .2), run_time=.8); self.kadar(2.5)
        def kart(ad, alt, b, y):
            e = VGroup(yazi(ad, 27, kalin=True), yazi(alt, 24, SOLUK)).arrange(RIGHT, buff=.35)
            return VGroup(e, b).arrange(DOWN, buff=.35, aligned_edge=LEFT).move_to([0, y, 0]).align_to([-4.6, 0, 0], LEFT)
        b1, b2 = self.beyit(KITAP), self.beyit(SITE)
        k1 = kart("Gölpınarlı’nın kitabı", "Yunus Emre: Hayatı ve Bütün Şiirleri", b1, 1.2); k2 = kart("turkbitig.com", "günümüze aktarım", b2, -1.35)
        self.play(FadeIn(k1, shift=UP * .15), run_time=1); self.kadar(5)
        self.play(FadeIn(k2, shift=UP * .15), run_time=1); self.kadar(8.5)

        # "Değişen, metni hazırlayan el. Kitapta 'ne harir ü ne palas' yazıyor, sitede 'ne ipekli ne palas'."
        soluk = [h for b in (b1, b2) for m in b for h in m if not any(h in f.submobjects for f in b.fark)]
        cizgi = VGroup(*[Line(f.get_corner(DL), f.get_corner(DR), stroke_width=4, color=METIN).set_y(m.get_bottom()[1] - .07)
                         for b in (b1, b2) for f in b.fark for m in b if abs(f.get_y() - m.get_y()) < .25])
        self.play(*[h.animate.set_opacity(.35) for h in soluk], run_time=.8)
        self.play(LaggedStart(*[Create(c) for c in cizgi], lag_ratio=.15), run_time=1.6); self.kadar(17)

        # "Makine bu iki metni de ayırdı. Yüzde 65 ile 91 arasında. Aynı metni iki kez verince yazı turada kaldı. Yani iki yayını iki şair sandı."
        self.play(FadeOut(k1), FadeOut(k2), FadeOut(cizgi), run_time=.7)
        W, XS = 6.4, -.7; yer = lambda v, y: np.array([XS + W * v, y, 0])
        alt = yazi("iki gruptan birer şiir alınca doğru sıralama", 24, SOLUK).move_to([XS + W / 2, 2.2, 0])
        yt = DashedLine(yer(.5, 1.75), yer(.5, -2.1), color=SOLUK, stroke_width=2, dash_length=.1); ytt = yazi("yazı tura %50", 24, SOLUK).next_to(yt, DOWN, buff=.15)
        def satir(ad, ek, v, renk, y):
            a, b = min(v), max(v); yol = Line(yer(0, y), yer(1, y), color=CIZGI, stroke_width=14)
            bant = Line(yer(a, y), yer(b, y), color=renk, stroke_width=14) if b - a > .03 else Dot(yer((a + b) / 2, y), radius=.14, color=renk)
            e = VGroup(yazi(ad, 29), yazi(ek, 23, SOLUK)).arrange(DOWN, buff=.12, aligned_edge=RIGHT).move_to([0, y, 0]).align_to([XS - .4, 0, 0], RIGHT)
            s = yazi(f"%{yuzde(a)} - {yuzde(b)}" if yuzde(b) - yuzde(a) > 2 else f"%{yuzde((a + b) / 2)}", 34, renk, True).next_to(bant, UP, buff=.18)
            return VGroup(e, yol), VGroup(bant, s)
        A, Ab = satir("Aynı şiirler, iki yayın", "şair aynı", T["iki_yayin"].values(), METIN, 1.0)
        B, Bb = satir("Aynı metin, iki kez", "sağlama", T["ayni_metin"].values(), SOLUK, -.3)
        D, Db = satir("Çekirdek ve dış halka", "az önceki sonuç", [R["test"][k]["dis"]["auc"] for k in ("harf", "ek", "sik")], DIS, -1.6)
        Bb[1].next_to(Bb[0], RIGHT, buff=.3).shift(UP * .32)
        self.play(FadeIn(alt), FadeIn(A), Create(yt), FadeIn(ytt), run_time=.9)
        self.play(Create(Ab[0]), FadeIn(Ab[1], shift=UP * .1), run_time=1); self.kadar(22)
        self.play(FadeIn(B), run_time=.5); self.play(FadeIn(Bb), run_time=.6); self.kadar(25)
        self.play(FadeIn(D), run_time=.5); self.play(Create(Db[0]), FadeIn(Db[1]), run_time=.8); self.kadar(29)
        self.play(*[FadeOut(m) for m in (alt, yt, ytt, A, Ab, B, Bb, D, Db)], run_time=.7)

        # "İki metin farklıysa makine bir fark bulur. Adını sen koyarsın, yanlış da koyabilirsin."
        def yaprak(x):
            k = RoundedRectangle(width=2.3, height=3, corner_radius=.12, color=SOLUK, stroke_width=3)
            u = [1.6, 1.35, 1.6, 1.2, 1.5, 1.3]; c = VGroup(*[Line(ORIGIN, RIGHT * w, stroke_width=4, color=CIZGI) for w in u]).arrange(DOWN, buff=.36, aligned_edge=LEFT).move_to(k)
            return VGroup(k, c).move_to([x, 0, 0])
        y1, y2 = yaprak(-4), yaprak(4); ara = DoubleArrow([-2.6, -.35, 0], [2.6, -.35, 0], buff=0, color=METIN, stroke_width=4, tip_length=.22)
        self.play(FadeIn(y1), FadeIn(y2), run_time=.7); fark = yazi("fark", 34, SOLUK).next_to(ara, DOWN, buff=.25)
        self.play(GrowFromCenter(ara), FadeIn(fark), run_time=.7); ad = None
        for s in ("şair?", "yayıncı?", "yüzyıl?"):
            yeni = yazi(s, 50, kalin=True).next_to(ara, UP, buff=.35)
            self.play(FadeIn(yeni, shift=UP * .25), *([FadeOut(ad, shift=UP * .25)] if ad else []), run_time=.45); ad = yeni; self.wait(.9)
        self.kadar(36); self.play(*[FadeOut(m) for m in (y1, y2, ara, fark, ad)], run_time=.7)

        # "O yüzden bütün Yunus şiirlerini tek siteden aldım. Ama site onları günümüz diline aktarmış."
        rng = np.random.default_rng(6); n1, n2 = R["sayi"]["cekirdek"], R["sayi"]["dis"]
        renk = [CEKIRDEK] * n1 + [DIS] * n2; rng.shuffle(renk)
        nok = VGroup(*[Dot(radius=.07, color=r) for r in renk]).arrange_in_grid(cols=38, buff=.13).move_to([0, 1.35, 0])
        kut = SurroundingRectangle(nok, buff=.3, corner_radius=.15, color=SOLUK, stroke_width=3)
        kt = yazi(f"{n1 + n2} şiir, hepsi tek siteden", 27, SOLUK).next_to(kut, UP, buff=.2)
        self.play(FadeOut(bas), FadeIn(kut), FadeIn(kt), LaggedStart(*[FadeIn(d) for d in nok], lag_ratio=.008), run_time=1.8); self.kadar(41)
        e1 = yazi("Işk erine dünyâda çi harîr ü çi palâs", 34, SOLUK, font=DIZE).move_to([0, -.95, 0]); e2 = yazi("Aşk erine dünyada, ne ipekli ne palas", 38, font=DIZE).move_to([0, -2.35, 0])
        ok = Arrow(e1.get_bottom() + DOWN * .08, e2.get_top() + UP * .08, buff=0, color=SOLUK, stroke_width=4, tip_length=.18, max_tip_length_to_length_ratio=.5)
        self.play(FadeIn(e1), run_time=.6); self.play(GrowArrow(ok), FadeIn(e2, shift=DOWN * .1), run_time=.8)
        # "Makine Yunus'un kendi dilini değil, bu aktarımı okuyor. Kimin aktardığı da yazmıyor."
        self.kadar(44); oku = yazi("makine bunu okuyor", 27, kalin=True).next_to(e2, DOWN, buff=.3); self.play(FadeIn(oku), run_time=.6)
        self.kadar(49.5); self.play(*[FadeOut(m) for m in (nok, kut, kt, e1, e2, ok, oku)], run_time=.7)

        # "Fark oradan geliyor olabilir mi? İki kontrol yaptım."
        s = yazi("Fark metinden geliyor olabilir mi?", 46, font=DIZE).shift(UP * .5); self.play(FadeIn(s), run_time=.7); self.kadar(52.3)
        i = yazi("iki kontrol", 34, SOLUK).next_to(s, DOWN, buff=.5); self.play(FadeIn(i, shift=UP * .1), run_time=.6); self.kadar(54.3)
        self.play(FadeOut(s), FadeOut(i), run_time=.7)
