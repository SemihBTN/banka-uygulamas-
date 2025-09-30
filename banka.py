class Hesap():
    def __init__(self,isim,bakiye=0,sifre=1963):
        self.isim = isim
        self.bakiye = bakiye
        self.sifre = sifre

    def para_yatir(self,miktar):
        self.bakiye += miktar
        print(f"{miktar} TL yatırıldı. Güncel bakiye : {self.bakiye}")

    def para_cek(self,miktar):
        if miktar <= self.bakiye:
            self.bakiye -= miktar
            print(f"{miktar} TL çekildi. Güncel bakiye : {self.bakiye}")
        else:
            print("Yetersiz bakiye !")

    def bakiye_sorgula(self):
        print(f"Güncel bakiye : {self.bakiye}")
        


Garanti = Hesap("Semih" , 0 , 1963)
Ziraat = Hesap("Semih" , 0 , 1963)
Yapıkredi = Hesap("Semih" , 0 , 1963)


class Hesap():
    def __init__(self,isim,bakiye=0,sifre=1963):
        self.isim = isim
        self.bakiye = bakiye
        self.sifre = sifre

    def para_yatir(self,miktar):
        self.bakiye += miktar
        print(f"{miktar} TL yatırıldı. Güncel bakiye : {self.bakiye}")

    def para_cek(self,miktar):
        if miktar <= self.bakiye:
            self.bakiye -= miktar
            print(f"{miktar} TL çekildi. Güncel bakiye : {self.bakiye}")
        else:
            print("Yetersiz bakiye !")

    def bakiye_sorgula(self):
        print(f"Güncel bakiye : {self.bakiye}")


# Hesaplar
Garanti = Hesap("Semih" , 0 , 1963)
Ziraat = Hesap("Semih" , 0 , 1963)
Yapikredi = Hesap("Semih" , 0 , 1963)

Hesaplar = {"1": Garanti, "2": Ziraat, "3": Yapikredi}

print("Hoş geldiniz.")

while True:
    hesap = input("İşlem yapmak istediğiniz hesabı seçiniz.\n1 --- Garanti \n2 --- Ziraat \n3 --- Yapıkredi \nQ --- Çıkış \n")

    if hesap.upper() == "Q":
        print("Programdan çıkılıyor...")
        break

    if hesap not in Hesaplar:
        print("Böyle bir hesap bulunmamaktadır.")
        continue

    secilen_hesap = Hesaplar[hesap]
    print("Yükleniyor...")

    # Şifre kontrol
    sifre_basari = False
    hak = 3
    while hak > 0:
        try:
            girilen_sifre = int(input("Şifre giriniz: "))
            if girilen_sifre == secilen_hesap.sifre:
                print("Giriş yapılıyor...")
                sifre_basari = True
                break
            else:
                hak -= 1
                print(f"Yanlış şifre! Kalan deneme hakkı : {hak}")
        except ValueError:
            print("Lütfen geçerli karakter girin.")

    if not sifre_basari:
        print("Hakkınız bitti. Hesap seçim ekranına geri gidiliyor...\n")
        continue

    # İşlem menüsü
    while True:
        try:
            islem = int(input("Para yatırmak için 1 \nPara çekmek için 2 \nBakiye sorgulamak için 3 \nÇıkış yapmak için 4\n"))
            if islem == 1:
                while True:
                    try:
                        miktar = int(input("Yatırmak istediğiniz tutarı giriniz : "))
                        if miktar <= 0:
                            print("Lütfen pozitif sayı giriniz !!")
                            continue
                        secilen_hesap.para_yatir(miktar)
                        input("Devam etmek için Enter'a basınız")
                        break
                    except ValueError:
                        print("Lütfen geçerli bir sayı giriniz!!")           

            elif islem == 2:
                while True:
                    try:
                        miktar = int(input("Tutar giriniz : "))
                        if miktar <= 0:
                            print("Lütfen pozitif sayı giriniz !!")
                            continue 
                        elif miktar > secilen_hesap.bakiye:
                            print("Yetersiz bakiye! Bir daha deneyiniz.")
                            continue
                        else:
                            secilen_hesap.para_cek(miktar)
                            input("Devam etmek için Enter'a basınız")
                            break
                    except ValueError:
                        print("Lütfen geçerli bir sayı giriniz !")

            elif islem == 3:
                secilen_hesap.bakiye_sorgula()
                input("Devam etmek için Enter'a basınız")

            elif islem == 4:
                print("Çıkış yapılıyor... Hesap seçim ekranına dönülüyor.\n")
                break

            else:
                print("Lütfen geçerli bir işlem seçiniz !")
            
        except ValueError:
            print("Lütfen belirtilen sayılardan birini seçiniz ! ")
