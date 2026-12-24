select tur, count(title), avg(vote_average) from film_turleri
  left join filmler
  on film_turleri.film_id = filmler.film_id
  group by tur;
