def cari_harta_terbesar(arr, n):
    nilai_terbesar = arr [0]
    index_terbesar = 0

    for i in range (1, n):
        if arr[i] > nilai_terbesar :
            nilai_terbesar = arr[i]
            index_terbesar = i
    return nilai_terbesar, index_terbesar

arr = [10, 30, 20, 30, 15]
n = len(arr)
nilai_terbesar, index_terbesar = cari_harta_terbesar(arr, n)

print(f"Nilai emas terbesar:", nilai_terbesar)
print(f"Index Peti:", index_terbesar)
