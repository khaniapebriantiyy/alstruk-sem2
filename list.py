# import os 
# os.system("cls")
# print(f"{'PROGRAM MEGHITUNG LUAS':^40}")
# print(f"{'DAN KELILING PERSEGI PANJANG':^40}")
# print(f"{'-'*40:^40}")

# lebar = int(input("masukan nilai lebar :"))
# panjang = int(input("masukan nilai panjang :"))


# luas = panjang * lebar
# keliling = 2 * (panjang + lebar)

# print(f"hasil perhitung luas = {luas}")
# print(f"hasil perhitung keliling = {keliling}")
def header():
    import os 
    os.system("cls")
    print(f"{'PROGRAM MEGHITUNG LUAS':^40}")
    print(f"{'DAN KELILING PERSEGI PANJANG':^40}")
    print(f"{'-'*40:^40}")

def input_user():
    lebar = int(input("masukan nilai lebar :"))
    panjang = int(input("masukan nilai panjang :"))

    return lebar, panjang

def hitung_luas(lebar, panjang):
    return lebar*panjang

def hitung_keliling(lebar, panjang):
    return 2*(lebar+panjang)


while True :
    header()
    lebar,panjang = input_user()
    luas = hitung_luas(lebar, panjang)
    keliling = hitung_keliling(lebar,panjang)

    print(f"hasil perhitung luas = {luas}")
    print(f"hasil perhitung keliling = {keliling}")

    isContinue = input("apajag lanjut? (y/n)")
    if isContinue == 'n':
        break

print("program selesai, trimakasih")