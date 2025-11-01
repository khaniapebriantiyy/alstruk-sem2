def cari_peti_terbaik(emas, racun, n):
    skor_peti = emas[0]/ racun[0]
    indeks_emas = 0

    for i in range(1, n):
        skor = emas[i] / racun[i]
        if skor > skor_peti :
            skor = skor_peti
            indeks_emas = i
    return skor_peti, indeks_emas

emas = [40, 50, 60, 100]
racun = [4, 5, 10, 20]
n = len(emas)

skor_peti, indeks_emas = cari_peti_terbaik(emas, racun, n)

print(f"skor_maksimum: {skor_peti}")
print(f"indeks peti terbaik: {indeks_emas}")
