
absen = input("masukan absen: ").split()
kumpul = input("masukan yang selesai:").split()

unique_kumpul = set(kumpul)
submitted = len(unique_kumpul)
not_submitted = len(absen) - len(unique_kumpul)

print("submitted:", submitted)
print("Not submitted: ", not_submitted)

for n in absen:
    if n not in unique_kumpul:
        print(n)