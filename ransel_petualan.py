def hapsuItem(ransel, n, pos):
    if pos < 0 or pos >= n:
        return ("data ini tidak valid!")
    
    pergeseran = n - pos - 1
    for i in range(pos, n-1):
        ransel[i] = ransel [i+1]
    
    ransel.pop()

    panjang_list = n-1

    return ransel, panjang_list, pergeseran

ransel = ['Tali', 'Obor', 'Pisau', 'Makanan', 'Peta']
n = len(ransel)
pos = 2

hasil, panjang_list, pergeseran = hapsuItem(ransel, n, pos)

print(f"kotak setelah dihapus: {hasil}")
print(f"panjang baru: {panjang_list}")
print(f"jumlah pergeseran: {pergeseran}")
