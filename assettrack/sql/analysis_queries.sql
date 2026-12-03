CREATE TABLE inventory_records (
    record_id TEXT PRIMARY KEY,
    employee_id TEXT NOT NULL,
    employee_name TEXT NOT NULL,
    item_code TEXT NOT NULL,
    description TEXT,
    category TEXT,
    physical_label TEXT,
    storage_vendor TEXT,
    location TEXT,
    upload_date DATE,
    record_status TEXT,
    resolution_status TEXT,
    estimated_relabel_cost REAL
);

-- Missing descriptions
SELECT record_id, employee_id, item_code, category
FROM inventory_records
WHERE description IS NULL OR TRIM(description) = '';

-- Duplicate physical labels
SELECT physical_label, COUNT(*) AS occurrences
FROM inventory_records
GROUP BY physical_label
HAVING COUNT(*) > 1;

-- Completeness by category
SELECT category,
       COUNT(*) AS total_records,
       SUM(CASE WHEN description IS NULL OR TRIM(description) = '' THEN 1 ELSE 0 END) AS missing_records,
       ROUND(100.0 * SUM(CASE WHEN description IS NOT NULL AND TRIM(description) <> '' THEN 1 ELSE 0 END) / COUNT(*), 1) AS completeness_pct
FROM inventory_records
GROUP BY category
ORDER BY completeness_pct;

-- Resolution backlog
SELECT resolution_status, COUNT(*) AS record_count
FROM inventory_records
GROUP BY resolution_status;
