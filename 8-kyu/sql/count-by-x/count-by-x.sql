SELECT x, n, 
  ARRAY(SELECT generate_series(x, x*n , x)) AS res  
FROM counter
ORDER BY x, n; 
​
​
--!