"""Sahne 10: Peki kaç Yunus vardı? (senaryoda 9:13 - 10:19, 66 saniye).

    .venv/bin/python -m manim -ql sahne_10_kac_yunus.py KacYunus    # hızlı önizleme
    .venv/bin/python -m manim -qh sahne_10_kac_yunus.py KacYunus    # 1080p60

Sayılar sonuc/etiketsiz.json (13_etiketsiz.py) ve sonuc/sonuclar.json dosyalarından okunur.
self.kadar(t): sahne t. saniyeye gelene kadar bekler. Ses kaydı farklı akarsa yalnız bu sayıları değiştir.
"""
import json
import numpy as np
from tema import *

R = json.load(open("sonuc/sonuclar.json", encoding="utf8")); Q = json.load(open("sonuc/etiketsiz.json", encoding="utf8"))
NC, ND = R["sayi"]["cekirdek"], R["sayi"]["dis"]


class KacYunus(Scene):
    def kadar(self, t):
        kalan = t - self.renderer.time
        if kalan > 1 / 30: self.wait(kalan)
        elif kalan < -0.1: print(f"UYARI: {t}. saniyeye {-kalan:.1f} sn geç kalındı")

    def temizle(self, haric=()): self.play(*[FadeOut(m) for m in self.mobjects if m not in haric], run_time=.6)

    def disk(self, n, merkez, r, rng):
        """n noktayı merkezdeki dairenin içine eşit aralıkla (ayçiçeği dizilişi) dağıtır, sırası karışık."""
        k = np.arange(n) + .5; a = k * np.pi * (3 - 5 ** .5); q = np.sqrt(k / n) * r; o = rng.permutation(n)
        return np.stack([merkez[0] + q * np.cos(a), merkez[1] + q * np.sin(a), 0 * a], 1)[o]

    def construct(self):
        rng = np.random.default_rng(10)
        # "Peki kaç Yunus vardı? Dürüst cevap: Bilmiyorum. Elimdeki veri de bilmiyor."
        s = yazi("Kaç Yunus vardı?", 66, font=DIZE).move_to([0, .6, 0]); self.play(FadeIn(s), run_time=.8); self.kadar(3)
        b = yazi("Bilmiyorum.", 50, SOLUK, font=DIZE).move_to([0, -.8, 0]); self.play(FadeIn(b), run_time=.6); self.kadar(7); self.temizle()

        # "Bildiğim şu: Bu imzanın altında üslubu birbirinden ayrılan iki grup var."
        dc = VGroup(*[Dot(p, radius=.075, color=CEKIRDEK) for p in self.disk(NC, (-3.3, -.1), 1.85, rng)]); dd = VGroup(*[Dot(p, radius=.075, color=DIS) for p in self.disk(ND, (3.3, -.1), .95, rng)])
        e1 = yazi("çekirdek", 30, CEKIRDEK, True).move_to([-3.3, -2.5, 0]); e2 = yazi("dış halka", 30, DIS, True).move_to([3.3, -2.5, 0]); bs = yazi("Üslupları farklı", 42, kalin=True).move_to([0, 3, 0])
        self.play(FadeIn(bs), FadeIn(dc), FadeIn(dd), FadeIn(e1), FadeIn(e2), run_time=1.1); self.kadar(13)

        # "Ama grupları ben verdim. Etiketleri silip makineye "bunları ikiye ayır" dedim. Bu ayrımı bulamadı."
        bs2 = yazi("Etiketleri silersem?", 42, kalin=True).move_to(bs)
        self.play(FadeOut(bs), FadeIn(bs2), FadeOut(e1), FadeOut(e2), *[d.animate.set_color(SANS) for d in (*dc, *dd)], run_time=.8)
        yer = self.disk(NC + ND, (0, -.1), 2.1, rng); self.play(*[d.animate.move_to(p) for d, p in zip((*dc, *dd), yer)], run_time=1.4); self.kadar(17.5)
        assert Q["en_iyi"] <= .02 and len(Q["denemeler"]) == 12
        ku = next(x for x in Q["denemeler"] if x["olcu"] == "hepsi" and x["yontem"] == "kmeans")["kume"]; assert ku[0][0] + ku[1][0] == NC and ku[0][1] + ku[1][1] == ND
        hed = [self.disk(sum(k), (x, -.1), .132 * sum(k) ** .5, rng) for k, x in zip(ku, (-3.3, 3.3))]; c0, h0 = ku[0]
        yeni = [*hed[0][:c0], *hed[1][:NC - c0], *hed[0][c0:], *hed[1][NC - c0:]]
        k1, k2 = yazi("1. küme", 28, SOLUK).move_to([-3.3, -2.5, 0]), yazi("2. küme", 28, SOLUK).move_to([3.3, -2.5, 0])
        self.play(*[d.animate.move_to(p) for d, p in zip((*dc, *dd), yeni)], FadeIn(k1), FadeIn(k2), run_time=1.5); self.kadar(20.8)
        self.play(*[d.animate.set_color(CEKIRDEK) for d in dc], *[d.animate.set_color(DIS) for d in dd], run_time=.7)
        nt = yazi(f"iki küme de karışık (12 deneme, hiçbiri bulamadı)", 27, SOLUK).move_to([0, -3.3, 0]); self.play(FadeIn(nt), run_time=.5); self.kadar(25); self.temizle(dd)

        # "Peki dış halka kim? Birinci ihtimal: tek bir şair. Bursalı Âşık Yunus mu? Ona yakıştırılan 17 şiirin 16'sı bu tarafa düştü. Ama dış halkanın kalanından da net ayrılmadı."
        bs = yazi("Dış halka kim?", 44, DIS, True).move_to([0, 3, 0]); self.play(FadeIn(bs), *[d.animate.move_to(p) for d, p in zip(dd, self.disk(ND, (0, 1.4), .85, rng))], run_time=1); XS = (-4.4, 0, 4.4)
        def ihtimal(i, ad, alt):
            k = RoundedRectangle(width=3.9, height=3.3, corner_radius=.2, color=DIS, stroke_width=3).move_to([XS[i], -1.7, 0])
            return VGroup(k, yazi(ad, 31, kalin=True).move_to([XS[i], -.55, 0]), yazi(alt, 22, SOLUK).move_to([XS[i], -2.95, 0]))
        def kisi(x, y, r=.2, c=DIS): return VGroup(Circle(radius=r, color=c, fill_color=c, fill_opacity=1, stroke_width=0).move_to([x, y + r * 1.6, 0]), Arc(radius=r * 1.7, start_angle=0, angle=PI, color=c, fill_color=c, fill_opacity=1, stroke_width=0).move_to([x, y - r * .4, 0]))
        i1 = ihtimal(0, "tek şair", "Âşık Yunus?"); p1 = kisi(XS[0], -1.95, .3); self.play(FadeIn(i1), FadeIn(p1), run_time=.7); self.kadar(30.5)
        a, n = R["birlesik"]["dis_tarafta"]["asik"]; pb = [x["p"] for x in Q["asik_dis"].values()]; assert (a, n) == (16, 17) and sorted(pb)[1] > .3
        n1 = yazi(f"ona yakıştırılan {n} şiirin {a}’sı dış halka tarafında", 26).move_to([2.1, -1.2, 0]); n2 = yazi("dış halkanın kalanından net ayrılmıyor", 26, SOLUK).move_to([2.1, -1.85, 0])
        self.play(FadeIn(n1), run_time=.6); self.kadar(35.5); self.play(FadeIn(n2), run_time=.6); self.kadar(39.5); self.play(FadeOut(n1), FadeOut(n2), run_time=.4)

        # "İkinci ihtimal: birçok şair, tek imza."
        i2 = ihtimal(1, "birçok şair", "hepsi “Yunus” diyor"); p2 = VGroup(*[kisi(XS[1] + dx, -1.75 + dy, .17) for dx, dy in ((-1.1, 0), (-.55, .1), (0, 0), (.55, .1), (1.1, 0))]); self.play(FadeIn(i2), LaggedStart(*[FadeIn(k) for k in p2], lag_ratio=.15), run_time=1.1); self.kadar(43.5)

        # "Üçüncüsü, baştaki itiraz: Şiirler ağızdan ağıza geçti. Her söyleyen birkaç kelimeyi değiştirdiyse, aynı şairin şiiri de başka bir üsluba kayar."
        i3 = ihtimal(2, "değişen Yunus", "ağızdan ağıza"); p3 = VGroup(*[Dot([XS[2] - 1.3 + .65 * j, -1.75, 0], radius=.18, color=interpolate_color(ManimColor(CEKIRDEK), ManimColor(DIS), j / 4)) for j in range(5)])
        ok = VGroup(*[Line(p3[j].get_right() + RIGHT * .05, p3[j + 1].get_left() + LEFT * .05, color=SOLUK, stroke_width=3) for j in range(4)])
        self.play(FadeIn(i3), FadeIn(p3[0]), run_time=.7)
        for j in range(4): self.play(Create(ok[j]), FadeIn(p3[j + 1]), run_time=.6)
        self.kadar(53); self.temizle()

        # "Bir de şu var: Grupları ayıran editörler dile de baktıysa, makine biraz onların kararını tekrarlıyor."
        def kutu(t, renk, x): m = yazi(t, 32, renk, True); return VGroup(RoundedRectangle(width=m.width + .7, height=1.05, corner_radius=.18, color=renk, stroke_width=4), m).move_to([x, .7, 0])
        q1, q2, q3 = kutu("editörün kararı", METIN, -4.3), kutu("iki grup", DIS, 0), kutu("makine", CEKIRDEK, 4); o1 = Arrow(q1.get_right(), q2.get_left(), buff=.12, color=SOLUK, stroke_width=4, tip_length=.22); o2 = Arrow(q2.get_right(), q3.get_left(), buff=.12, color=SOLUK, stroke_width=4, tip_length=.22)
        nt = yazi("editör dile de baktıysa, makine onu da öğrenir", 29, SOLUK).move_to([0, -1, 0])
        self.play(FadeIn(q1), run_time=.5); self.play(GrowArrow(o1), FadeIn(q2), run_time=.6); self.play(GrowArrow(o2), FadeIn(q3), run_time=.6); self.play(FadeIn(nt), run_time=.5); self.kadar(60.3); self.temizle()

        # "Farkı ölçebiliyorum. Sebebini ölçemiyorum."
        u = yazi("Farkı ölçebiliyorum.", 52, font=DIZE).move_to([0, .5, 0]); v = yazi("Sebebini ölçemiyorum.", 52, SOLUK, font=DIZE).move_to([0, -.6, 0])
        self.play(FadeIn(u), run_time=.5); self.kadar(62.8); self.play(FadeIn(v), run_time=.5); self.kadar(65.4); self.play(FadeOut(u), FadeOut(v), run_time=.6)
