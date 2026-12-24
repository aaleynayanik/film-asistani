select title, vote_average, vote_count from filmler
  where vote_count >= 500
  order by vote_average desc
  limit 10;
