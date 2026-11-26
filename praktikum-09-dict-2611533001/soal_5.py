n = int(input())
kas = {}                                   # nama -> total setoran

for i in range(n):
    nama, nominal = input().split()
    nominal = int(nominal)
    if nama in kas:
        kas[nama] += nominal
    else:
        kas[nama] = nominal

total_kas = 0
terbesar = ""
total_terbesar = -1

for nama in kas:                           # urutan kemunculan pertama
    print(nama + ":", kas[nama])
    total_kas += kas[nama]
    if kas[nama] > total_terbesar:         # pakai ">" bukan ">=" agar yang lebih dulu menang
        total_terbesar = kas[nama]
        terbesar = nama

print("Total cash:", total_kas)
print("Top contributor:", terbesar, "(" + str(total_terbesar) + ")")