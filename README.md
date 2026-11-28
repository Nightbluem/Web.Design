# Firma Adı BIM — kurumsal web sitesi

BIM danışmanlık hizmetlerini sade bir yapıda anlatan, Türkçe ve İngilizce statik site.

Yayın: https://nightbluem.github.io/Web.Design/

## İçerik ve düzen

- Ana sayfa: kısa tanıtım, üç hizmet grubu, hedef kitle ve çalışma süreci.
- Hizmetler: altı hizmet için kapsam, teslimler, hedef kullanıcı ve kısa sorular.
- Uygulamalar: gerçek referans olarak sunulmayan üç örnek senaryo.
- Yaklaşımımız: çalışma ilkeleri ve standartların sade açıklamaları.
- İletişim: cihazda hazırlanan, kopyalanabilen ve indirilebilen proje özeti.

## Düzenleme ve derleme

Python 3 dışında bir bağımlılık gerekmez.

1. Firma adı ve iletişim bilgilerini `source/site.json` içinde düzenleyin.
2. Sayfa içeriklerini `source/src/`, tasarım ve davranışı `source/assets/` içinde düzenleyin.
3. `python source/build.py` çalıştırın.
4. `source/out/deploy/` içeriğini depo köküne kopyalayın.
5. Değişiklikler `Web_BIM` dalına ulaştığında mevcut GitHub Pages yayını tetiklenir.

Kök dizindeki HTML ve assets dosyaları yayıma hazır çıktılardır. Eski sayfa adresleri korunur. Proje özeti formu sunucuya veri göndermez ve proje bilgilerini tarayıcı depolamasında saklamaz. E-posta eklenirse kullanıcı kendi e-posta uygulamasıyla özeti paylaşabilir.

## Araştırma temeli

28 Kasım 2026 tarihinde Okana, BIM One, ENG, DBM Vircon ve Turner & Townsend'in resmî hizmet, uygulama ve şirket sayfaları incelendi. Kaynaklar, gözlemler ve hangi kararların tasarıma aktarıldığı `research/bim-benchmark.json` içinde kayıtlıdır. Metin, görsel, müşteri veya başarı iddiaları bu şirketlerden kopyalanmadı.

Gerçek firma adı, iletişim bilgileri ve doğrulanmış proje referansları kullanıcı tarafından sağlanmalıdır. Mevcut uygulama senaryoları müşteri projesi değildir.
