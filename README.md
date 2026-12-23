# Finans sorularında tek ajan ve çoklu ajan karşılaştırması

Bir finans sorusunu çözen dil modeline, aynı çözümü denetleme ve yeniden değerlendirme görevi verirsek daha fazla doğru yanıt alır mıyız?

Bu projede **Qwen3 4B** modeli Ollama üzerinden yerel olarak çalıştırıldı. Aynı 15 finans sorusu hem tek bir model çağrısıyla hem de üç aşamalı bir iş akışıyla çözüldü. **İki yöntem de 13 doğru yanıt verdi.** Çoklu ajan yaklaşımı soru başına ortalama 61,53 saniye daha uzun sürdü ve 2,83 kat token kullandı.

[Sonuçları incele](final_results.csv) · [Grafiklere göz at](charts/) · [Streamlit uygulamasını incele](app.py)

## Deney sonuçları

| Ölçüt | Tek ajan | Çoklu ajan |
|---|---:|---:|
| Doğru yanıt | 13/15 | 13/15 |
| Doğruluk | %86,67 | %86,67 |
| Soru başına ortalama süre | 93,61 sn | 155,14 sn |
| Soru başına ortalama girdi token sayısı | 186 | 4.695 |
| Soru başına ortalama çıktı token sayısı | 3.544 | 5.874 |
| Toplam token sayısı | 55.952 | 158.537 |

Token sayıları girdi ve çıktıyı kapsar. Ortalamalar en yakın tam sayıya yuvarlanmıştır. [Genel sonuç tablosu](summary.csv) ölçümlerin tam değerlerini içerir.

| Zorluk düzeyine göre doğruluk | Ortalama yanıt süresi |
|:---:|:---:|
| ![Zorluk gruplarında iki yöntemin doğruluk oranları](charts/difficulty_accuracy.png) | ![Tek ajan ve çoklu ajan için ortalama süreler](charts/response_time.png) |

İki yöntemin doğruluğu her zorluk grubunda da aynıydı. En büyük süre farkı **çok zor** sorularda görüldü. Bu grupta tek ajan ortalama 125,95 saniyede, çoklu ajan ise 196,02 saniyede yanıt verdi. [Zorluk düzeyine göre ölçümler](difficulty_summary.csv)

Bu deneyde ek denetim adımları doğru yanıt sayısını artırmadı. Sonuçlar tek bir modele ve 15 soruya dayanıyor. Özellikle kolay grupta yalnızca bir soru bulunduğu için bu gruptaki %100 doğruluk daha geniş bir soru kümesine genellenemez.

## Ajanlar nasıl çalışıyor?

Her iki yöntemde de model etiketi `qwen3:4b`, düşünme ayarı `think=False` olarak belirlendi. Çoklu ajan akışında aynı model farklı görev tanımlarıyla sırayla çağrılır.

| Aşama | Görev |
|---|---|
| Tek ajan | Soruyu doğrudan çözer ve nihai yanıtı verir. |
| Çoklu ajan · 1. Analist | İlk çözümü üretir ve hesaplama adımlarını açıklar. |
| Çoklu ajan · 2. Denetçi | Soruyu ve analistin yanıtını inceleyerek hataları arar. |
| Çoklu ajan · 3. Karar verici | İlk çözümü ve denetçi değerlendirmesini birlikte okuyarak nihai yanıtı oluşturur. |

Çoklu ajan akışında önceki yanıtlar sonraki çağrıların girdisine eklenir. Bu aktarım, girdi token sayısındaki artışın nedenlerinden biridir.

## Örnek soru ve puanlama

[Gelişmiş soru setinin](questions_advanced.py) 6. sorusunda 250.000 TL, yıllık nominal %36 faizle sekiz ay boyunca aylık bileşik faize yatırılır. Vergi ve komisyon yoktur. Soru yalnızca faiz getirisini ister.

Aylık faiz oranı %3 olduğundan hesaplama şöyle yapılır.

```text
250.000 × ((1 + 0,03)⁸ − 1) = 66.692,52 TL
```

