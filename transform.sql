--Camada 1 - Limpeza (covertendo as strings para float)
CREATE OR REPLACE TABLE dolar AS
SELECT
CAST(valor AS DOUBLE) AS valor,
strptime(data, '%d/%m/%Y')::DATE as data
FROM raw_dolar;

CREATE OR REPLACE TABLE dolar_mensal AS 
SELECT
date_trunc('month', data)::DATE AS mes,
ROUND(AVG(valor), 4) AS media_valor,
MIN(valor) AS min_valor,
MAX(valor) AS max_valor,
COUNT(date_trunc('day', data)) AS dias_uteis -- mais facil colocar COUNT(*) já que todos os dias dos dados são úteis
FROM dolar
GROUP BY mes
ORDER BY mes;

/*nesse caso n'ao precisou pois o PTAX só é cotado em dia útil mas 
para identificar os dias de semana basta usar
dayname(data)   -- 'Monday', 'Tuesday', ...
isodow(data)    -- número: 1 = segunda ... 6 = sábado, 7 = domingo
WHERE isodow(data) <= 5
*/