"""Sahne 1: Açılış (senaryoda 0:00 - 1:00, 60 saniye).

    .venv/bin/python -m manim -ql sahne_01_acilis.py Acilis    # hızlı önizleme
    .venv/bin/python -m manim -qh sahne_01_acilis.py Acilis    # 1080p60

self.kadar(t): sahne t. saniyeye gelene kadar bekler. Ses kaydı farklı akarsa yalnız bu sayıları değiştir.
Birinci beyit sahte: ekranda kaldığı sürece ya "biri yapay zekâ" sorusu ya da damga görünür. Bunu bozma.
"""
import numpy as np
from tema import *

SAHTE = ["Miskin Yunus ne desin, dil ermez bu makama", "Söz ıssı kendi söyler Yunus sustuğu yerden"]
GERCEK = ["Yunus’un bu sözünden sen mana anlar isen", "Konya minaresini görürsün bir çuvaldız"]


class Acilis(Scene):
    def kadar(self, t):
        kalan = t - self.renderer.time
        if kalan > 1 / 30: self.wait(kalan)
        elif kalan < -0.1: print(f"UYARI: {t}. saniyeye {-kalan:.1f} sn geç kalındı")

    def kart(self, no, dizeler, y):
        k = RoundedRectangle(corner_radius=.18, width=12.4, height=2.05, stroke_color=CIZGI, stroke_width=3, fill_color="#111D35", fill_opacity=1).move_to([0, y, 0])
        n = yazi(no, 50, SOLUK, True).move_to(k.get_left() + RIGHT * .7)
        d = VGroup(*[yazi(s, 32, font=DIZE) for s in dizeler]).arrange(DOWN, buff=.24, aligned_edge=LEFT).move_to(k).align_to(k, LEFT).shift(RIGHT * 1.4)
        g = VGroup(k, n, d); g.kutu, g.no, g.dize = k, n, d; return g

    def construct(self):
        # "Bu iki beyitten biri Yunus Emre'nin divanından. Öteki yapay zekânın."   İlk karede soru ve beyitler hazır.
        s1, s2 = yazi("Biri Yunus Emre.", 46, CEKIRDEK, True), yazi("Biri yapay zekâ.", 46, KIRMIZI, True)
        soru = VGroup(s1, s2).arrange(RIGHT, buff=.5).move_to([0, 2.95, 0]); s2.shift(UP * (s1[0].get_bottom()[1] - s2[0].get_bottom()[1]))
        a, b = self.kart("1", SAHTE, .95), self.kart("2", GERCEK, -1.5); self.add(soru, a, b)
        self.play(Indicate(s1, 1.08, CEKIRDEK), run_time=1.2); self.kadar(2.6); self.play(Indicate(s2, 1.08, KIRMIZI), run_time=1.2); self.kadar(4.5)

        # Beyitler okunuyor
        yak = lambda k: k.kutu.animate.set_stroke(METIN, 5); son = lambda k: k.kutu.animate.set_stroke(CIZGI, 3)
        self.play(yak(a), b.dize.animate.set_opacity(.3), run_time=.4); self.kadar(11)
        self.play(son(a), yak(b), a.dize.animate.set_opacity(.3), b.dize.animate.set_opacity(1), run_time=.4); self.kadar(17)

        # "Hangisi?"  Üç saniye düşünme payı
        self.play(son(b), a.dize.animate.set_opacity(1), run_time=.4)
        hang = yazi("Yapay zekâ hangisi?", 40, kalin=True).move_to([0, -3.05, 0])
        sure = Line([-6.2, -3.6, 0], [6.2, -3.6, 0], color=METIN, stroke_width=8)
        self.play(FadeIn(hang), FadeIn(sure), run_time=.3); self.play(sure.animate.put_start_and_end_on([-6.2, -3.6, 0], [-6.19, -3.6, 0]), run_time=3.2, rate_func=linear)
        self.remove(sure); self.kadar(21)

        # "Birinciyi yapay zekâ yazdı."
        dt = VGroup(yazi("YAPAY ZEKÂ", 25, KIRMIZI, True), yazi("YAZDI", 25, KIRMIZI, True)).arrange(DOWN, buff=.12)
        dk = RoundedRectangle(corner_radius=.1, width=dt.width + .35, height=dt.height + .35, stroke_color=KIRMIZI, stroke_width=6, fill_color=ZEMIN, fill_opacity=.95)
        damga = VGroup(dk, dt).rotate(8 * DEGREES).move_to([5.0, .95, 0])
        self.play(FadeIn(damga, scale=2.2, rate_func=rate_functions.ease_in_quad), a.kutu.animate.set_stroke(KIRMIZI, 5), FadeOut(hang), run_time=.3)
        self.play(a.dize.animate.set_opacity(.55), run_time=.5); self.kadar(24)

        # "Çuvaldızlı olan, Yunus Emre'nin."
        ye = VGroup(yazi("Yunus", 27, CEKIRDEK, True), yazi("Emre", 27, CEKIRDEK, True)).arrange(DOWN, buff=.12).move_to([5.35, -1.5, 0])
        asl = VGroup(yazi("Divandaki hâli: “Konya menâresini göresin bir çuvalduz”", 26, SOLUK, font=DIZE), yazi("Gölpınarlı 1943, Timurtaş ve Tatcı neşirlerinde var", 21, SOLUK)).arrange(DOWN, buff=.18).move_to([0, -3.2, 0])
        self.play(b.kutu.animate.set_stroke(CEKIRDEK, 5), FadeIn(ye, shift=LEFT * .2), FadeIn(asl), run_time=.5); self.kadar(27.3)

        # "Peki bu? Şol cennetin ırmakları, akar Allah deyu deyu."
        self.play(FadeOut(VGroup(soru, a, b, damga, ye, asl)), run_time=.4)
        peki = yazi("Peki bu?", 46, SOLUK, True).move_to([0, 2.3, 0]); self.play(FadeIn(peki), run_time=.3); self.kadar(29)
        il = VGroup(yazi("Şol cennetin ırmakları", 62, font=DIZE), yazi("Akar Allah deyu deyu", 62, font=DIZE)).arrange(DOWN, buff=.4).move_to([0, .5, 0])
        self.play(AddTextLetterByLetter(il[0], time_per_char=.06)); self.kadar(31.2); self.play(AddTextLetterByLetter(il[1], time_per_char=.06)); self.kadar(33.8)

        # "Bunu bilmeyen yok: Yunus Emre."   "Emin misin?"
        im = yazi("Yunus Emre", 44, CEKIRDEK, True).move_to([0, -1.5, 0]); self.play(FadeIn(im, shift=UP * .15), run_time=.5); self.kadar(37)
        em = yazi("Emin misin?", 46, DIS, True).move_to(peki)
        self.play(FadeOut(peki), run_time=.2); self.play(FadeIn(em), run_time=.3); self.kadar(39)

        # "1948'de Abdülbaki Gölpınarlı bu ilahiyi başka Yunusların şiirleri arasına koydu."
        ustu = Line(im.get_left() + LEFT * .2, im.get_right() + RIGHT * .2, color=DIS, stroke_width=7)
        g = VGroup(yazi("Gölpınarlı, 1948, s. 477:", 30, SOLUK), yazi("“diğer Yunusların şiirleri”", 38, DIS, font=DIZE)).arrange(RIGHT, buff=.35).move_to([0, -2.6, 0])
        self.kadar(41); self.play(Create(ustu), im.animate.set_opacity(.4), run_time=.5); self.play(FadeIn(g, shift=UP * .15), run_time=.6); self.kadar(45)

        # "Yunus adına kayıtlı binden fazla şiir var. Timurtaş'a göre ancak 300-350 kadarı gerçekten onun. Gerisi kimin?"  (kaynak: TEİS)
        self.play(FadeOut(VGroup(em, il, im, ustu, g)), run_time=.4)
        nk = VGroup(*[Dot(radius=.07, color=METIN) for _ in range(1000)]).arrange_in_grid(20, 50, buff=.095).move_to([0, .1, 0])
        t350 = yazi("Yunus adına 1000’den fazla şiir", 50, kalin=True).move_to([0, 2.9, 0]); self.play(FadeIn(nk), FadeIn(t350), run_time=1.3); self.kadar(48.2)
        sec = set(np.random.default_rng(7).choice(1000, 350, replace=False).tolist()); oz = VGroup(*[nk[i] for i in range(1000) if i in sec]); ge = VGroup(*[nk[i] for i in range(1000) if i not in sec])
        t115 = yazi("Timurtaş: 300-350’si onun", 38, CEKIRDEK, True).move_to([-2.9, -2.8, 0]); t235 = yazi("Gerisi kimin?", 38, SOLUK, True).move_to([3.7, -2.8, 0])
        self.play(oz.animate.set_color(CEKIRDEK), ge.animate.set_opacity(.3), FadeIn(t115), run_time=.9); self.kadar(51.5); self.play(FadeIn(t235), run_time=.4); self.kadar(53)

        # "Bu soruyu bilgisayara sordum. Bir fark buldu. Sonra o farkın beni kandırıp kandırmadığına baktım."
        def halka(m, r0, r1):
            f = np.pi * (3 - 5 ** .5); n = len(m)
            return [m[i].animate.move_to([-3.7 + np.cos(i * f) * r, np.sin(i * f) * r, 0]) for i in range(n) for r in [np.sqrt(r0 ** 2 + (r1 ** 2 - r0 ** 2) * (i + .5) / n)]]
        self.play(FadeOut(VGroup(t350, t115, t235)), run_time=.3)
        self.play(*halka(oz, 0, 1.45), *[x.set_opacity(.9).set_color(DIS) for x in halka(ge, 2.0, 3.1)], run_time=1.8)
        bas = VGroup(yazi("Kaç Yunus", 84, kalin=True), yazi("vardı?", 84, kalin=True)).arrange(DOWN, buff=.3, aligned_edge=LEFT).move_to([3.4, 0, 0])
        self.play(FadeIn(bas, shift=UP * .2), run_time=.8); self.kadar(59.4); self.play(FadeOut(nk), FadeOut(bas), run_time=.6)
