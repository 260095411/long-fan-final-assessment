-- Queries used in build_archive.py, kept here so they can be run elsewhere.

-- 1. Hops per method, deployed arrangement
SELECT method, MAX(hop) AS hops
FROM hops
WHERE view = 'deployed'
GROUP BY method
ORDER BY hops DESC;

-- 2. Parties that keep a record
SELECT kept_by, COUNT(*) AS times
FROM hops
WHERE view = 'deployed' AND kept_by <> 'none'
GROUP BY kept_by
ORDER BY times DESC;

-- 3. What leaves the visitor's device
SELECT method, sent
FROM hops
WHERE from_party = 'visitor' AND hop <= 2 AND view = 'deployed'
ORDER BY method, hop;

-- 4. Keeping hops per arrangement
SELECT view,
       SUM(CASE WHEN kept_by <> 'none' THEN 1 ELSE 0 END) AS keeping_hops,
       COUNT(*) AS total_hops
FROM hops
GROUP BY view;

-- 5. Retention that names a limit
SELECT method, view, kept_by, retention
FROM hops
WHERE retention LIKE '%day%' OR retention LIKE '%window%'
ORDER BY method, view, hop;
