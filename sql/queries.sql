-- Pass / fail count
SELECT outcome, COUNT(*) AS total FROM test_results GROUP BY outcome;

-- Pass rate (%)
SELECT ROUND(100 * SUM(outcome = 'passed') / COUNT(*), 1) AS pass_rate FROM test_results;

-- 5 slowest tests
SELECT test_name, ROUND(AVG(duration), 2) AS avg_seconds
FROM test_results GROUP BY test_name ORDER BY avg_seconds DESC LIMIT 5;

-- Tests that failed most often
SELECT test_name, COUNT(*) AS failures
FROM test_results WHERE outcome = 'failed'
GROUP BY test_name ORDER BY failures DESC;
