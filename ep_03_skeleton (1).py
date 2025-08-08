"""
Sandbox IT HSI - Django

Latihan Melengkapi Program
Materi yang digunakan:
a. String
b. If - Else
c. While
d. For
e. List
f. Dictionary (detail akan dijelaskan di pertemuan ke-3)

Pertanyaan di Evaluasi Pekanan Ke-3, akan mengambil dari latihan ini
"""

#Input: Artikel dari https://sandbox.hsi.id/
"""
Apa itu Sandbox IT HSI?

Sandbox IT HSI adalah program peningkatan kemampuan bidang IT yang disiapkan oleh Divisi IT HSI AbdullahRoy dalam rangka menyiapkan talenta digital untuk membantu pengembangan dakwah Yayasan HSI AbdullahRoy secara khusus, dan dakwah islam di bidang IT secara umum.


Tahun 2025 menjadi tahun ke-4 penyelenggaraan program Sandbox, dimana para alumni programnya sudah berkontribusi pada projek-projek HSI Edu, HSI Sakinah, HSI BMT (Koperasi Syariah), HSI Berbagi. Para alumni juga bekerja di projek-projek IT di luar HSI.


Semoga ilmu IT yang didapat dari peningkatan skill bersama program Sandbox IT HSI dapat bermanfaat untuk mencari penghidupan di dunia, sekaligus mengharap pahala akhirat.
"""

# 1. Membuat string artikel (lengkapi code di bawah)
# Petunjuk: Gunakan string literal
#----------------
str_artikel = """Apa itu Sandbox IT HSI ? 
 Sandbox IT HSI adalah program peningkatan kemampuan bidang IT yang disiapkan oleh Divisi IT HSI AbdullahRoy dalam rangka menyiapkan talenta digital untuk membantu pengembangan dakwah Yayasan HSI AbdullahRoy secara khusus, dan dakwah islam di bidang IT secara umum.
Tahun 2025 menjadi tahun ke-4 penyelenggaraan program Sandbox, dimana para alumni programnya sudah berkontribusi pada projek-projek HSI Edu, HSI Sakinah, HSI BMT (Koperasi Syariah), HSI Berbagi. Para alumni juga bekerja di projek-projek IT di luar HSI.
Semoga ilmu IT yang didapat dari peningkatan skill bersama program Sandbox IT HSI dapat bermanfaat untuk mencari penghidupan di dunia, sekaligus mengharap pahala akhirat."""

#----------------

# 2. Menghapus karakter menggunakan fungsi replace
# a. Karakter ? --> ""
# b. Karakter , --> ""
# c. Karakter . --> ""
# d. Karakter - --> " "
# Lengkapi code dibawah
# Petunjuk = Gunakan fungsi replace
#----------------
str_artikel_clean = str_artikel.replace("?", "").replace(",", "").replace(".", "").replace("-", " ")

#----------------
# 3. Membuat list dari str_artikel_clean dimana setiap index adalah 1 baris
# Lengkapi code dibawah
# Petunjuk: Gunakan fungsi split
#list_artikel = str_artikel_clean.splitlines()

#----------------
list_artikel = str_artikel_clean.split()
#----------------
panjang_list_artikel = len(list_artikel)
print(f"Panjang list artikel --> {panjang_list_artikel}")

index = 0
while (index < panjang_list_artikel):
    print(f"Kalimat ke-{index} --> {list_artikel[index]}")
    index += 1

"""
Petunjuk: Outpunya seperti dibawah
Panjang list artikel --> 9
Kalimat 0 --> Apa itu Sandbox IT HSI
Kalimat 1 -->
dst
"""
list_artikel = str_artikel_clean.splitlines()


# 4. Membuat list baru yang tidak berisi kalimat kosong (lengkapi code dibawah)
# Petunjuk: Gunakan fungsi pengecekan string
#list_artikel_baru = []

list_artikel_baru = []
for kalimat in list_artikel:
    if kalimat.strip():  # Mengecek jika kalimat tidak kosong
        list_artikel_baru.append(kalimat.strip())

#----------------

panjang_list_artikel_baru = len(list_artikel_baru)
print(f"Panjang list artikel baru --> {panjang_list_artikel_baru}")

index = 0
while (index < panjang_list_artikel_baru):
    print(f"Kalimat ke-{index} --> {list_artikel_baru[index]}")
    index += 1

"""
Petunjuk: Outputnya seperti dibawah
Panjang list artikel baru --> 4
Kalimat 0 --> Apa itu Sandbox IT HSI
Kalimat 1 --> Sandbox IT HSI adalah program peningkatan kemampuan bidang IT yang disiapkan oleh Divisi IT HSI AbdullahRoy dalam rangka menyiapkan talenta digital untuk membantu pengembangan dakwah Yayasan HSI AbdullahRoy secara khusus dan dakwah islam di bidang IT secara umum
dst
"""

