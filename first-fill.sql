-- SQLite | Illustrative data only. Run in a fresh connection.
-- One enrollment per person. Dates are ISO calendar dates, with no time zone.
-- The cutoff is the last fully reported day, not the date the query runs.
CREATE TEMP TABLE config AS SELECT '2026-04-30' AS as_of, 30 AS days;
CREATE TEMP TABLE enrollments (person TEXT PRIMARY KEY, enrolled TEXT NOT NULL);
INSERT INTO enrollments VALUES
  ('A','2026-03-01'), ('B','2026-03-05'), ('C','2026-03-10'),
  ('D','2026-03-14'), ('E','2026-03-21'), ('F','2026-03-31'),
  ('G','2026-03-18'), ('H','2026-03-20'),
  ('I','2026-04-23'), ('J','2026-04-24');

-- Each row represents a recorded dispensing event. Reversals are out of scope.
CREATE TEMP TABLE fills (person TEXT NOT NULL, filled TEXT NOT NULL);
INSERT INTO fills VALUES
  ('A','2026-03-01'), ('B','2026-03-12'), ('C','2026-03-21'),
  ('D','2026-03-22'), ('E','2026-03-26'), ('F','2026-04-30');

-- Join before aggregating so that people with no fill stay in the denominator.
-- A later fill never overwrites the first valid one.
CREATE TEMP VIEW outcomes AS
SELECT e.person, e.enrolled, c.as_of,
       date(e.enrolled, '+' || c.days || ' days') AS deadline,
       MIN(f.filled) AS first_fill
FROM enrollments AS e
CROSS JOIN config AS c
LEFT JOIN fills AS f
  ON e.person = f.person
 AND f.filled BETWEEN e.enrolled AND c.as_of
WHERE e.enrolled <= c.as_of
GROUP BY e.person, e.enrolled, c.as_of, c.days;

-- The snapshot includes all fills to date, even late ones. The cohort rate
-- counts fills from day zero through day 30 inclusive, with full follow-up
-- required for both numerator and denominator, even for early successes.
CREATE TEMP VIEW rates AS
WITH counts AS (
  SELECT 1 AS position, 'Filled to date' AS metric,
         COUNT(first_fill) AS filled, COUNT(*) AS people
  FROM outcomes
  UNION ALL
  SELECT 2, 'Filled by day 30',
         COUNT(CASE WHEN first_fill <= deadline THEN 1 END), COUNT(*)
  FROM outcomes WHERE deadline <= as_of
)
SELECT metric, filled, people,
       ROUND(100.0 * filled / NULLIF(people, 0), 1) AS percent
FROM counts ORDER BY position;

SELECT * FROM rates;
