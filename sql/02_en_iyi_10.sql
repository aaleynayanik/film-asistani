select title from filmler
  where vote_average * vote_count > 500
  limit 10;
