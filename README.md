# Hill Climbing - Dağ Tırmanışı

Hill Climbing (Tepe Tırmanma) algoritmasının neden bazen yanlış sonuç verdiğini gösteren, `matplotlib` ile yazılmış etkileşimli bir görselleştirme.

Tırmanıcı dağda rastgele bir noktadan başlar. Her adımda sadece hemen sağına ve soluna bakar, daha yüksek olan tarafa gider. İki yan da daha alçaksa ya da eşitse durur.

## Üç olası sonuç

| Sonuç | Renk | Anlamı |
|---|---|---|
| Global maksimum | Yeşil | Gerçek zirveyi buldu |
| Yerel maksimum | Kırmızı | Küçük bir tepede "zirvedeyim" sanıp takıldı |
| Plato | Sarı | Etraf dümdüz, hangi yöne gideceğini bilemedi |

Ekranın sağ altındaki sayaç, her denemenin sonucunu biriktirir. Böylece algoritmanın kaç kez doğru zirveye ulaştığını görebilirsin.

## Kurulum

Python 3.8 veya üzeri gerekir.

```bash
git clone https://github.com/KULLANICI_ADIN/hill-climbing-dag.git
cd hill-climbing-dag

# (önerilen) sanal ortam
python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate

pip install -r requirements.txt
```

## Çalıştırma

```bash
python hill_climbing_dag.py
```

## Kullanım

- **Baştan Başlat** butonu: rastgele yeni bir noktadan başlatır.
- **Dağa tıklamak**: tırmanıcıyı tıkladığın noktadan başlatır.
- Sol üstteki yazı güncel durumu, sağ alttaki sayaç toplam sonuçları gösterir.

## Kod nasıl çalışıyor?

- **Dağ**: `y` değeri 4 parçanın toplamı. Plato için iki sigmoid farkı, tepeler için üç Gauss eğrisi kullanılıyor.
- **`baslat(i)`**: tırmanıcıyı `i` indeksine koyar. `i` verilmezse rastgele seçer.
- **`adim()`**: sol ve sağ komşuya bakar. Daha yüksek komşu varsa oraya gider. Yoksa durup nedenini sınıflandırır (global / plato / yerel).
- **`guncelle()`**: `FuncAnimation` her 30 ms'de bir çağırır ve çizimi günceller.
- **`EPS`**: iki yüksekliğin "eşit" sayılması için tolerans (`1e-3`).

## Çalışma notları

### Gözlemler

- Başlangıç noktası sonucu belirler. Algoritma hiç "geriye bakmaz", bu yüzden bir kez yerel tepeye çıkınca inemez.
- Global maksimum tepesine yakın başlayan hep doğru zirveye çıkar. Diğerleri takılır.
- Plato bölgesinde (x ≈ 10-20) yön bilgisi olmadığı için tırmanıcı yerinde kalır.
- Çok sayıda deneme yapınca sayaç, algoritmanın başarı oranını kabaca gösterir (dağın şekline bağlı).

### Bilinen eksikler / yapılacaklar

- [ ] Ekran görüntüsü veya GIF ekle (`docs/demo.gif`)
- [ ] **Random restart**: takılınca yeniden başlayan bir mod ekle
- [ ] **Simulated annealing**: kötü adımı bazen kabul eden bir mod ekle, karşılaştır
- [ ] Adım büyüklüğünü ayarlanabilir yap (şu an sadece bir yan komşuya bakıyor)
- [ ] Animasyon hızı için slider
- [ ] Sayaç sıfırlama butonu
- [ ] "Otomatik N deneme" modu ve sonuçların yüzdelik grafiği
- [ ] Dağı kullanıcının değiştirebilmesi
- [ ] Basit testler (`pytest`): `adim()` mantığı için
- [ ] Değişken ve yorumlar Türkçe; uluslararası katkı için İngilizce README eklenebilir

### Teknik notlar

- `btn` ve `anim` değişkenleri modül düzeyinde tutulmalı. Silinirse Python çöp toplayıcı buton ve animasyonu yok eder.
- Eğer pencere açılmıyorsa matplotlib backend sorunu olabilir: `pip install pyqt5` veya `pip install tk` dene.
- Linux'ta `tkinter` ayrı paket olabilir: `sudo apt install python3-tk`.

<img width="1201" height="734" alt="image" src="https://github.com/user-attachments/assets/56306108-cb79-4f16-88a1-e8136df3ffdd" />
