"""Aşama 1: TMDB CSV'sini okuyup SQLite veritabanına yazar."""
import json
import sqlite3

import pandas as pd


def veritabani_olustur(csv_yolu="data/tmdb_5000_movies.csv", db_yolu="data/filmler.db"):
    df = pd.read_csv(csv_yolu)

    filmler = df[["id", "title", "overview", "release_date", "budget",
                  "runtime", "vote_average", "vote_count"]].rename(columns={"id": "film_id"})
    filmler["yil"] = pd.to_datetime(filmler["release_date"], errors="coerce").dt.year

    # genres sütunu metin halinde bir JSON listesi: '[{"id": 28, "name": "Action"}, ...]'
    satirlar = []
    for film_id, turler in zip(df["id"], df["genres"]):
        for tur in json.loads(turler):
            satirlar.append((film_id, tur["name"]))
    film_turleri = pd.DataFrame(satirlar, columns=["film_id", "tur"])

    with sqlite3.connect(db_yolu) as con:
        filmler.to_sql("filmler", con, if_exists="replace", index=False)
        film_turleri.to_sql("film_turleri", con, if_exists="replace", index=False)

    print(len(filmler), "film,", len(film_turleri), "film-tür satırı yazıldı.")
    print("Özeti boş film sayısı:", filmler["overview"].isna().sum())

def sorgu_calistir(sql_dosyasi, db_yolu="data/filmler.db"):
    with open(sql_dosyasi, encoding="utf-8") as f:
        sorgu = f.read()
    with sqlite3.connect(db_yolu) as con:
        return pd.read_sql(sorgu, con)
if __name__ == "__main__":
    veritabani_olustur()
    print(sorgu_calistir("sql/01_tur_ozet.sql"))
    print(sorgu_calistir("sql/02_en_iyi_10.sql"))
    print(sorgu_calistir("sql/03_yillik_butce.sql"))