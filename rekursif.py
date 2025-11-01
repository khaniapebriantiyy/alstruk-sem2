#khania 2403010177
def faktorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * faktorial(n - 1)

angka = 3
print(f"Faktorial dari {angka} adalah {faktorial(angka)}")
