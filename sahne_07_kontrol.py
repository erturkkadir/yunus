"""Sahne 7: İki kontrol (senaryoda 5:38 - 6:33, 55 saniye).

    .venv/bin/python -m manim -ql sahne_07_kontrol.py Kontrol    # hızlı önizleme
    .venv/bin/python -m manim -qh sahne_07_kontrol.py Kontrol    # 1080p60

Sayılar sonuc/kontrol.json (10_kontrol.py) ve sonuc/sonuclar.json dosyalarından okunur.
self.kadar(t): sahne t. saniyeye gelene kadar bekler. Ses kaydı farklı akarsa yalnız bu sayıları değiştir.
"""
import json
import numpy as np
from tema import *

R = json.load(open("sonuc/sonuclar.json", encoding="utf8")); Q = json.load(open("sonuc/kontrol.json", encoding="utf8"))
X0, X1 = -2.2, 3.6
px = lambda v: -5.6 + (v - X0) / (X1 - X0) * 11.2


class Kontrol(Scene):
    def kadar(self, t):
        kalan = t - self.renderer.time
        if kalan > 1 / 30: self.wait(kalan)
        elif kalan < -0.1: print(f"UYARI: {t}. saniyeye {-kalan:.1f} sn geç kalındı")

    def sil(self, *m): self.play(*[FadeOut(x) for x in m], run_time=.6)

    def dugum(self, t, renk, yer, dolu=True):
        m = yazi(t, 34, renk, True); k = RoundedRectangle(width=max(m.width + .8, 2.4), height=1.05, corner_radius=.2, color=renk, stroke_width=4)
        return VGroup(k if dolu else DashedVMobject(k, num_dashes=44), m).move_to(yer)

    def noktalar(self, v, y, renk, rng, r=.075, en=.42):
        return VGroup(*[Dot([px(q), y + rng.uniform(-en, en), 0], radius=r, color=renk, fill_opacity=.9, stroke_width=1, stroke_color=ZEMIN) for q in v])

    def construct(self):
        rng = np.random.default_rng(7)
        # "Veri biliminde bunun adı karıştırıcı değişken. Farkı şair yaratıyor sanırsın, arkada başka bir şey vardır."
        bas = yazi("Karıştırıcı değişken", 46, kalin=True).to_corner(UL, buff=.6)
        a, f = self.dugum("şair", CEKIRDEK, [-4, 1, 0]), self.dugum("fark", METIN, [4, 1, 0]); g = self.dugum("?", DIS, [0, -1.7, 0], False)
        o1 = Arrow(a.get_right(), f.get_left(), buff=.2, color=CEKIRDEK, stroke_width=5, tip_length=.25)
        o2 = Arrow(g.get_corner(UR), f.get_corner(DL), buff=.15, color=DIS, stroke_width=5, tip_length=.25)
        sr = yazi("böyle sanıyorum", 25, SOLUK).next_to(o1, UP, buff=.15); sg = yazi("ya asıl sebep buysa?", 25, SOLUK).next_to(g, DOWN, buff=.25)
        self.play(FadeIn(bas), FadeIn(a), FadeIn(f), run_time=.8); self.play(GrowArrow(o1), FadeIn(sr), run_time=.8); self.kadar(3.6)
        self.play(FadeIn(g), run_time=.6); self.play(GrowArrow(o2), FadeIn(sg), o1.animate.set_opacity(.3), run_time=.8); self.kadar(8)

        # "Birinci şüpheli şöhret. Çok söylenen şiirin dili zamanla gençleşmiş olabilir."
        g1 = self.dugum("şöhret", DIS, g.get_center(), False); self.play(FadeOut(g[1]), FadeIn(g1), FadeOut(g[0]), run_time=.6); self.kadar(13.3)
        self.sil(a, f, g1, o1, o2, sr, sg, bas)

        # "Çekirdekten, Vikikaynak'a da girmiş 23 bilinen şiiri ayırdım. Makine onları çekirdeğin geri kalanından ayıramadı."
        b1 = yazi("1. kontrol: şöhret", 42, kalin=True).to_corner(UL, buff=.6); self.play(FadeIn(b1), run_time=.4)
        YY = (1.45, -.3, -2.05); gr = []
        for ad, v, renk, y, n in (("Çekirdeğin geri kalanı", Q["cekirdek_kalani"], CEKIRDEK, YY[0], None), ("Çekirdekten, Vikikaynak’ta da bulunanlar", Q["bilinen"], METIN, YY[1], None), ("Dış halka", Q["dis"], DIS, YY[2], None)):
            e = VGroup(yazi(ad, 26, renk, True), yazi(f"{len(v)} şiir", 26, SOLUK)).arrange(RIGHT, buff=.3).move_to([0, y + .75, 0]).align_to([-5.7, 0, 0], LEFT); gr.append((e, self.noktalar(v, y, renk, rng, .095 if renk == METIN else .075)))
        for i in (0, 2): self.play(FadeIn(gr[i][0]), FadeIn(gr[i][1]), run_time=.6)
        self.play(FadeIn(gr[1][0]), LaggedStart(*[FadeIn(d, shift=DOWN * .3) for d in gr[1][1]], lag_ratio=.06), run_time=1.4)
        cz = [DashedLine([px(np.median(v)), y + .5, 0], [px(np.median(v)), y - .5, 0], color=METIN, stroke_width=4, dash_length=.1) for v, y in zip((Q["cekirdek_kalani"], Q["bilinen"], Q["dis"]), YY)]
        self.play(*[Create(c) for c in cz], run_time=.6); self.kadar(19)
        au = [R["test"][k]["populer_cekirdek"]["auc"] for k in ("harf", "ek", "sik")]; assert max(au) < .5
        s1 = yazi(f"ayırma: %{round(100 * min(au))} - {round(100 * max(au))}, yazı turadan iyi değil", 28, kalin=True).move_to([0, -3.3, 0]); self.play(FadeIn(s1), run_time=.5); self.kadar(22.5)
        self.sil(b1, s1, *cz, *[x for q in gr for x in q])

        # "İkinci şüpheli sitenin kendisi. Dış halkadaki şiirlerin çoğunda eski yazım yok, yalnız bugünkü metin var. Fark bundan geliyorsa, eski yazımı olmayan her şiir dış halkaya düşmeli."
        E = Q["eski_yazimi_olan"]; n = R["sayi"]; assert E["kontrol"] == 0
        b2 = yazi("2. kontrol: sitenin verisi", 42, kalin=True).to_corner(UL, buff=.6); XX = (-3.6, .9, 4.6); H = (1.55, .45, -.65, -1.95)
        bs = VGroup(yazi("sitede eski yazımı", 26, SOLUK).move_to([XX[1], H[0], 0]), yazi("Gölpınarlı’da", 26, SOLUK).move_to([XX[2], H[0], 0]))
        def satir(ad, renk, c1, c2, y): return VGroup(yazi(ad, 32, renk, True).move_to([0, y, 0]).align_to([-6, 0, 0], LEFT), yazi(c1, 30).move_to([XX[1], y, 0]), yazi(c2, 30).move_to([XX[2], y, 0]))
        r1 = satir("Çekirdek", CEKIRDEK, "var", "var", H[1]); r2 = satir("Dış halka", DIS, f"{n['dis']}’nin {n['dis'] - E['dis']}’ünde yok", "yok", H[2]); r3 = satir(f"Kontrol, {n['kontrol']} şiir", METIN, "yok", "var", H[3])
        ay = Line([-6, -1.3, 0], [6, -1.3, 0], color=CIZGI, stroke_width=3)
        self.play(FadeIn(b2), FadeIn(bs), FadeIn(r1), run_time=.6); self.kadar(25.3); self.play(FadeIn(r2), run_time=.6)
        self.play(Indicate(r2[1], 1.12, DIS), run_time=.9); self.kadar(34); self.play(Create(ay), FadeIn(r3), run_time=.7); self.kadar(38.3)
        self.sil(bs, r1, r2, r3, ay)

        # "Gölpınarlı'da bulunan böyle 14 şiir vardı. Dördünün çekirdekte çok benzeri var. Onları çıkardım, yoksa veri sızıntısı olurdu."
        sr = sorted(Q["kontrol"]["siirler"], key=lambda q: (not q[2], q[1])); es = Q["esik"]; kal, cik = [q for q in sr if q[2]], [q for q in sr if not q[2]]; assert (len(kal), len(cik)) == (10, 4)
        d = VGroup(*[Dot(radius=.17, color=METIN) for _ in sr]).arrange(RIGHT, buff=.35).move_to([0, 1.2, 0]); self.play(FadeIn(d), run_time=.5); self.kadar(40)
        sag = d[10:]; ky = SurroundingRectangle(sag, buff=.2, corner_radius=.12, color=KIRMIZI, stroke_width=4)
        kt = VGroup(yazi("çekirdekte çok benzeri var", 26, SOLUK), yazi("veri sızıntısı", 32, KIRMIZI, True)).arrange(DOWN, buff=.15).next_to(ky, UP, buff=.2)
        self.play(Create(ky), FadeIn(kt), run_time=.7); self.kadar(43); self.play(FadeOut(VGroup(sag, ky, kt), shift=UP * .4), run_time=.6)

        # "Kalan 10 şiirin 9'u çekirdeğin yanına düştü. İlim ilim bilmektir de orada, Bir kez gönül yıktın ise de."
        ex = Line([-5.8, -1.6, 0], [5.8, -1.6, 0], color=SOLUK, stroke_width=3); se = DashedLine([px(es), .9, 0], [px(es), -1.6, 0], color=METIN, stroke_width=3, dash_length=.12)
        l1 = yazi("çekirdek tarafı", 28, CEKIRDEK, True).move_to([0, -2, 0]).align_to(ex, LEFT); l2 = yazi("dış halka tarafı", 28, DIS, True).move_to([0, -2, 0]).align_to(ex, RIGHT)
        self.play(Create(ex), Create(se), FadeIn(l1), FadeIn(l2), run_time=.6)
        # yakın puanlılar üst üste binmesin: soldan sağa, yer yoksa bir kat yukarı
        yer = []
        for q in kal:
            x, y = px(q[1]), -1.35
            while any(abs(x - u) < .36 and abs(y - w) < .36 for u, w in yer): y += .38
            yer.append((x, y))
        self.play(LaggedStart(*[d[i].animate.move_to([*yer[i], 0]).set_color(CEKIRDEK if kal[i][1] <= es else DIS) for i in range(10)], lag_ratio=.08), run_time=1.6)
        v = Q["kontrol"]["ikizsiz"]; top = yazi(f"{v[1]} şiirin {v[0]}’u çekirdek tarafında", 40, kalin=True).move_to([0, 1.75, 0]); self.play(FadeIn(top), run_time=.5); self.kadar(47.2)
        for ad, ekran in (("İlim İlim Bilmektir", "İlim ilim bilmektir"), ("Bir Kez Gönül Yıktın İse", "Bir kez gönül yıktın ise")):
            i = [q[0] for q in kal].index(ad); assert kal[i][1] <= es; h = Circle(radius=.26, color=METIN, stroke_width=4).move_to(d[i]); t = yazi(ekran, 32, font=DIZE).move_to([0, -3, 0])
            self.play(Create(h), FadeIn(t), run_time=.4); self.wait(1); self.play(FadeOut(h), FadeOut(t), run_time=.25)
        self.kadar(50.8); self.sil(d[:10], ex, se, l1, l2, top, b2)

        # "İki şüpheli de elendi. Fark ayakta kaldı."
        s = yazi("Fark ayakta kaldı.", 54, font=DIZE); self.play(FadeIn(s), run_time=.7); self.kadar(54.4); self.play(FadeOut(s), run_time=.6)
