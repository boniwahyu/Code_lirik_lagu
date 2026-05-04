import sys
import time

def music_on():
    lirik = [
        ("Apa kita udahan kok kamu masih nanya", 0.1),
        ("Mendengarmu membual banyak nya nya nya nya", 0.1),
        ("Kau main belakang gak usah pakai lama", 0.1),
        ("Cuma gitu aku juga bisa", 0.1),
    ]

    delay = [0.3]

    print("\n==Closing==\n")

    for i, (baris_lagu, delay_karakter) in enumerate(lirik):
        for karakter in baris_lagu:
            print(karakter, end='')
            sys.stdout.flush()
            time.sleep(delay_karakter)

            time.sleep(0.3)

            print()

        print("// Code by Theo")

music_on()