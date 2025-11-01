def cariPeti(arr, n):
    nilai_maks = [0]
    indeks_maks = 0

    for i in range (1, n):
        if arr[i] > n :
            nilai_maks = arr[i]
            indeks_maks = i
    return nilai_maks, indeks_maks

arr = [10, 30, 20, 30, 15]
n = len(arr)

nilai_maks, indeks_maks = cariPeti(arr, n)
print(f"nilai terbesar : {nilai_maks}")
print(f"indeks berapa : {indeks_maks}")
