"""Sahne 9: Sahte Yunus (senaryoda 7:33 - 9:13, 100 saniye).

    .venv/bin/python -m manim -ql sahne_09_sahte.py SahteYunus    # hızlı önizleme
    .venv/bin/python -m manim -qh sahne_09_sahte.py SahteYunus    # 1080p60

Sayılar sonuc/sahte_sina.json (12_sahte_sina.py) ve sonuc/sahte.json dosyalarından okunur.
self.kadar(t): sahne t. saniyeye gelene kadar bekler. Ses kaydı farklı akarsa yalnız bu sayıları değiştir.
"""
import json
import numpy as np
from tema import *

Q = json.load(open("sonuc/sahte_sina.json", encoding="utf8")); ES = json.load(open("sonuc/sahte.json", encoding="utf8"))["eski_sozcuk"]
IKI, TEK = Q["iki_baski"]["10"], Q["yalniz_site"]["10"]
X0, X1 = -3.6, 3.4
px = lambda v: -5.6 + (v - X0) / (X1 - X0) * 11.2


class SahteYunus(Scene):
    def kadar(self, t):
        kalan = t - self.renderer.time
        if kalan > 1 / 30: self.wait(kalan)
        elif kalan < -0.1: print(f"UYARI: {t}. saniyeye {-kalan:.1f} sn geç kalındı")

    def temizle(self, haric=()): self.play(*[FadeOut(m) for m in self.mobjects if m not in haric], run_time=.6)

    def kutu(self, t, renk, yer, boy=30):
        m = yazi(t, boy, renk, True); return VGroup(RoundedRectangle(width=m.width + .7, height=1, corner_radius=.18, color=renk, stroke_width=4), m).move_to(yer)

    def sira(self, v, y, renk, rng, ad, sag):
        """Bir satır gerçek puan noktası; sağ uçta sonuç yazısı."""
        assert min(v) > X0 and max(v) < X1, (min(v), max(v))
        g = VGroup(*[Dot([px(q), y + rng.uniform(-.42, .42), 0], radius=.08, color=renk, fill_opacity=.9, stroke_width=1, stroke_color=ZEMIN) for q in v])
        e = yazi(ad, 28, renk, True).move_to([-6.3, y + .85, 0], aligned_edge=LEFT); s = yazi(sag, 30, kalin=True).move_to([6.3, y + .85, 0], aligned_edge=RIGHT)
        return g, e, s

    def construct(self):
        rng = np.random.default_rng(9)
        # "Baştaki beyti hatırla: Söz ıssı kendi söyler, Yunus sustuğu yerden. Yapay zekânındı."
        b = VGroup(yazi("Miskin Yunus ne desin, dil ermez bu makama", 40, font=DIZE), yazi("Söz ıssı kendi söyler Yunus sustuğu yerden", 40, font=DIZE)).arrange(DOWN, buff=.35).shift(UP * .5)
        self.play(FadeIn(b), run_time=.9); self.kadar(5.2)
        m = yazi("YAPAY ZEKÂ YAZDI", 46, KIRMIZI, True); dm = VGroup(SurroundingRectangle(m, buff=.25, color=KIRMIZI, stroke_width=7), m).rotate(6 * DEGREES).move_to([0, -1.6, 0])
        self.play(FadeIn(dm, scale=1.6), run_time=.35); self.kadar(8)

        # "O tek değildi. Bir yapay zekâya, Claude'a, 60 sahte Yunus şiiri yazdırdım. Yarısını ezberden yazdı, yarısını gerçek örnekleri inceleyerek."
        self.play(FadeOut(b), FadeOut(dm), run_time=.5)
        kart = lambda: RoundedRectangle(width=.42, height=.56, corner_radius=.05, stroke_width=2.5, color=KIRMIZI, fill_color=KIRMIZI, fill_opacity=.25)
        n1, n2 = IKI["ezberden"][1], IKI["ornekle"][1]; assert n1 + n2 == IKI["sahte"][1] == 60
        s1, s2 = (VGroup(*[kart() for _ in range(n)]).arrange_in_grid(cols=6, buff=.16) for n in (n1, n2)); s1.move_to([-3.2, -.3, 0]); s2.move_to([3.2, -.3, 0])
        bs = yazi("60 sahte şiir", 46, KIRMIZI, True).move_to([0, 3.1, 0]); dm2 = yazi("yapay zekâ yazdı (Claude)", 24, SOLUK).next_to(bs, DOWN, buff=.18)
        self.play(FadeIn(bs), FadeIn(dm2), LaggedStart(*[FadeIn(c, shift=UP * .15) for c in (*s1, *s2)], lag_ratio=.03), run_time=2.4); self.kadar(14)
        t1 = yazi("ezberden", 30).next_to(s1, DOWN, buff=.3); t2 = yazi("örnek inceleyerek", 30).next_to(s2, DOWN, buff=.3)
        self.play(FadeIn(t1), run_time=.5); self.kadar(16); self.play(FadeIn(t2), run_time=.5); self.kadar(18.5); self.temizle()

        # "Soru şu: Sayan ve açı ölçen makinem, bir büyük dil modelini yakalayabilir mi?"
        k1, k2 = self.kutu("saymak + açı ölçmek", CEKIRDEK, [-3.4, .4, 0], 34), self.kutu("büyük dil modeli", KIRMIZI, [3.6, .4, 0], 34); vs = yazi("?", 70, kalin=True).move_to([(k1.get_right()[0] + k2.get_left()[0]) / 2, .4, 0])
        self.play(FadeIn(k1, shift=RIGHT * .4), run_time=.7); self.play(FadeIn(k2, shift=LEFT * .4), run_time=.7); self.play(FadeIn(vs), run_time=.4); self.kadar(25); self.temizle()

        # "Sınavı sıkı tuttum. Sahtelerin bir yarısını gösterdim, görmediği öteki yarısıyla sınadım. Gerçek şiirleri de parça parça sakladım."
        bs = yazi("Sınav: görmediği şiirlerle", 42, kalin=True).to_corner(UL, buff=.6); self.play(FadeIn(bs), run_time=.5)
        def blok(n, renk, gizli, y, ad):
            g = VGroup(*[Rectangle(width=.78, height=.75, stroke_width=3, color=renk, fill_color=renk, fill_opacity=0 if i in gizli else .55) for i in range(n)]).arrange(RIGHT, buff=.08).move_to([1.2, y, 0])
            return g, yazi(ad, 30, renk, True).next_to(g, LEFT, buff=.4)
        f, fe = blok(10, KIRMIZI, range(5, 10), 1.1, "sahteler"); c, ce = blok(10, CEKIRDEK, [9], -.9, "gerçekler")
        yg = VGroup(yazi("gösterilen", 24, SOLUK).next_to(f[:5], UP, buff=.15), yazi("sınanan", 24, METIN, True).next_to(f[5:], UP, buff=.15))
        self.play(FadeIn(f), FadeIn(fe), run_time=.6); self.play(FadeIn(yg), run_time=.5); self.kadar(30.8); self.play(FadeIn(c), FadeIn(ce), run_time=.5)
        for i in (0, 4, 7, 9):       # saklanan parça sırayla değişir
            self.play(*[c[j].animate.set_fill(CEKIRDEK, 0 if j == i else .55) for j in range(10)], run_time=.35); self.wait(.15)
        nt = yazi("sırayla biri saklanıyor", 24, SOLUK).next_to(c, DOWN, buff=.2); self.play(FadeIn(nt), run_time=.3); self.kadar(34.5); self.temizle()

        # "Bir de ayar gerekiyor: Ne kadar şüpheci olsun? Eşiği, on gerçek şiirden yaklaşık birine yanlışlıkla sahte diyecek yere koydum."
        P = Q["puan"]; ek = Line([-6.3, -3, 0], [6.3, -3, 0], color=SOLUK, stroke_width=3); l1 = yazi("gerçeğe benziyor", 25, CEKIRDEK).move_to([-6.3, -3.4, 0], aligned_edge=LEFT); l2 = yazi("sahteye benziyor", 25, KIRMIZI).move_to([6.3, -3.4, 0], aligned_edge=RIGHT)
        g, e, s = self.sira(P["site"], -1.7, CEKIRDEK, rng, f"{IKI['site'][1]} gerçek şiir", f"yanlış alarm %{100 * IKI['site'][0] / IKI['site'][1]:.0f}")
        assert sum(v > 0 for v in P["site"]) == IKI["site"][0] and sum(v > 0 for v in P["sahte"]) == IKI["sahte"][0]
        self.play(Create(ek), FadeIn(l1), FadeIn(l2), run_time=.5); self.play(FadeIn(e), LaggedStart(*[FadeIn(d, shift=DOWN * .2) for d in g], lag_ratio=.01), run_time=1.6); self.kadar(38)
        es = DashedLine([0, 2.7, 0], [0, -3, 0], color=METIN, stroke_width=4, dash_length=.14).set_x(px(1.9)); est = yazi("eşik", 28, kalin=True).next_to(es, UP, buff=.12)
        est.add_updater(lambda m: m.next_to(es, UP, buff=.12)); self.play(Create(es), FadeIn(est), run_time=.5)
        self.play(es.animate.set_x(px(-1.4)), run_time=1.1); self.play(es.animate.set_x(px(0)), run_time=1); self.kadar(43)

        # "Sonuç: 60 sahtenin 56'sını yakaladı. Gerçek şiirlerin yüzde 8'ine yanlışlıkla sahte dedi."
        g2, e2, s2_ = self.sira(P["sahte"], .9, KIRMIZI, rng, "60 sahte şiir", f"{IKI['sahte'][0]}’sı yakalandı")
        self.play(FadeIn(e2), LaggedStart(*[FadeIn(d, shift=DOWN * .3) for d in g2], lag_ratio=.03), run_time=1.8); self.play(FadeIn(s2_, scale=1.2), run_time=.4); self.kadar(48.5); self.play(FadeIn(s), run_time=.5); self.kadar(53)

        # "Tuzağı da unutmadım. Gerçek Yunus'u tek baskıdan öğretince, öteki baskıda yanlış alarm iki katına çıkıyordu. O yüzden iki baskıyı birden öğrettim."
        eks = [ek, l1, l2, es, est]; self.play(*[FadeOut(x) for x in (*eks, g, e, s, g2, e2, s2_)], run_time=.6)
        bs = yazi("Yanlış alarm: gerçek şiire sahte demek", 40, kalin=True).to_corner(UL, buff=.6); self.play(FadeIn(bs), run_time=.4); T0 = -2.2
        def grup(r, x, ad):
            o = VGroup()
            for i, (k, t) in enumerate((("site", "site"), ("golp", "Gölpınarlı"))):
                v = 100 * r[k][0] / r[k][1]; q = Rectangle(width=1.1, height=v * .15, stroke_width=0, fill_color=CEKIRDEK if i == 0 else METIN, fill_opacity=1).move_to([x + (i - .5) * 1.7, T0, 0], aligned_edge=DOWN)
                o.add(VGroup(q, yazi(f"%{v:.0f}", 36, kalin=True).next_to(q, UP, buff=.15), yazi(t, 23, SOLUK).next_to(q, DOWN, buff=.15)))
            return o, yazi(ad, 29, kalin=True).move_to([x, T0 - .95, 0])
        a1, ad1 = grup(TEK, -3.1, "tek baskıyla öğrenince"); a2, ad2 = grup(IKI, 3.1, "iki baskıyla öğrenince")
        self.play(FadeIn(ad1), *[GrowFromEdge(q[0], DOWN) for q in a1], *[FadeIn(q[1:]) for q in a1], run_time=.9); self.kadar(60)
        self.play(FadeIn(ad2), *[GrowFromEdge(q[0], DOWN) for q in a2], *[FadeIn(q[1:]) for q in a2], run_time=.9); self.kadar(64); self.temizle()

        # "Kusursuz değil. Dış halkadaki 50 şiirin 15'ine de sahte dedi, oysa onları insanlar yazdı. Makine yapay zekâyı tanımıyor. Bildiği tek şey: Çekirdeğe mi benziyor, gördüğü sahtelere mi?"
        g3, e3, s3 = self.sira(P["dis"], .1, DIS, rng, "Dış halka, 50 şiir (insan yazdı)", f"{IKI['dis'][0]}’ine sahte dedi"); assert sum(v > 0 for v in P["dis"]) == IKI["dis"][0]
        es2 = DashedLine([px(0), 1.6, 0], [px(0), -1.2, 0], color=METIN, stroke_width=4, dash_length=.14); ek2 = ek.copy().set_y(-1.2); l3, l4 = l1.copy().set_y(-1.6), l2.copy().set_y(-1.6)
        self.play(Create(ek2), Create(es2), FadeIn(l3), FadeIn(l4), FadeIn(e3), run_time=.6); self.play(LaggedStart(*[FadeIn(d, shift=DOWN * .2) for d in g3], lag_ratio=.03), run_time=1.3); self.kadar(68); self.play(FadeIn(s3), run_time=.5); self.kadar(72)
        x1 = yazi("“Yapay zekâ mı yazdı?” değil", 32, SOLUK).move_to([0, -2.5, 0]); x2 = yazi("“Hangisine daha çok benziyor?”", 36, kalin=True).move_to([0, -3.2, 0])
        self.play(FadeIn(x1), run_time=.5); self.kadar(74); self.play(FadeIn(x2), run_time=.5); self.kadar(78); self.temizle()

        # "En sevdiğim ayrıntı şu: Onu ne ele verdi? Eski kelimeler değil. Onları gerçek Yunus kadar serpiştirmiş."
        bs = yazi("Onu ne ele verdi?", 44, kalin=True).to_corner(UL, buff=.6); self.play(FadeIn(bs), run_time=.5); self.kadar(81)
        lj = VGroup(yazi("gerçek (çekirdek)", 27, CEKIRDEK, True), yazi("sahte", 27, KIRMIZI, True)).arrange(RIGHT, buff=.6).to_corner(UR, buff=.65)
        def cift(ad, alt, u, v, x, n):
            mx = max(u, v); o = VGroup()
            for i, (d, r) in enumerate(((u, CEKIRDEK), (v, KIRMIZI))):
                q = Rectangle(width=.95, height=max(3 * d / mx, .03), stroke_width=0, fill_color=r, fill_opacity=1).move_to([x + (i - .5) * 1.25, T0, 0], aligned_edge=DOWN); o.add(VGroup(q, yazi(vir(d, n), 32, r, True).next_to(q, UP, buff=.14)))
            o.add(VGroup(yazi(ad, 36, font=DIZE).move_to([x, T0 - .45, 0]), yazi(alt, 21, SOLUK).move_to([x, T0 - .95, 0]))); return o
        W = Q["kelime"]; w = lambda k: (W[k]["ham"]["site"]["bin"], W[k]["ham"]["sahte"]["bin"]); assert w("bir")[1] > 2 * w("bir")[0] and W["bir"]["redifsiz"]["sahte"]["bin"] > 2 * W["bir"]["redifsiz"]["site"]["bin"]
        c1 = cift("eski kelimeler", "100 kelimede", ES["cekirdek"], ES["sahte"], -4.2, 1); c2 = cift("“bir”", "1000 kelimede", *w("bir"), 0, 0); c3 = cift("“ise”", "1000 kelimede", *w("ise"), 4.2, 1)
        def gel(o): self.play(*[GrowFromEdge(q[0], DOWN) for q in o[:2]], *[FadeIn(q[1]) for q in o[:2]], FadeIn(o[2]), run_time=.9)
        self.play(FadeIn(lj), run_time=.3); gel(c1); self.kadar(86)

        # "Küçük bir kelime ele verdi: "bir". Yunus'un iki katından fazla kullanmış. "İse" demeyi de neredeyse unutmuş."
        gel(c2); self.kadar(90.5); gel(c3); self.kadar(94); self.temizle()

        # "Büyük kelimeleri taklit edebilirsin. Küçükler seni ele verir."
        u = yazi("Büyük kelimeleri taklit edebilirsin.", 46, SOLUK, font=DIZE).move_to([0, .5, 0]); v = yazi("Küçükler seni ele verir.", 50, font=DIZE).move_to([0, -.6, 0])
        self.play(FadeIn(u), run_time=.6); self.kadar(97); self.play(FadeIn(v), run_time=.6); self.kadar(99.4); self.play(FadeOut(u), FadeOut(v), run_time=.6)
