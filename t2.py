def hapusData(data, jumlah, indeks):
    pergeseran = 0 

    if indeks < 0 or  indeks >= jumlah :
        return data, jumlah, indeks
    
    for i in range(indeks, jumlah-1):
        data[i] = data[indeks + 1]
        pergeseran += 1

    data.pop()

    panjang_list = jumlah - 1
    return data, panjang_list, pergeseran

data = [10,25,35,45,55]
jumlah = len(data)
indeks = 2

hasil, panjang_list, jumlah_pergeseran = hapusData(data, jumlah, indeks)

print(f"data list setelah dihapus: ", hasil)
print(f"panjang list terbaru: ", panjang_list)
print(f"jumlah pergeseran data: ", jumlah_pergeseran)