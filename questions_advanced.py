questions = [
    {
        "id": 6,
        "difficulty": "Zor",
        "category": "Bileşik Faiz",
        "question": """
        Bir yatırımcı 250.000 TL tutarındaki parasını
        yıllık nominal %36 faiz oranıyla, aylık
        bileşik faiz uygulanacak şekilde 8 ay
        boyunca değerlendiriyor.

        Vergi ve komisyon olmadığını varsayarak
        toplam faiz getirisi kaç TL olur?
        """,
        "expected_answer": 66692.52,
        "unit": "TL"
    },
    {
        "id": 7,
        "difficulty": "Zor",
        "category": "Fonlama Maliyeti",
        "question": """
        Bir bankanın fonlama kaynakları:

        120 milyon TL mevduat, yıllık %38 faiz.
        80 milyon TL tahvil, yıllık %42 faiz.
        50 milyon TL repo, yıllık %46 faiz.

        Banka, 30 milyon TL tutarındaki repo
        fonlamasını yıllık %34 faizli mevduatla
        değiştiriyor.

        Yeni ağırlıklı ortalama yıllık fonlama
        maliyeti yüzde kaç olur?
        """,
        "expected_answer": 39.44,
        "unit": "%"
    },
    {
        "id": 8,
        "difficulty": "Zor",
        "category": "Likidite Stres Testi",
        "question": """
        Bir bankanın yüksek kaliteli likit
        varlıkları 240 milyon TL'dir.

        Stres senaryosunda bu varlıkların değeri
        %15 azalıyor.

        Başlangıçtaki 30 günlük brüt nakit
        çıkışı 200 milyon TL, nakit girişi
        ise 60 milyon TL'dir.

        Stres sonucunda nakit çıkışları %25
        artarken nakit girişleri %20 azalıyor.

        Nakit girişlerine ayrıca bir üst sınır
        uygulanmadığını varsayarak yeni likidite
        karşılama oranını hesapla.
        """,
        "expected_answer": 100.9901,
        "unit": "%"
    },
    {
        "id": 9,
        "difficulty": "Çok Zor",
        "category": "Faiz Oranı Riski",
        "question": """
        Bir bankanın 900 milyon TL tutarında
        faize duyarlı varlığı ve 1,2 milyar TL
        tutarında faize duyarlı yükümlülüğü vardır.

        Piyasa faiz oranları 400 baz puan artıyor.

        Varlık faizleri piyasa faizindeki artışın
        %75'i kadar, yükümlülük faizleri ise
        artışın %90'ı kadar yükseliyor.

        Tüm yeniden fiyatlamaların hemen
        gerçekleştiğini ve bakiyelerin sabit
        kaldığını varsay.

        Yıllık net faiz gelirindeki değişim
        kaç TL olur? Azalışı negatif göster.
        """,
        "expected_answer": -16200000,
        "unit": "TL"
    },
    {
        "id": 10,
        "difficulty": "Çok Zor",
        "category": "Net Faiz Marjı",
        "question": """
        Bir bankanın 800 milyon TL tutarında
        kredisi yıllık ortalama %45 faiz getiriyor.

        200 milyon TL tutarındaki menkul
        kıymetleri yıllık %30 faiz getiriyor.

        700 milyon TL mevduatının yıllık
        maliyeti %35, 200 milyon TL diğer
        fonlamasının maliyeti %40'tır.

        Yeni senaryoda kredi faizleri 300 baz
        puan, mevduat faizleri 500 baz puan
        artıyor. Diğer değerler değişmiyor.

        Ortalama faiz getirili varlıklar
        1 milyar TL olarak sabit kalıyor.

        Yeni yıllık net faiz marjı yüzde kaçtır?
        """,
        "expected_answer": 8.4,
        "unit": "%"
    },
    {
        "id": 11,
        "difficulty": "Çok Zor",
        "category": "Döviz Pozisyonu Riski",
        "question": """
        Bir bankanın 12 milyon USD varlığı ve
        18 milyon USD yükümlülüğü bulunmaktadır.

        Banka ayrıca 4 milyon USD tutarında
        vadeli döviz alım sözleşmesi yapmıştır.

        USD/TL kuru 40 TL'den 44 TL'ye yükseliyor.

        Vadeli sözleşmenin kur değişimine karşı
        bire bir koruma sağladığını varsay.

        Faiz, iskonto ve diğer değerleme
        etkilerini dikkate almadan bankanın
        net kur farkı kazancı veya kaybı kaç TL'dir?

        Kaybı negatif göster.
        """,
        "expected_answer": -8000000,
        "unit": "TL"
    },
    {
        "id": 12,
        "difficulty": "Çok Zor",
        "category": "Beklenen Kredi Zararı",
        "question": """
        Bir bankanın üç kredi portföyü vardır.

        Portföy A:
        Risk tutarı 100 milyon TL,
        temerrüt olasılığı %2,
        temerrüt halinde kayıp oranı %40.

        Portföy B:
        Risk tutarı 80 milyon TL,
        temerrüt olasılığı %5,
        temerrüt halinde kayıp oranı %50.

        Portföy C:
        Risk tutarı 50 milyon TL,
        temerrüt olasılığı %8,
        temerrüt halinde kayıp oranı %60.

        Stres senaryosunda tüm temerrüt
        olasılıkları göreceli olarak %50 artıyor.
        Kayıp oranları ise 10 yüzde puan artıyor.

        İskonto etkisini ihmal ederek stres
        sonrası toplam beklenen kredi zararını
        EAD x PD x LGD yöntemiyle hesapla.
        """,
        "expected_answer": 9300000,
        "unit": "TL"
    },
    {
        "id": 13,
        "difficulty": "Çok Zor",
        "category": "Tahvil Değerleme",
        "question": """
        Nominal değeri 1 milyon TL olan,
        3 yıl vadeli bir tahvil yıllık %30
        kupon faizi ödemektedir.

        Kupon ödemeleri her yılın sonunda
        yapılmaktadır. Anapara üçüncü yılın
        sonunda geri ödenecektir.

        Piyasa getiri oranı yıllık %40'tır.

        Tahvilin bugünkü teorik fiyatı kaç TL'dir?
        """,
        "expected_answer": 841107.87,
        "unit": "TL"
    },
    {
        "id": 14,
        "difficulty": "Çok Zor",
        "category": "Sermaye Yeterliliği",
        "question": """
        Bir bankanın düzenleyici sermayesi
        180 milyon TL, risk ağırlıklı varlıkları
        1,2 milyar TL'dir.

        Stres senaryosunda banka 25 milyon TL
        zarar ediyor ve bu zarar sermayeden
        tamamen düşülüyor.

        Risk ağırlıklı varlıklar %10 artıyor.

        Bankanın hedef sermaye yeterlilik
        oranı %13'tür.

        Hedef orana yeniden ulaşmak için
        gereken ilave sermaye kaç TL'dir?

        Sermaye artışının risk ağırlıklı
        varlıkları değiştirmediğini varsay.
        """,
        "expected_answer": 16600000,
        "unit": "TL"
    },
    {
        "id": 15,
        "difficulty": "Çok Zor",
        "category": "Finansal Muhakeme",
        "question": """
        Bir banka 500 milyon TL tutarında
        kredi kullandırmayı planlamaktadır.

        Kredilerin yıllık faiz oranı %48,
        fonlama maliyeti yıllık %36'dır.

        Beklenen kredi zararı kredi tutarının
        %3'ü, operasyonel giderler ise %1,5'idir.

        Bankanın toplam aktif büyüklüğü
        20 milyar TL ve çalışan sayısı 2.000'dir.

        Krediler için ayrılması gereken sermaye
        kredi tutarının %12'sidir.

        Sermayenin yıllık fırsat maliyeti %25'tir.

        Vergiyi ihmal ederek tüm maliyetler
        düşüldükten sonraki yıllık ekonomik
        kârı hesapla.
        """,
        "expected_answer": 22500000,
        "unit": "TL"
    }
]