# 5. Menggabungkan semua kalimat menjadi 1 kalimat (lengkapi code dibawah)
# Petunjuk:
# a. Jika panjang kalimat baru = 0 maka tidak perlu ditambah spasi (" ") sebelum ditambahkan dengan kalimat berikutnya
# b. Jika panjang kalimat baru > 0 maka ditambah spasi (" ") sebelum ditambahkan dengan kalimat berikutnya
#----------------

str_artikel_baru = ""
for kalimat in list_artikel_baru:
    if len(str_artikel_baru) > 0:
        str_artikel_baru += " " + kalimat
    else:
        str_artikel_baru += kalimat
print(f"Artikel baru adalah:\n{str_artikel_baru}")


"""
Petunjuk: Outputnya seperti dibawah 
Artikel baru adalah
Apa itu Sandbox IT HSI Sandbox IT HSI adalah program peningkatan kemampuan bidang IT yang disiapkan oleh Divisi IT HSI AbdullahRoy dalam rangka menyiapkan talenta digital untuk membantu pengembangan dakwah Yayasan HSI AbdullahRoy secara khusus dan dakwah islam di bidang IT secara umum Tahun 2025 menjadi tahun ke 4 penyelenggaraan program Sandbox dimana para alumni programnya sudah berkontribusi pada projek projek HSI Edu HSI Sakinah HSI BMT Koperasi Syariah HSI Berbagi Para alumni juga bekerja di projek projek IT di luar HSI Semoga ilmu IT yang didapat dari peningkatan skill bersama program Sandbox IT HSI dapat bermanfaat untuk mencari penghidupan di dunia sekaligus mengharap pahala akhirat
"""

# 6. Membuat list dari artikel yang baru yang berisi tiap kata dari kalimat hasil #5 (lengkapi code dibawah)
# Petunjuk:
# a. Gunakan fungsi split
# b. Lakukan pengurutan dengan fungsi sort
#----------------

list_artikel_bersih = str_artikel_baru.split()
list_artikel_bersih.sort()
print(f"List artikel bersih sorted adalah {list_artikel_bersih}")

#----------------


"""
Petunjuk: Outputnya seperti dibawah
List artikel bersih sorted adalah
['2025', '4', 'AbdullahRoy', 'AbdullahRoy', 'Apa', 'BMT', 'Berbagi', 'Divisi', 'Edu', 'HSI', 'HSI', 'HSI', 'HSI', 'HSI', 'HSI', 'HSI', 'HSI', 'HSI', 'HSI', 'IT', 'IT', 'IT', 'IT', 'IT', 'IT', 'IT', 'IT', 'Koperasi', 'Para', 'Sakinah', 'Sandbox', 'Sandbox', 'Sandbox', 'Sandbox', 'Semoga', 'Syariah', 'Tahun', 'Yayasan', 'adalah', 'akhirat', 'alumni', 'alumni', 'bekerja', 'berkontribusi', 'bermanfaat', 'bersama', 'bidang', 'bidang', 'dakwah', 'dakwah', 'dalam', 'dan', 'dapat', 'dari', 'di', 'di', 'di', 'di', 'didapat', 'digital', 'dimana', 'disiapkan', 'dunia', 'ilmu', 'islam', 'itu', 'juga', 'ke', 'kemampuan', 'khusus', 'luar', 'membantu', 'mencari', 'mengharap', 'menjadi', 'menyiapkan', 'oleh', 'pada', 'pahala', 'para', 'pengembangan', 'penghidupan', 'peningkatan', 'peningkatan', 'penyelenggaraan', 'program', 'program', 'program', 'programnya', 'projek', 'projek', 'projek', 'projek', 'rangka', 'secara', 'secara', 'sekaligus', 'skill', 'sudah', 'tahun', 'talenta', 'umum', 'untuk', 'untuk', 'yang', 'yang']
"""

# 7. Menghitung jumlah kata dan hasilnya ditammbahkan ke dictionary jumlah_kata (lengkapi code dibawah)
# Petunjuk:
# a. Jika katanya sudah ada di dictionary jumlah_kata, maka value atau nilai ditambah 1
# b. Jika katanya belum ada di dictionary jumlah_kata, maka value atau nilai = 1
#----------------

jumlah_kata = {}
for kata in list_artikel_bersih:
    if kata in jumlah_kata:
        jumlah_kata[kata] += 1
    else:
        jumlah_kata[kata] = 1
print(f"\nKata dan jumlahnya adalah\n{jumlah_kata}")
#----------------

