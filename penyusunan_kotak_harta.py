def hapus_kotak(arr, n, pos):
    pergeseran = 0 

    if pos < 0 or pos >= n:
        return arr, n, pergeseran 

    for i in range(pos, n - 1): 
        arr[i] = arr[i + 1]
        pergeseran += 1

    arr.pop()  

    panjang_baru = n - 1
    return arr, panjang_baru, pergeseran 

arr = [50, 20, 30, 40]
n = len(arr)
pos = 1
hasil, panjang_baru, jumlah_pergeseran = hapus_kotak(arr, n, pos)

print("Kotak setelah dihapus:", hasil)
print("Panjang baru:", panjang_baru)
print("Jumlah pergeseran:", jumlah_pergeseran)
