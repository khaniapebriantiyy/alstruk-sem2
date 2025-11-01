def hapusKotak(arr, n, pos):
    pergeseran = 0

    if pos < 0 or pos >= n :
        return arr, n, pergeseran
    
    for i in range(pos, n-1):
        arr[i] = arr[i+1]
        pergeseran += 1
    
    arr.pop()

    panjang_baru = n - 1
    return panjang_baru, arr, pergeseran

arr = [50,20,30,40]
n = len(arr)
pos = 1
hasil, panjang_baru, jumlah_pergeseran = hapusKotak(arr, n, pos)

print(f"kotak setelh dihapus: ", panjang_baru)
print(f"panjang baru: ", hasil)
print(f"jumlah pergeseran: ", jumlah_pergeseran)


