def cari_nilai_terbesar(data, n):
    nilaiTerbesar_baru = data[0]
    indexNilaiTerbesar_baru = 0

    for i in range(1, n):
        if data[i] > nilaiTerbesar_baru :
            nilaiTerbesar_baru = data[i]
            indexNilaiTerbesar_baru = i
    return nilaiTerbesar_baru, indexNilaiTerbesar_baru

data = [10,20,30,80,50]
n = len(data)
nilaiTerbesar_baru, indexNilaiTerbesar_baru = cari_nilai_terbesar(data, n) 

print(f"Nilai emas terbesar: {nilaiTerbesar_baru}")
print(f"Index Peti: {indexNilaiTerbesar_baru}")
