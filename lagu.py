import sys
import time 

def lirik_jalan():
    lirik = [
        ("Kita saling bantu", 0.1),
        ("Melepas perasaan", 0.09),
        ("Tinggi ke angkasa", 0.09),
        ("Menantang dunia", 0.09),
        ("Merayakan muda", 0.09),
        ("Tuk satu jam saja", 0.09),
        ("Kita hampir mati", 0.09),
        ("Dan kauselamatkan aku", 0.09),
        ("Dan ku menyelamatkanmu", 0.09),
        ("Dan sekarang aku tahu", 0.09),
        ("Cerita kita tak jauh berbeda", 0.09),
    ]

    delay = [0.3, 0.3, 0.4, 1, 0.2, 0.4, 0.3]
    print("\nEverything U Are - Hindia")
    time.sleep(1)
    for i, (baris_lagu, delay_karakter) in enumerate(lirik):
        for karakter in baris_lagu :
            print(karakter, end='')
            sys.stdout.flush()
            time.sleep(delay_karakter)
        time.sleep(delay[i])
        print('')
    print("// code by khania")   
    
lirik_jalan()