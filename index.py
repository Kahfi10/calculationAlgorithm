import sys

def cetak_matriks(matriks, nama="Matriks"):
    """Fungsi untuk mencetak matriks dengan format yang rapi."""
    print(f"\n--- {nama} ---")
    if not matriks:
        print("[]")
        return
    for baris in matriks:
        print(" ".join(map(str, baris)))
    print("------------")

def perkalian_matriks():
    """Fungsi untuk mengalikan dua buah matriks."""
    print("\n=== Perkalian Dua Matriks ===")
    
    try:
        # Input dimensi matriks pertama
        baris1 = int(input("Masukkan jumlah baris matriks pertama: "))
        kolom1 = int(input("Masukkan jumlah kolom matriks pertama: "))

        # Input dimensi matriks kedua
        baris2 = int(input("Masukkan jumlah baris matriks kedua: "))
        kolom2 = int(input("Masukkan jumlah kolom matriks kedua: "))

        # Syarat perkalian matriks: jumlah kolom matriks 1 harus sama dengan jumlah baris matriks 2
        if kolom1 != baris2:
            print("\n[ERROR] Perkalian matriks tidak dapat dilakukan.")
            print(f"Jumlah kolom matriks pertama ({kolom1}) harus sama dengan jumlah baris matriks kedua ({baris2}).")
            return

        # Input elemen matriks pertama
        print("\nMasukkan elemen untuk matriks pertama:")
        matriks1 = []
        for i in range(baris1):
            baris = []
            for j in range(kolom1):
                elemen = int(input(f"  Elemen baris {i+1}, kolom {j+1}: "))
                baris.append(elemen)
            matriks1.append(baris)

        # Input elemen matriks kedua
        print("\nMasukkan elemen untuk matriks kedua:")
        matriks2 = []
        for i in range(baris2):
            baris = []
            for j in range(kolom2):
                elemen = int(input(f"  Elemen baris {i+1}, kolom {j+1}: "))
                baris.append(elemen)
            matriks2.append(baris)

        # Inisialisasi matriks hasil dengan nol
        hasil = [[0 for _ in range(kolom2)] for _ in range(baris1)]

        # Proses perkalian
        for i in range(baris1):       # Iterasi melalui baris matriks1
            for j in range(kolom2):   # Iterasi melalui kolom matriks2
                for k in range(kolom1): # atau range(baris2)
                    hasil[i][j] += matriks1[i][k] * matriks2[k][j]

        # Tampilkan hasil
        cetak_matriks(matriks1, "Matriks A")
        cetak_matriks(matriks2, "Matriks B")
        cetak_matriks(hasil, "Hasil Perkalian (A x B)")

    except ValueError:
        print("\n[ERROR] Input tidak valid. Harap masukkan angka.")

def selection_sort():
    """Fungsi untuk mengurutkan daftar angka menggunakan metode Selection Sort."""
    print("\n=== Selection Sort ===")
    input_str = input("Masukkan daftar angka yang akan diurutkan (pisahkan dengan spasi): ")
    try:
        data = list(map(int, input_str.split()))
        n = len(data)
        print(f"Data sebelum diurutkan: {data}")

        # Proses sorting
        for i in range(n):
            # Cari elemen minimum di sisa daftar yang belum terurut
            indeks_min = i
            for j in range(i + 1, n):
                if data[j] < data[indeks_min]:
                    indeks_min = j
            
            # Tukar elemen minimum yang ditemukan dengan elemen pertama yang belum terurut
            data[i], data[indeks_min] = data[indeks_min], data[i]
            print(f"Langkah {i+1}: {data}")

        print(f"\nData setelah diurutkan: {data}")

    except ValueError:
        print("\n[ERROR] Input tidak valid. Harap masukkan angka yang dipisahkan spasi.")

def sequential_search():
    """Fungsi untuk mencari sebuah elemen dalam daftar menggunakan Sequential Search."""
    print("\n=== Sequential Search ===")
    input_str = input("Masukkan daftar angka (pisahkan dengan spasi): ")
    try:
        data = list(map(int, input_str.split()))
        target = int(input("Masukkan angka yang ingin dicari: "))
        
        print(f"\nMencari angka {target} dalam daftar: {data}")
        
        ditemukan = False
        for i in range(len(data)):
            if data[i] == target:
                print(f"\nAngka {target} ditemukan pada indeks ke-{i}.")
                ditemukan = True
                break # Hentikan pencarian jika sudah ditemukan
        
        if not ditemukan:
            print(f"\nAngka {target} tidak ditemukan dalam daftar.")

    except ValueError:
        print("\n[ERROR] Input tidak valid. Harap masukkan angka.")
        
def bubble_sort():
    """Fungsi untuk mengurutkan daftar angka menggunakan metode Bubble Sort."""
    print("\n=== Bubble Sort ===")
    input_str = input("Masukkan daftar angka yang akan diurutkan (pisahkan dengan spasi): ")
    try:
        data = list(map(int, input_str.split()))
        n = len(data)
        print(f"Data sebelum diurutkan: {data}")

        # Proses sorting
        for i in range(n - 1):
            # Flag untuk optimasi, jika tidak ada pertukaran, berarti list sudah urut
            terjadi_penukaran = False
            for j in range(0, n - i - 1):
                # Bandingkan elemen yang bersebelahan
                if data[j] > data[j+1]:
                    # Lakukan penukaran
                    data[j], data[j+1] = data[j+1], data[j]
                    terjadi_penukaran = True
            print(f"Langkah {i+1}: {data}")
            if not terjadi_penukaran:
                print("Tidak ada lagi penukaran, daftar sudah terurut.")
                break

        print(f"\nData setelah diurutkan: {data}")
    
    except ValueError:
        print("\n[ERROR] Input tidak valid. Harap masukkan angka yang dipisahkan spasi.")


def tampilkan_menu():
    """Menampilkan menu utama program."""
    print("\n===== PROGRAM UTAMA ALGORITMA =====")
    print("1. Perkalian Dua Matriks")
    print("2. Selection Sort")
    print("3. Sequential Search")
    print("4. Bubble Sort")
    print("5. Keluar")
    print("===================================")

# Program utama
if __name__ == "__main__":
    while True:
        tampilkan_menu()
        pilihan = input("Masukkan pilihan Anda (1-5): ")

        if pilihan == '1':
            perkalian_matriks()
        elif pilihan == '2':
            selection_sort()
        elif pilihan == '3':
            sequential_search()
        elif pilihan == '4':
            bubble_sort()
        elif pilihan == '5':
            print("\nTerima kasih telah menggunakan program ini. Sampai jumpa!")
            sys.exit()
        else:
            print("\n[ERROR] Pilihan tidak valid. Silakan masukkan angka antara 1 dan 5.")
        
        input("\nTekan Enter untuk kembali ke menu utama...")