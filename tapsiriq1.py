cari_il=2026
ad=input("Adinizi daxil edin: ")
yas=int(input("Yasinizi daxil edin: "))
ceki=float(input("Cekinizi daxil edin(Kg): "))
boy=float(input("Boyunuzu daxil edin(m): "))
saatliq_maas=float(input("Saatliq maasinizi daxil edin(azn): "))
is_saatlari=float(input("Islediyiniz saat sayini daxil edin: "))
dogum_ili=cari_il-yas
bmi=ceki/(boy**2)
umumi_maas=saatliq_maas*is_saatlari
print()
print()
print()
print("Ad:",ad)
print("Yas:",yas)
print("Dogum ili:",dogum_ili)
print("BMI:",bmi)
print("Umumi maas:",umumi_maas)