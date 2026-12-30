"""Sahne 5: Yunus'un şiirleri (senaryoda 3:28 - 4:43, 75 saniye).

    .venv/bin/python -m manim -ql sahne_05_yunus.py YunusSiirleri    # hızlı önizleme
    .venv/bin/python -m manim -qh sahne_05_yunus.py YunusSiirleri    # 1080p60

Bütün sayılar sonuc/ klasöründen okunur. Metinleri indirmek gerekmez.
self.kadar(t): sahne t. saniyeye gelene kadar bekler. Ses kaydı farklı akarsa yalnız bu sayıları değiştir.
"""
import csv, json
import numpy as np
from tema import *

R = json.load(open("sonuc/sonuclar.json", encoding="utf8"))
P = list(csv.DictReader(open("sonuc/siir_puanlari.csv", encoding="utf8")))
# sitedeki başlık -> ekrandaki yazı (site ilkini "Şu Cennetin İrmakları" diye vermiş)
ILAHILER = {"Şu Cennetin İrmakları": "Şol cennetin ırmakları", "Sordum Sarı Çiçeğe": "Sordum sarı çiçeğe", "Arayı Arayı Bulsam İzini": "Arayı arayı bulsam izini"}
X0, X1 = -2.2, 3.6
px = lambda v: -5.6 + (v - X0) / (X1 - X0) * 11.2


