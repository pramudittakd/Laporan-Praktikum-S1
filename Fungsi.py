#Program input dan fungsi
print("a. Luas Persegi Panjang")
def luas_persegi (panjang, lebar) :
    luas_p = panjang * lebar
    return luas_p

p = int (input("Panjang dari Persegi = "))
l = int (input("Lebar dari persegi = "))
luas_persegipanjang = luas_persegi (p, l)
print (f"Luas persegi panjang adalah {luas_persegipanjang}")

print("\nb. Volume Persegi Panjang")
def volume_persegi (panjang, lebar, tinggi) :
    vol_p = panjang * lebar * tinggi
    return vol_p
p = int (input("Panjang dari Persegi = "))
l = int (input("Lebar dari persegi = "))
t = int (input("Tinggi dari Persegi = "))
vol_persegi = volume_persegi (p, l, t)
print (f"Volume bangun persegi itu adalah {vol_persegi}")

print("\nc. Luas Lingkaran")
import math
def Luas_lingkaran (jari2) :
    luas = math.pi * (jari2 ** 2)
    return luas
jari_jari = int (input("Jari-jari lingkaran = "))
lingkaran = Luas_lingkaran (jari_jari)
print (f"Luas lingkaran itu adalah {lingkaran}")

print("\nd. Volume Bola")
def vol_bola (jarijari) :
    volume = 4/3 * math.pi * (jarijari ** 3)
    return volume
r = int (input("Jari-jari bola = "))
bola = vol_bola (r)
print(f"Volume bola itu adalah {bola}")