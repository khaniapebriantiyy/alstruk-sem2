import sys
import time 

def lirik_jalan():
    lirik = [
        ("\nJangan salahkan faham ku kini tertuju oh", 0.032),
        ("Siapa yang tahu", 0.031),
        ("Siapa yang mau", 0.031),
        ("Kau di sana", 0.031),
        ("Aku diseberang mu\n", 0.031),
        ("cerita kita sulit dicerna", 0.030),
        ("Tak lagi sama", 0.030),
        ("Cara berdoa\n", 0.030),
        ("Cerita kita sulit diterka", 0.030),
        ("Tak lagi sama", 0.030),
        ("Arah kiblatnya", 0.030),
    ]

    # Sinkronisasi berdasarkan durasi vokal dari MP3 (~42 detik bagian vokal)
    delay = [
        1.6,  # setelah baris 1
        1.1,  # setelah baris 2
        1.1,  # setelah baris 3
        0.9,  # setelah baris 4
        1.5,  # setelah baris 5
        1.6,  # setelah baris 6
        1.2,  # setelah baris 7
        1.0,  # setelah baris 8
        1.5,  # setelah baris 9
        1.2,  # setelah baris 10
        2.0,  # setelah baris 11 (akhir)
    ]
    for i, (baris_lagu, delay_karakter) in enumerate(lirik):
        for karakter in baris_lagu:
            print(karakter, end='')
            sys.stdout.flush()
            time.sleep(delay_karakter)
        time.sleep(delay[i])
        print('')
    print("\n// code by khania")   

lirik_jalan()
