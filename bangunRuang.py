import math

def kubus(sisi):
    hasil = math.pow(sisi, 3)
    return hasil

def balok(p, l, t):
    hasil = p * l * t
    return hasil

def prisma(alas, tinggi_segitiga, tinggi_prisma):
    luas_alas = 0.5 * alas * tinggi_segitiga
    hasil = luas_alas * tinggi_prisma
    return hasil

def tabung(phi, jarijari, tinggi):
    hasil = phi * math.pow(jarijari, 2) * tinggi
    return hasil

def kerucut(phi, jarijari, tinggi):
    hasil = (1/3) * phi * math.pow(jarijari, 2) * tinggi
    return hasil

print(prisma(3, 3, 3))
