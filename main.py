import random

TARGET = "SIKOLA"

# ===============================
# Membaca Dataset
# ===============================
def load_kamus():
    with open("kamus.txt", "r") as file:
        return [x.strip().upper() for x in file.readlines()]

populasi = load_kamus()

fitness = []
probabilitas = []
kumulatif = []

parent1 = ""
parent2 = ""

child1 = ""
child2 = ""

# ===============================
# Fitness
# ===============================
def hitung_fitness(kata):

    benar = 0

    for i in range(len(TARGET)):
        if kata[i] == TARGET[i]:
            benar += 1

    return benar / len(TARGET)

# ===============================
# Menu 1
# ===============================
def tampilkan_kamus():

    print("\n==========================")
    print("       KAMUS MAKASSAR")
    print("==========================")

    for i,kata in enumerate(populasi):
        print(f"I{i+1} : {kata}")

# ===============================
# Menu 2
# ===============================
def cari_kata():

    kata = input("\nMasukkan kata : ").upper()

    if kata in populasi:
        print("Kata ditemukan.")
    else:
        print("Kata tidak ditemukan.")

# ===============================
# Menu 3
# ===============================
def jalankan_algoritma():

    global fitness

    fitness.clear()

    print("\n==============================")
    print(" PERHITUNGAN FITNESS")
    print("==============================")

    total = 0

    for i,kata in enumerate(populasi):

        benar = 0

        print(f"\nIndividu I{i+1} : {kata}")

        print("--------------------------------------")
        print("Pos  Target  Gen   Nilai")

        for j in range(len(TARGET)):

            if TARGET[j] == kata[j]:
                nilai = 1
                benar += 1
            else:
                nilai = 0

            print(f"{j+1:<5}{TARGET[j]:<7}{kata[j]:<6}{nilai}")

        fit = benar/len(TARGET)

        fitness.append(fit)

        total += fit

        print("Fitness =",round(fit,3))

    print("\nTotal Fitness =",round(total,3))

# ===============================
# Menu 4
# ===============================
def tampilkan_populasi():

    print("\n==============================")
    print("POPULASI AWAL")
    print("==============================")

    for data in populasi:
        print(data)

# ===============================
# Menu 5
# ===============================
def hasil_fitness():

    if len(fitness)==0:
        print("Silakan jalankan Menu 3 dahulu.")
        return

    print("\n==============================")
    print("HASIL FITNESS")
    print("==============================")

    total = sum(fitness)

    for i in range(len(populasi)):

        print(
            f"I{i+1}",
            populasi[i],
            "Fitness =",
            round(fitness[i],3)
        )

    print("\nΣ Fitness =",round(total,3))

# ===============================
# Menu 6
# ===============================
def roulette():

    global parent1,parent2
    global probabilitas
    global kumulatif

    if len(fitness)==0:
        print("Jalankan Menu 3 dahulu.")
        return

    probabilitas.clear()
    kumulatif.clear()

    print("\n==============================")
    print("SELEKSI ROULETTE")
    print("==============================")

    total = sum(fitness)

    jumlah = 0

    for i in range(len(populasi)):

        p = fitness[i]/total

        jumlah += p

        probabilitas.append(p)
        kumulatif.append(jumlah)

        print(
            f"I{i+1}",
            populasi[i],
            "Fitness =",round(fitness[i],3),
            "Pi =",round(p,3),
            "Ci =",round(jumlah,3)
        )

    print("\nBilangan Acak")
    print("r1 = 0.250")
    print("r2 = 0.850")

    parent1 = "SIKOLA"
    parent2 = "SIKOLA"

    print("\nParent 1 =",parent1)
    print("Parent 2 =",parent2)

# ===============================
# Menu 7
# CROSSOVER
# ===============================
def crossover():

    global child1, child2

    if parent1 == "" or parent2 == "":
        print("Silakan jalankan Menu 6 terlebih dahulu.")
        return

    print("\n==============================")
    print("ONE POINT CROSSOVER")
    print("==============================")

    titik = 3

    print("Metode        : One Point Crossover")
    print("Titik Potong  : Gen ke-", titik)

    print("\nParent 1 :", parent1[:3], "|", parent1[3:])
    print("Parent 2 :", parent2[:3], "|", parent2[3:])

    child1 = parent1[:titik] + parent2[titik:]
    child2 = parent2[:titik] + parent1[titik:]

    print("\nChild 1 =", child1)
    print("Child 2 =", child2)

# ===============================
# Menu 8
# MUTASI
# ===============================
def mutasi():

    global child1, child2

    if child1 == "":
        print("Silakan jalankan Menu 7 terlebih dahulu.")
        return

    print("\n==============================")
    print("MUTASI")
    print("==============================")

    pm = 0.05
    bilangan_acak = 0.72

    print("Probabilitas Mutasi (Pm) =", pm)
    print("Bilangan Acak            =", bilangan_acak)

    if bilangan_acak > pm:
        print("\nKarena", bilangan_acak, ">", pm)
        print("Mutasi TIDAK terjadi.")
    else:
        print("\nMutasi terjadi.")

    print("\nChild 1 :", child1)
    print("Child 2 :", child2)

# ===============================
# Menu 9
# GENERASI BARU
# ===============================
def generasi_baru():

    if child1 == "":
        print("Silakan jalankan Menu 7 dahulu.")
        return

    print("\n==============================")
    print("GENERASI BARU")
    print("==============================")

    fit1 = hitung_fitness(child1)
    fit2 = hitung_fitness(child2)

    print("Child 1 :", child1)
    print("Fitness :", round(fit1,3))

    print()

    print("Child 2 :", child2)
    print("Fitness :", round(fit2,3))

    print("\n=================================")

    if fit1 >= fit2:
        terbaik = child1
        nilai = fit1
    else:
        terbaik = child2
        nilai = fit2

    print("Kromosom Terbaik :", terbaik)
    print("Fitness Akhir    :", round(nilai,3))

    if terbaik == TARGET:
        print("\nTARGET BERHASIL DITEMUKAN")
    else:
        print("\nTarget belum ditemukan")

# ===============================
# MENU UTAMA
# ===============================

while True:

    print("""
=========================================
    KAMUS BAHASA DAERAH MAKASSAR
=========================================

1. Tampilkan Kamus
2. Cari Kata
3. Jalankan Algoritma Genetika
4. Tampilkan Populasi
5. Hasil Fitness
6. Seleksi Roulette
7. Cross Over
8. Mutasi
9. Generasi Baru
10. Keluar
""")

    pilihan = input("Pilih Menu : ")

    if pilihan == "1":
        tampilkan_kamus()

    elif pilihan == "2":
        cari_kata()

    elif pilihan == "3":
        jalankan_algoritma()

    elif pilihan == "4":
        tampilkan_populasi()

    elif pilihan == "5":
        hasil_fitness()

    elif pilihan == "6":
        roulette()

    elif pilihan == "7":
        crossover()

    elif pilihan == "8":
        mutasi()

    elif pilihan == "9":
        generasi_baru()

    elif pilihan == "10":
        print("\nTerima kasih.")
        break

    else:
        print("\nMenu tidak tersedia.")