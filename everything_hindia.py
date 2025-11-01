import time
from threading import Thread, Lock
import sys

lock = Lock()

def animate_text(text, delay=0.1):
    with lock:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

def sing_lyric(lyric, delay, speed):
    time.sleep(delay)
    animate_text(lyric, speed)

def sing_song():
    lyrics = [
        ("\nkita saling bantu", 0.01),
        ("melepas perasaan", 0.01),
        ("tinggi ke angkasa", 0.05),
        ("\nmenantang dunia", 0.),
        ("merayakan muda", 0.),
        ("tuk satu jam saja", 0.),
        ("kita hampir mati", 0.),
        ("dan kau selamatkan aku", 0.),
        ("\ndan ku menyelamatkanmu", 0.),
        ("dan sekarang aku tahu", 0),
        ("cerita kitaa", 0.),
        ("tak jauh berbeda", 0.),
    ]
    delays = [1.5, 6.0, 9.0, 11.0, 15.0, 17.0, 19.0, 23.0, 25.0, 28.5, 33.0, 36.0]
    
    threads = []
    for i in range(len(lyrics)):
        lyric, speed = lyrics[i]
        t = Thread(target=sing_lyric, args=(lyric, delays[i], speed))
        threads.append(t)
        t.start()
    for thread in threads:
        thread.join()

sing_song()