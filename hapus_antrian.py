def hapusAntrian(antrian, n, pos):
    if pos < 0 or pos >= n :
        return ("ini tidak valid!")
    
    pergeseran = n - pos - 1

    for i in range(pos, n-1):
        antrian[i] = antrian[i+1]
    
    antrian.pop()

    panjang_list = n-1
    return antrian, panjang_list, pergeseran

antrian = ['Andi', 'Budi', 'Citra', 'Dewi', 'Eko']
n = len(antrian)
pos = 2

hasil, panjang_list, pergeseran = hapusAntrian(antrian, n, pos)
print(f"antrian terbaru: {hasil}")
print(f"panjang antrian terbaru: {panjang_list}")
print(f"jumlah pergeseran antrian: {pergeseran}")