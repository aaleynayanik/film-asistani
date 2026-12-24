select (sum(budget))/(count(budget)) as avg_budget, release_date from filmler
  where budget != 0
  group by release_date;
