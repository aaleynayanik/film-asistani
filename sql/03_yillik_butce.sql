select (sum(budget))/(count(budget)) as avg_budget, yil from filmler
  where budget != 0
  group by yil
  order by yil;
