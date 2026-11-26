kelas = input().split()
pengumpulan = input().split()

pengumpulan = set(pengumpulan)
belum_mengumpulkan = set(kelas) - pengumpulan

print("Submitted:", len(pengumpulan), "students")
print("Not submitted:", len(belum_mengumpulkan), "students")

for nomor in kelas:
    if nomor not in pengumpulan:
        print(nomor)
        