"""
Petunjuk: Outputnya seperti dibawah
Kata dan jumlahnya adalah
{'2025': 1, '4': 1, 'AbdullahRoy': 2, 'Apa': 1, 'BMT': 1, 'Berbagi': 1, 'Divisi': 1, 'Edu': 1, 'HSI': 10, 'IT': 8, 'Koperasi': 1, 'Para': 1, 'Sakinah': 1, 'Sandbox': 4, 'Semoga': 1, 'Syariah': 1, 'Tahun': 1, 'Yayasan': 1, 'adalah': 1, 'akhirat': 1, 'alumni': 2, 'bekerja': 1, 'berkontribusi': 1, 'bermanfaat': 1, 'bersama': 1, 'bidang': 2, 'dakwah': 2, 'dalam': 1, 'dan': 1, 'dapat': 1, 'dari': 1, 'di': 4, 'didapat': 1, 'digital': 1, 'dimana': 1, 'disiapkan': 1, 'dunia': 1, 'ilmu': 1, 'islam': 1, 'itu': 1, 'juga': 1, 'ke': 1, 'kemampuan': 1, 'khusus': 1, 'luar': 1, 'membantu': 1, 'mencari': 1, 'mengharap': 1, 'menjadi': 1, 'menyiapkan': 1, 'oleh': 1, 'pada': 1, 'pahala': 1, 'para': 1, 'pengembangan': 1, 'penghidupan': 1, 'peningkatan': 2, 'penyelenggaraan': 1, 'program': 3, 'programnya': 1, 'projek': 4, 'rangka': 1, 'secara': 2, 'sekaligus': 1, 'skill': 1, 'sudah': 1, 'tahun': 1, 'talenta': 1, 'umum': 1, 'untuk': 2, 'yang': 2}
"""

# 8. Sorting kata berdasarkan jumlah kata dari paling banyak ke paling sedikit
jumlah_kata_sorted = dict(sorted(jumlah_kata.items(), key=lambda item: item[1], reverse=True))
print(f"\nKata dan jumlahnya sorted adalah\n{jumlah_kata_sorted}")



"""
Output:
Kata dan jumlahnya sorted adalah
{'HSI': 10, 'IT': 8, 'Sandbox': 4, 'di': 4, 'projek': 4, 'program': 3, 'AbdullahRoy': 2, 'alumni': 2, 'bidang': 2, 'dakwah': 2, 'peningkatan': 2, 'secara': 2, 'untuk': 2, 'yang': 2, '2025': 1, '4': 1, 'Apa': 1, 'BMT': 1, 'Berbagi': 1, 'Divisi': 1, 'Edu': 1, 'Koperasi': 1, 'Para': 1, 'Sakinah': 1, 'Semoga': 1, 'Syariah': 1, 'Tahun': 1, 'Yayasan': 1, 'adalah': 1, 'akhirat': 1, 'bekerja': 1, 'berkontribusi': 1, 'bermanfaat': 1, 'bersama': 1, 'dalam': 1, 'dan': 1, 'dapat': 1, 'dari': 1, 'didapat': 1, 'digital': 1, 'dimana': 1, 'disiapkan': 1, 'dunia': 1, 'ilmu': 1, 'islam': 1, 'itu': 1, 'juga': 1, 'ke': 1, 'kemampuan': 1, 'khusus': 1, 'luar': 1, 'membantu': 1, 'mencari': 1, 'mengharap': 1, 'menjadi': 1, 'menyiapkan': 1, 'oleh': 1, 'pada': 1, 'pahala': 1, 'para': 1, 'pengembangan': 1, 'penghidupan': 1, 'penyelenggaraan': 1, 'programnya': 1, 'rangka': 1, 'sekaligus': 1, 'skill': 1, 'sudah': 1, 'tahun': 1, 'talenta': 1, 'umum': 1}
"""

# 9. Format print dengan output sebagai berikut (lengkapi code dibawah)
"""
---------------------------------
| No | Kata            | Jumlah |
---------------------------------
|  1 | HSI             |     10 |
---------------------------------
|  2 | IT              |      8 |
---------------------------------
|  3 | Sandbox         |      4 |
---------------------------------
|  4 | di              |      4 |
---------------------------------
|  5 | projek          |      4 |
---------------------------------
|  6 | program         |      3 |
---------------------------------
dst
"""
# Petunjuk: Gunakan format string
# a. kata = kata
# b. jumlah = jumlah kata
# c. panjang no = 3
# d. panjang kata = 15
# e. panjang jumlah = 6
# f. Print header sebelum loop
#----------------

print("\n---------------------------------")
print("| No | Kata            | Jumlah |")
print("---------------------------------")
no = 1
for kata, jumlah in jumlah_kata_sorted.items():
    print(f"| {no:<3} | {kata:<15} | {jumlah:>6} |")
    print("---------------------------------")
    no += 1
#----------------
