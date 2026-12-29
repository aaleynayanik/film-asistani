# Film keşif asistanı

TMDB 5000 Movie Dataset ile 16 haftada adım adım büyüyen bir AI projesi. Her aşama aynı veriye yeni bir katman ekliyor ve bir öncekini aynı test setinde ölçerek geçmeye çalışıyor.

| Aşama | Haftalar | Katman | Durum |
| --- | --- | --- | --- |
| Hazırlık | 1 | SQLite veritabanı ve SQL keşfi | Başlıyor |
| Makine öğrenmesi | 2–4 | Puan tahmini, özetten tür tahmini (TF-IDF + Logistic Regression) | |
| Derin öğrenme | 5–7 | PyTorch sinir ağıyla tür tahmini | |
| Transformer ve arama | 8–9 | Embedding ile anlama göre film arama | |
| LLM, RAG ve API | 10–12 | LLM API'si ve JSON çıktı, kaynak gösteren film önerisi, FastAPI ve Docker | |
| Agent, MCP ve cloud | 13–16 | Araç kullanan agent, MCP sunucusu, bulutta yayın, otomatik değerlendirme | |

## Kurulum

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Veriyi [Kaggle'daki TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) sayfasından indirip `data/` klasörüne koy. CSV dosyaları depoya eklenmez.

Ardından veritabanını oluşturup sorguları çalıştır:
python -m asistan.veri

## Sonuçlar

Her aşamanın ölçümü buraya eklenecek.
