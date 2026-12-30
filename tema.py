"""Videonun ortak görünümü. Renkler 3_grafik.py ile aynı: camgöbeği = çekirdek, amber = dış halka, gri = şans / sahte grup."""
from manim import *

ZEMIN, METIN, SOLUK, CIZGI = "#0B1426", "#E8EDF5", "#9FB0C8", "#24344F"
CEKIRDEK, DIS, SANS = "#2E9FC4", "#D08A1E", "#5C6F8E"
KIRMIZI = "#E5534B"   # yalnız "yapay zekâ yazdı"
YAZI, DIZE = "Inter", "Noto Serif"   # DIZE: şiir dizeleri ve başlıkları

def yazi(t, boy=30, renk=METIN, kalin=False, font=YAZI):
    # Büyük çizilip küçültülür: küçük boyda harf araları bozuluyor.
    return Text(t, font=font, font_size=96, color=renk, weight=BOLD if kalin else NORMAL).scale(boy / 96)

def vir(v, n=2):
    return f"{v:.{n}f}".replace(".", ",")
