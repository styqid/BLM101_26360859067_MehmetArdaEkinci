# BLM101 Dönem Projesi: Sanal Donanım Durum Paneli (Bit Maskeleme Konsolu)

## Öğrenci Bilgileri
- **Ad Soyad:** Mehmet Arda Ekinci
- **Öğrenci Numarası:** 26360859067
- **Ders:** BLM101 Bilgisayar Mühendisliğine Giriş

## Proje Konusu
**3. Proje: Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler (Bit Maskeleme Paneli)**

Bu projede 8 farklı cihaz özelliğinin (güç, Wi-Fi, Bluetooth, kamera vb.) açık/kapalı durumu tek bir 8 bitlik tamsayıda tutulur. Her bit bir özelliği temsil eder: 1 açık, 0 kapalı demektir. Özellikler bitwise işlemlerle (OR, AND, NOT, XOR) ve maskeleme tekniğiyle açılıp kapatılır. Bu yapı, işlemcilerdeki bayrak yazmaçlarının(status register) çalışma mantığının basit bir modelidir.

## Kurulum ve Çalıştırma
- **Gereken Python sürümü:** Python 3.x (3.12 ile test edildi)
- Ek kütüphane gerekmez.

Repo klasöründe terminal açıp şu komutu çalıştırın:

```bash
python src/BMG_proje.py
```

## Kullanım
Program açıldığında tüm özellikler kapalıdır (`00000000`). Menüde 5 seçenek vardır:

| Seçenek | İşlem |
|---|---|
| 1 | Durumları gör |
| 2 | Bir özelliği aç |
| 3 | Bir özelliği kapat |
| 4 | Bir özelliği tersine çevir |
| 5 | Çıkış |

2, 3 ve 4 seçildiğinde program özellik listesini gösterir ve 0-7 arası bir numara ister. 1 seçildiğinde veya herhangi bir işlemden sonra güncel durum aşağıdaki gibi ekrana yazdırılır:

**Örnek çıktı** (Güç ve Ekran açıkken):
```
durum:  10000001
| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
Açık özellikler:  ['Ekran', 'güç']
```

## Proje ve Algoritma Açıklaması

### Temel Fikir
Durum, `durum` adlı tek bir tamsayı değişkeninde tutulur. Bu sayının her biti bir özelliğe karşılık gelir. Bit numaraları sağdan başlar ve 0'dan başlayarak sayılır; listedeki sıra da bit numarasıyla aynıdır (`ozellikler[3]` → 3. bit → Kamera).

| Bit | Özellik |
|---|---|
| 0 | Güç |
| 1 | Wi-Fi |
| 2 | Bluetooth |
| 3 | Kamera |
| 4 | Mikrofon |
| 5 | GPS |
| 6 | Hoparlör |
| 7 | Ekran |

### Maske
Maske, sadece üzerinde işlem yapılacak biti 1 olan sayıdır. `1 << n` ifadesi 1'i n basamak sola kaydırarak n. bitin maskesini üretir:

```
1 << 0  =  00000001   (Güç)
1 << 3  =  00001000   (Kamera)
1 << 7  =  10000000   (Ekran)
```

### Fonksiyonlar

**`durumu_goster(a)`**
Durumu üç şekilde gösterir: `format(a, "08b")` ile 8 haneli ikilik değer, bit tablosu ve açık özelliklerin listesi. Her bit `(a & (1 << i)) != 0` ile kontrol edilir: AND işlemi maske dışındaki bitleri sıfırlar, sonuç 0 değilse o bit açıktır. Tablonun bit numaralarıyla aynı sırada olması için döngü `range(7, -1, -1)` ile 7'den 0'a doğru döner.

**`ozellik_ac(a, n)`**  `a | (1 << n)`
OR işleminde 1 ile işleme giren bit her zaman 1 olur, 0 ile işleme girenler değişmez. Böylece sadece n. bit açılır. Bit zaten açıksa açık kalır.


**`ozellik_kapat(a, n)`** `a & ~(1 << n)`
Maske NOT (~) ile ters çevrilir; böylece n. bit hariç tüm bitler 1 olur. Bu ters maske ile yapılan AND işleminde n. bit her durumda 0 olur, diğer bitler korunur.

Not: Python'da `~` tek başına negatif sayı verir (`~8 = -9`). Ancak sonuç pozitif `a` ile AND'lendiği için 8 bitin dışındaki bitler sıfırlanır ve sonuç doğru çıkar.

**`ozellik_ters(a, n)`**  `a ^ (1 << n)`
XOR işleminde 1 ile işleme giren bit ters döner, 0 ile işleme girenler değişmez. Böylece n. bit açıksa kapanır, kapalıysa açılır.


**`sayi_al(mesaj)`**
Kullanıcıdan 0-7 arası geçerli bir özellik numarası alır ve döndürür. Girişin sadece rakamlardan oluştuğu `isdigit()` ile kontrol edilir; böylece harf, boş giriş veya negatif sayı girildiğinde program çökmez. Geçerli bir sayı girilene kadar soru tekrarlanır. Soru metni parametre olarak verildiği için açma, kapatma ve ters çevirme işlemlerinde aynı fonksiyon kullanılır.

### Program Akışı
1. Program `durum = 0` ile başlar, yani tüm özellikler kapalıdır.

2. `while True` döngüsü içinde menü gösterilir ve kullanıcıdan seçim alınır.

3. Seçim `isdigit()` ile kontrol edilir, geçersizse uyarı verilip menü tekrar gösterilir.
4. Seçime göre ilgili fonksiyon çağrılır. Açma, kapatma ve ters çevirme fonksiyonları işlem sonucunda oluşan yeni durumu geri verir; bu değer tekrar durum değişkenine kaydedilir (durum = ozellik_ac(durum, ...)).

5. Her işlemden sonra `durumu_goster` ile güncel durum ekrana yazdırılır.

6. 5 seçildiğinde `break` ile döngüden çıkılır ve program sonlanır.
