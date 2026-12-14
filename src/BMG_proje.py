# BLM101 Dönem Projesi - Sanal Donanım Durum Paneli (Bit Maskeleme Konsolu) - Mehmet Arda Ekinci - 26360859067


#Listedeki sıra bit numarasına karşılık gelir, bu sebeple liste kullanıyoruz
ozellikler = ["güç", "Wi-Fi", "Bluetooth", "Kamera", "Mikrofon", "GPS", "Hoparlör", "Ekran"]

durum = 0b00000000 #0b sayının ikilik sistemde yazıldığını gösterir




def durumu_goster(a): #durumu ikilik, tablo ve açık özellik listesi olarak gösterir
    durum_listesi = []
    print("durum: ", format(a, "08b")) #a değişkenini ikilik sistemde ekrana yazdırıyoruz

    print("| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |") #tablomuzu oluşturuyoruz
    print("| ", end="") #değerleri yazarken döngüden dolayı ilk | eksik kalıyor onu yazıyoruz, end = "" sondaki gizli \n yerinin boş kalmasını sağlıyor

    for i in range(7,-1,-1): #tabloya uyması için tersten yazdırıyoruz
        if ((a & (1<<i)) != 0):   # a değişkenini maskeyle AND işlemine sokuyoruz, sonuç 0 değilse i. bit açıktır
            durum_listesi.append(ozellikler[i]) #açık olanları durum listesine yazıyoruz
            print("1 | ", end="")
            
        else: print("0 | ", end="")

    print("\nAçık özellikler: ", durum_listesi) # \n ile tablo satırını bitirip açık özellikleri yazdırıyoruz





def ozellik_ac(a,n): # fonksiyon istenen sıradaki bit değerini 1 yapmayı sağlar dolayısıyla istenen özelliği açar
    return a | (1<<n) # a değişkenini maskeyle OR işlemine sokuyoruz, açacağımız değer 0 ise 1 olur eğer zaten 1 ise 1 olmaya devam eder



def ozellik_kapat(a,n): #fonksiyon istenen sıradaki bit değerini her durumda 0 yapar dolayısıyla istenen özelliği kapatır
    return a & (~(1<<n)) # a değişkenini ters çevirdiğimiz maskeyle AND işlemine sokuyoruz



def ozellik_ters(a,n): #fonksiyon istenen sıradaki bit değerini 1 ise 0, 0 ise 1 yapar dolayısıyla istenen özelliği ters çevirir
    return a ^ (1<<n) # a değişkenini maskeyle XOR işlemine sokuyoruz





def sayi_al(mesaj):  #kullanıcıdan 0-7 arası geçerli bir sayı alır
    while True:  #geçerli bir sayı girilene kadar soruyu tekrarlıyoruz

        for i in range(8):  # özellik listesini numaralarıyla ekrana yazdırıyoruz
            print(i, ":", ozellikler[i])

        sayi = input(mesaj)    #kullanıcıdan özellik numarasını alıyoruz
        if (sayi.isdigit() == False):    # gerçekten rakam girilmiş mi onu kontrol ediyoruz
            print("\ngeçerli bir sayı giriniz\n") 
            continue    #eğer rakam girmediyse döngü başa dönüyor

        sayi = int(sayi)  #str olarak aldığımız sayıyı int'e çeviriyoruz
        if (sayi < 8):
            return sayi  #geçerli sayıyı geri döndürüyoruz

        else: print("geçerli bir sayı giriniz")   #rakam 8'den küçük değilse tekrar döngüye giriyor






while True:  # menümüz için sonsuz bir döngü açıyoruz
    print("\n1. Durumları gör\n2. Bir özelliği aç\n3. Bir özelliği kapat\n4. Bir özelliği tersine çevir\n5. Çıkış\n")
    islem = input("Bir işlem giriniz: ") #seçilen işlemi bir değişkene atıyoruz

    if (islem.isdigit() == False):
        print("\n Geçerli bir işlem giriniz.")
        continue # girilen sayı bir digit değilse döngüye baştan girer

    islem = int(islem) #str olarak aldığımız değişkeni int'e çeviriyoruz


    if (islem==1): #durum gösterme işlemi
        durumu_goster(durum)



    elif(islem == 2): # özellik açma işlemi

        durum = ozellik_ac(durum, sayi_al("Açmak istediğiniz özelliği giriniz(0-7): ")) #geçerli sayıyı alıp işlemi uyguluyoruz
        durumu_goster(durum) #işlem ardından son durumu ekrana yazıyoruz



    elif (islem == 3):    #özellik kapama işlemi

        durum = ozellik_kapat(durum, sayi_al("Kapatmak istediğiniz özelliği giriniz(0-7): ")) #geçerli sayıyı alıp işlemi uyguluyoruz
        durumu_goster(durum) #işlem ardından son durumu ekrana yazıyoruz




    elif (islem == 4):    #özelliği tersine çevirme işlemi


        durum = ozellik_ters(durum, sayi_al("Ters çevirmek istediğiniz özelliği giriniz(0-7): ")) #geçerli sayıyı alıp işlemi uyguluyoruz
        durumu_goster(durum) #işlem ardından son durumu ekrana yazıyoruz



    elif(islem == 5): # çıkış işleminde döngüyü kırıyoruz
        break 

    else:
        print("geçerli bir işlem giriniz") # olmayan bir işlem girerse döngü tekrarlar