class YunusSiirleri(Scene):
    def kadar(self, t):
        kalan = t - self.renderer.time
        if kalan > 1 / 30: self.wait(kalan)
        elif kalan < -0.1: print(f"UYARI: {t}. saniyeye {-kalan:.1f} sn geç kalındı")

    def noktalar(self, gruplar, y, renk, rng):
        v = [p for p in P if p["grup"] in gruplar]; rng.shuffle(v); g = VGroup()
        for p in v:
            d = Dot([px(float(p["puan"])), y + rng.uniform(-.62, .62), 0], radius=.075, color=renk, fill_opacity=.9, stroke_width=1, stroke_color=ZEMIN)
            d.siir = p["siir"]; g.add(d)
        return g

    def dussun(self, g, sure):
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * .45, rate_func=rate_functions.ease_out_quad) for d in g], lag_ratio=.03), run_time=sure)

    def construct(self):
        rng = np.random.default_rng(4); n = R["sayi"]
        # "Şimdi Yunus. İki grup kurdum."
        bas = yazi("Yunus’un şiirleri", 46, kalin=True).to_corner(UL, buff=.6)
        self.play(FadeIn(bas, shift=UP * .2), run_time=1); self.kadar(3.5)

        # "Birincisi çekirdek: ... 197 şiir."
        Y1, Y2 = 1.15, -1.45
        def etiket(ad, sayi, alt, renk, y):
            u = VGroup(yazi(ad, 32, renk, True), yazi(f"{sayi} şiir", 32)).arrange(RIGHT, buff=.3)
            return VGroup(u, yazi(alt, 23, SOLUK)).arrange(RIGHT, buff=.45).move_to([0, y + 1.12, 0]).align_to(bas, LEFT)
        e1 = etiket("Çekirdek", n["cekirdek"], "Gölpınarlı ve Tatcı da Yunus Emre’nin sayıyor", CEKIRDEK, Y1)
        e2 = etiket("Dış halka", n["dis"], "Yunus adıyla söyleniyor, ikisi de Yunus Emre’ye vermiyor", DIS, Y2)
        c = self.noktalar(("cekirdek",), Y1, CEKIRDEK, rng); d = self.noktalar(("dis", "asik"), Y2, DIS, rng)
        assert len(c) == n["cekirdek"] and len(d) == n["dis"]
        self.play(FadeIn(e1), run_time=.8); self.dussun(c, 5.5); self.kadar(13)

        # "İkincisi dış halka: ... 50 şiir."
        self.play(FadeIn(e2), run_time=.8); self.dussun(d, 4); self.kadar(20)

        # "Şol cennetin ırmakları, Sordum sarı çiçeğe, Arayı arayı bulsam izini. Üçü de dış halkada."
        for ad, ekran in ILAHILER.items():
            nk = next(q for q in d if q.siir == ad)
            h = Circle(radius=.17, color=METIN, stroke_width=3).move_to(nk)
            t = yazi(ekran, 30, font=DIZE).move_to([0, -3.1, 0])
            self.play(Create(h), nk.animate.scale(1.5), FadeIn(t, shift=UP * .15), run_time=.6); self.wait(1.3)
            self.play(FadeOut(t), FadeOut(h), run_time=.35)
        self.kadar(28.5)

        # "Her nokta bir şiir. Sola yakın olan çekirdeğe, sağa yakın olan dış halkaya benziyor."
        ok = Arrow([-5.6, -2.75, 0], [5.6, -2.75, 0], buff=0, stroke_width=3, color=SOLUK, tip_length=.2)
        sol = yazi("çekirdeğe benziyor", 25, CEKIRDEK).next_to(ok, DOWN, buff=.18).align_to(ok, LEFT)
        sag = yazi("dış halkaya benziyor", 25, DIS).next_to(ok, DOWN, buff=.18).align_to(ok, RIGHT)
        self.play(GrowArrow(ok), run_time=1); self.play(FadeIn(sol), run_time=.6); self.wait(1); self.play(FadeIn(sag), run_time=.6); self.kadar(36)

        # "Birbirinden ayrılıyorlar. ... yüzde 82 ile 92 arasında doğru sıralıyor. Yazı tura olsa yüzde 50 olurdu."
        esik = px(R["birlesik"]["esik"])
        cz = DashedLine([esik, Y1 + .7, 0], [esik, -2.75, 0], color=METIN, stroke_width=2, dash_length=.12)
        self.play(Create(cz), run_time=1); self.wait(1)
        self.play(*[FadeOut(m) for m in (cz, ok, sol, sag, e1, e2, c, d)], run_time=.8)
        a = [R["test"][k]["dis"]["auc"] for k in ("harf", "ek", "sik")]; W = 9.0
        yol = Line(LEFT * W / 2, RIGHT * W / 2, color=CIZGI, stroke_width=14).shift(DOWN * .1)
        yer = lambda v: yol.get_start() + RIGHT * W * v
        bant = Line(yer(min(a)), yer(max(a)), color=DIS, stroke_width=14)
        yt = Line(yer(.5) + UP * .25, yer(.5) + DOWN * .25, color=METIN, stroke_width=4)
        soru = yazi("Biri çekirdekten, biri dış halkadan iki şiir: doğru sıralama", 32).next_to(yol, UP, buff=1.45)
        y80 = yazi("%82 - 92", 44, DIS, True).next_to(bant, UP, buff=.35); y50 = yazi("yazı tura %50", 27, SOLUK).next_to(yt, DOWN, buff=.25)
        self.play(FadeIn(soru), Create(yol), run_time=1); self.play(Create(bant), FadeIn(y80, shift=UP * .15), run_time=1); self.kadar(43.5)
        self.play(FadeIn(yt), FadeIn(y50), run_time=.7); self.kadar(47)
        self.play(*[FadeOut(m) for m in (soru, yol, bant, yt, y80, y50, bas)], run_time=.8)

        # "Şans mı? ... bin tane sahte grup seçtim. Hiçbiri gerçek dış halka kadar ayrılmadı."
        s = np.array(R["sans_dagilimi"]["ek"]); o = R["test"]["ek"]["dis"]["auc"]
        b2 = yazi("Şans mı?", 46, kalin=True).to_corner(UL, buff=.6)
        A, B = .25, .9; hx = lambda v: -5.6 + (v - A) / (B - A) * 11.2; TAB = -2.3; assert A < s.min() and s.max() < o
        kenar = np.linspace(s.min(), s.max(), 31); tam, _ = np.histogram(s, kenar); br = 3.6 / tam.max()
        eks = Line([-5.6, TAB, 0], [5.6, TAB, 0], color=SOLUK, stroke_width=2)
        rak = VGroup(*[yazi(vir(v, 1), 23, SOLUK).move_to([hx(v), TAB - .3, 0]) for v in (.3, .4, .5, .6, .7, .8, .9)])
        alt = yazi("ayırma gücü (0,5 = yazı tura), kelime sonlarına bakarak", 23, SOLUK).move_to([0, TAB - .8, 0])
        k = ValueTracker(0)
        def yigin():
            h, _ = np.histogram(s[:int(k.get_value())], kenar)
            return VGroup(*[Rectangle(width=hx(kenar[i + 1]) - hx(kenar[i]) - .025, height=max(q * br, .001), stroke_width=0, fill_color=SANS, fill_opacity=1)
                            .move_to([(hx(kenar[i]) + hx(kenar[i + 1])) / 2, TAB, 0], aligned_edge=DOWN) for i, q in enumerate(h) if q])
        yg = always_redraw(yigin); sx = hx(s.mean())
        say = always_redraw(lambda: yazi(f"{int(k.get_value())} sahte grup", 30, SOLUK).move_to([sx, TAB + 4.05, 0]))
        self.play(FadeIn(b2), Create(eks), FadeIn(rak), FadeIn(alt), run_time=1); self.add(yg, say)
        self.play(k.animate.set_value(len(s)), run_time=6.5, rate_func=rate_functions.ease_in_out_sine); yg.clear_updaters(); say.clear_updaters()
        self.kadar(57)
        cg = Line([hx(o), TAB, 0], [hx(o), TAB + 3.3, 0], color=DIS, stroke_width=7)
        ct = VGroup(yazi("gerçek dış halka", 28, DIS, True), yazi(vir(o), 36, DIS, True)).arrange(DOWN, buff=.15).next_to(cg, UP, buff=.2)
        self.play(Create(cg), run_time=.8); self.play(FadeIn(ct), run_time=.5); self.kadar(65)

        # "Burada 'ikinci Yunus'u buldum' diyebilirdim. Yanlış olurdu."
        self.play(*[FadeOut(m) for m in (yg, say, eks, rak, alt, cg, ct, b2)], run_time=.8)
        iddia = yazi("“İkinci Yunus’u buldum.”", 58, font=DIZE); self.play(FadeIn(iddia), run_time=1); self.kadar(70)
        ustu = Line(iddia.get_left() + LEFT * .2, iddia.get_right() + RIGHT * .2, color=DIS, stroke_width=8)
        self.play(Create(ustu), iddia.animate.set_opacity(.4), run_time=.6); self.kadar(74)
        self.play(FadeOut(iddia), FadeOut(ustu), run_time=1)