Her iki yöntem de bu soruda beklenen sayısal değeri verdi. [Analiz betiği](analysis.py), nihai yanıtlardan elle çıkarılıp `answers` sözlüğüne kaydedilen sayıları `expected_answer` ile karşılaştırır. Yüzde cinsinden yanıtlarda tolerans 0,01 yüzde puanıdır. Diğer yanıtlarda 0,01 ile beklenen değerin mutlak büyüklüğünün %0,01’inden büyük olanı kullanılır.

Doğruluk puanı yalnızca nihai sayısal sonucu ölçer. Ara hesaplamaların ve gerekçelerin kalitesi ayrıca puanlanmaz.

## Kurulum ve kullanım

### Kayıtlı sonuçları inceleme

Git ve Python 3 kurulu bir macOS veya Linux ortamında aşağıdaki komutları çalıştırın.

```bash
git clone https://github.com/Ekrem-Kavak/agent_multiAgents.git
cd agent_multiAgents
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas matplotlib streamlit ollama
```

Kayıtlı CSV dosyalarından özetleri ve grafikleri yeniden üretmek için aşağıdaki komutu çalıştırın. Bu adım mevcut analiz çıktılarını günceller ve model çağrısı yapmaz.

```bash
python analysis.py
```

### Kendi sorunuzu sorma

[Ollama](https://ollama.com/download) uygulamasını kurup başlatın. Modeli indirin ve Streamlit arayüzünü açın.

```bash
ollama pull qwen3:4b
python -m streamlit run app.py
```

Arayüzde kendi sorunuzu deneyebilir, çoklu ajan akışındaki ara yanıtları okuyabilir ve kayıtlı deney sonuçlarını inceleyebilirsiniz.

### Deneyleri yeniden çalıştırma

> **Dosyaları koruyun.** Hem [temel deney](experiment.py) hem de [gelişmiş deney](experiment_advanced.py) çalıştıkları klasördeki `results.csv` dosyasının üzerine yazar. Aşağıdaki komutlar her çalıştırmada yeni bir klasör oluşturur ve iki çıktıyı ayrı adlarla saklar.

Proje kökünde, sanal ortam etkinken ve Ollama çalışırken komutları sırayla çalıştırın.

```bash
mkdir -p "$HOME/agent-deneyleri"
deney=$(mktemp -d "$HOME/agent-deneyleri/deney.XXXXXX") &&
(
  set -e
  proje="$PWD"
  cd "$deney"
  python "$proje/experiment_advanced.py"
  mv results.csv results_advanced.csv
  python "$proje/experiment.py"
  cp "$proje/analysis.py" .
  pwd
)
```

Terminalde yazan klasörde iki CSV dosyası ve analiz betiğinin bir kopyası bulunur.

**Yeni yanıtları puanlamadan önce** bu klasördeki `analysis.py` kopyasında `answers` sözlüğünü güncelleyin. Her soru için önce tek ajanın, sonra çoklu ajanın nihai sayısal yanıtını girin. Aksi hâlde betik önceki deneyin yanıtlarını puanlar. Ardından aynı terminalde aşağıdaki komutu çalıştırın.

```bash
(cd "$deney" && python analysis.py)
```

## Veri ve kod

| Dosya | İçerik |
|---|---|
| [questions.py](questions.py) ve [questions_advanced.py](questions_advanced.py) | 5 temel ve 10 gelişmiş soru, beklenen yanıtlar ve birimler |
| [single_agent.py](single_agent.py) ve [multi_agent.py](multi_agent.py) | Ajanları terminalden ayrı ayrı denemek için betikler |
| [results.csv](results.csv) ve [results_advanced.csv](results_advanced.csv) | Model yanıtları, süreler ve token ölçümleri |
| [final_results.csv](final_results.csv) | İki deneyin soru ve yöntem bazında birleştirilmiş sonuçları |
| [charts/](charts/) | Doğruluk, süre ve token tüketimi grafikleri |

**Geliştiren** · [Ekrem Kavak](https://github.com/Ekrem-Kavak)
