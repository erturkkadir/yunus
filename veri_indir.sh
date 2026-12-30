#!/usr/bin/env bash
# Metinleri herkese açık depolardan indirir. Bu depoya şiir metni konmadı: çevriyazıların hakkı sahiplerinde olabilir.
set -e
mkdir -p ham && cd ham
indir() { [ -d "$2" ] || git clone -q --depth 1 ${3:+--filter=blob:none --sparse} "https://github.com/$1" "$2"; }
indir bitig/turkbitig turkbitig seyrek && git -C turkbitig sparse-checkout set yunus-emre
indir abdullatifkaban/Yunus_Emre_Siir golpinarli
indir dikeckaan/kindle-apps vikikaynak seyrek && git -C vikikaynak sparse-checkout set apps/siir
mkdir -p frekans && [ -f frekans/tr_50k.txt ] || curl -fsSL -o frekans/tr_50k.txt https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/tr/tr_50k.txt   # bugünkü Türkçe, 11_saat.py için
echo "Tamam: ham/ klasörü hazır. Şimdi: python3 1_veri.py"
