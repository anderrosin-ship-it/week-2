paevanorm = 2000
klaasi_maht = 250
klaaside_arv = int(input("Mitu klaasi vett oled täna joonud? "))
joodud_vesi = klaaside_arv * klaasi_maht
protsent = joodud_vesi / paevanorm * 100
print(f"Päevanormist on täidetud {protsent:.1f}%.")

if protsent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif protsent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")
