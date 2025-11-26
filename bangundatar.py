class BangunDatar:
    def persegi(self, sisi):
        return sisi * sisi

    def persegi_panjang(self, p, l):
        return p * l

    def segitiga(self, alas, tinggi):
        return 0.5 * alas * tinggi

    def lingkaran(self, r):
        phi = 3.14
        return phi * r * r

    def jajargenjang(self, alas, tinggi):
        return alas * tinggi


bd = BangunDatar()

print("~~ BANGUN DATAR ~~")
print(f"luas persegi adalah {bd.persegi(5)}")
print(f"luas persegi panjang adalah {bd.persegi_panjang(4, 6)}")
print(f"luas segitiga adalah {bd.segitiga(4, 7)}")
print(f"luas lingkaran adalah {bd.lingkaran(7)}")
print(f"luas jajargenjang adalah {bd.jajargenjang(4, 7)}")
