-- Query untuk mendapatkan data YTD branch dan cities
-- Ganti dengan query asli Anda
-- SELECT 
--     'Puma' as kategori,
--     15.25 as growth,
--     CURRENT_DATE as max_date
-- UNION ALL
-- SELECT 
--     'Branch Jakarta' as kategori,
--     12.50 as growth,
--     CURRENT_DATE as max_date
-- UNION ALL
-- SELECT 
--     'Kabupaten Bandung' as kategori,
--     18.75 as growth,
--     CURRENT_DATE as max_date;

-- WITH batas AS (
--     SELECT MAX(tanggal) AS max_date_2025
--     FROM "R11_Puma".payload_traffic_oss_zte_2023_2025
--     WHERE EXTRACT(YEAR FROM tanggal) = 2025
-- ),
-- batas_2024 AS (
--     SELECT MAKE_DATE(
--         2024, 
--         EXTRACT(MONTH FROM max_date_2025)::int, 
--         EXTRACT(DAY FROM max_date_2025)::int
--     ) AS max_date_2024
--     FROM batas
-- ),
-- puma_total AS (
--     SELECT 
--         'Puma' AS kategori,
--         EXTRACT(YEAR FROM p.tanggal) AS tahun,
--         SUM(p.total_payload_mb)::numeric AS payload
--     FROM "R11_Puma".payload_traffic_oss_zte_2023_2025 p, batas, batas_2024
--     WHERE (EXTRACT(YEAR FROM p.tanggal) = 2024 AND p.tanggal <= batas_2024.max_date_2024)
--        OR (EXTRACT(YEAR FROM p.tanggal) = 2025 AND p.tanggal <= batas.max_date_2025)
--     GROUP BY kategori, tahun
-- ),
-- branch_total AS (
--     SELECT 
--         'Branch ' || n.new_ns_4 AS kategori,
--         EXTRACT(YEAR FROM p.tanggal) AS tahun,
--         SUM(p.total_payload_mb)::numeric AS payload
--     FROM "R11_Puma".payload_traffic_oss_zte_2023_2025 p
--     JOIN "R11_Puma".puma_new_ns n ON UPPER(p.kota_kabupaten) = UPPER(n.city),
--     batas, batas_2024
--     WHERE n.new_ns_4 ILIKE ANY(ARRAY['Ambon','Jayapura','Manokwari','Sorong','Timika'])
--       AND (
--         (EXTRACT(YEAR FROM p.tanggal) = 2024 AND p.tanggal <= batas_2024.max_date_2024) OR
--         (EXTRACT(YEAR FROM p.tanggal) = 2025 AND p.tanggal <= batas.max_date_2025)
--     )
--     GROUP BY n.new_ns_4, tahun
-- ),
-- kab_total AS (
--     SELECT 
--         p.kota_kabupaten AS kategori,
--         EXTRACT(YEAR FROM p.tanggal) AS tahun,
--         SUM(p.total_payload_mb)::numeric AS payload
--     FROM "R11_Puma".payload_traffic_oss_zte_2023_2025 p, batas, batas_2024
--     WHERE (EXTRACT(YEAR FROM p.tanggal) = 2024 AND p.tanggal <= batas_2024.max_date_2024)
--        OR (EXTRACT(YEAR FROM p.tanggal) = 2025 AND p.tanggal <= batas.max_date_2025)
--     GROUP BY p.kota_kabupaten, tahun
-- ),
-- all_data AS (
--     SELECT * FROM puma_total
--     UNION ALL
--     SELECT * FROM branch_total
--     UNION ALL
--     SELECT * FROM kab_total
-- ),
-- growth AS (
--     SELECT 
--         kategori,
--         ROUND(
--             (
--                 MAX(CASE WHEN tahun = 2025 THEN payload END) -
--                 MAX(CASE WHEN tahun = 2024 THEN payload END)
--             ) / NULLIF(MAX(CASE WHEN tahun = 2024 THEN payload END), 0) * 100
--         , 2) AS ytd_growth_percent
--     FROM all_data
--     GROUP BY kategori
-- )
-- SELECT * 
-- FROM growth
-- ORDER BY 
--     CASE 
--         WHEN kategori = 'Puma' THEN 0
--         WHEN kategori LIKE 'Branch Ambon%' THEN 1
--         WHEN kategori LIKE 'Branch Jayapura%' THEN 2
--         WHEN kategori LIKE 'Branch Manokwari%' THEN 3
--         WHEN kategori LIKE 'Branch Sorong%' THEN 4
--         WHEN kategori LIKE 'Branch Timika%' THEN 5
--         ELSE 6
--     END,
--     kategori;

-- WITH batas AS (
--     SELECT MAX(tanggal) AS max_date_2025
--     FROM "R11_Puma".payload_traffic_oss_zte_2023_2025
--     WHERE EXTRACT(YEAR FROM tanggal) = 2025
-- ),
-- batas_2024 AS (
--     SELECT MAKE_DATE(
--         2024, 
--         EXTRACT(MONTH FROM max_date_2025)::int, 
--         EXTRACT(DAY FROM max_date_2025)::int
--     ) AS max_date_2024,
--     max_date_2025
--     FROM batas
-- ),
-- puma_total AS (
--     SELECT 
--         'Puma' AS kategori,
--         EXTRACT(YEAR FROM p.tanggal) AS tahun,
--         SUM(p.total_payload_mb)::numeric AS payload
--     FROM "R11_Puma".payload_traffic_oss_zte_2023_2025 p, batas, batas_2024
--     WHERE (EXTRACT(YEAR FROM p.tanggal) = 2024 AND p.tanggal <= batas_2024.max_date_2024)
--        OR (EXTRACT(YEAR FROM p.tanggal) = 2025 AND p.tanggal <= batas.max_date_2025)
--     GROUP BY kategori, tahun
-- ),
-- branch_total AS (
--     SELECT 
--         'Branch ' || n.new_ns_4 AS kategori,
--         EXTRACT(YEAR FROM p.tanggal) AS tahun,
--         SUM(p.total_payload_mb)::numeric AS payload
--     FROM "R11_Puma".payload_traffic_oss_zte_2023_2025 p
--     JOIN "R11_Puma".puma_new_ns n ON UPPER(p.kota_kabupaten) = UPPER(n.city),
--     batas, batas_2024
--     WHERE n.new_ns_4 ILIKE ANY(ARRAY['Ambon','Jayapura','Sorong','Timika'])
--       AND (
--         (EXTRACT(YEAR FROM p.tanggal) = 2024 AND p.tanggal <= batas_2024.max_date_2024) OR
--         (EXTRACT(YEAR FROM p.tanggal) = 2025 AND p.tanggal <= batas.max_date_2025)
--     )
--     GROUP BY n.new_ns_4, tahun
-- ),
-- kab_total AS (
--     SELECT 
--         p.kota_kabupaten AS kategori,
--         EXTRACT(YEAR FROM p.tanggal) AS tahun,
--         SUM(p.total_payload_mb)::numeric AS payload
--     FROM "R11_Puma".payload_traffic_oss_zte_2023_2025 p, batas, batas_2024
--     WHERE (EXTRACT(YEAR FROM p.tanggal) = 2024 AND p.tanggal <= batas_2024.max_date_2024)
--        OR (EXTRACT(YEAR FROM p.tanggal) = 2025 AND p.tanggal <= batas.max_date_2025)
--     GROUP BY p.kota_kabupaten, tahun
-- ),
-- all_data AS (
--     SELECT * FROM puma_total
--     UNION ALL
--     SELECT * FROM branch_total
--     UNION ALL
--     SELECT * FROM kab_total
-- ),
-- growth AS (
--     SELECT 
--         kategori,
--         ROUND(
--             (
--                 MAX(CASE WHEN tahun = 2025 THEN payload END) -
--                 MAX(CASE WHEN tahun = 2024 THEN payload END)
--             ) / NULLIF(MAX(CASE WHEN tahun = 2024 THEN payload END), 0) * 100
--         , 2) AS ytd_growth_percent
--     FROM all_data
--     GROUP BY kategori
-- )
-- SELECT 
--     g.kategori,
--     g.ytd_growth_percent,
--     b.max_date_2025  -- ✅ Tambah kolom tanggal update
-- FROM growth g
-- CROSS JOIN batas b  -- ✅ Tambahkan join agar tanggal tersedia
-- ORDER BY 
--     CASE 
--         WHEN kategori = 'Puma' THEN 0
--         WHEN kategori LIKE 'Branch Ambon%' THEN 1
--         WHEN kategori LIKE 'Branch Jayapura%' THEN 2
--         WHEN kategori LIKE 'Branch Manokwari%' THEN 3
--         WHEN kategori LIKE 'Branch Sorong%' THEN 4
--         WHEN kategori LIKE 'Branch Timika%' THEN 5
--         ELSE 6
--     END,
--     kategori;




-- terpakai

-- WITH batas AS (
--     SELECT 
--         DATE '2025-09-01' AS max_date_2025,
--         DATE '2024-09-01' AS max_date_2024
-- ),
-- branch_map AS (
--     SELECT DISTINCT 
--         "Kota / Kabupaten" AS kota_kabupaten,
--         branch
--     FROM "R11_Puma".marsma
-- ),
-- puma_total AS (
--     SELECT 
--         'Puma' AS kategori,
--         EXTRACT(YEAR FROM p.tanggal) AS tahun,
--         SUM(p.total_payload_mb)::numeric AS payload
--     FROM "R11_Puma".payload_traffic_oss_zte_2023_2025 p, batas
--     WHERE (p.tanggal BETWEEN DATE '2024-01-01' AND batas.max_date_2024)
--        OR (p.tanggal BETWEEN DATE '2025-01-01' AND batas.max_date_2025)
--     GROUP BY kategori, tahun
-- ),
-- branch_total AS (
--     SELECT 
--         'Branch ' || bm.branch AS kategori,
--         EXTRACT(YEAR FROM p.tanggal) AS tahun,
--         SUM(p.total_payload_mb)::numeric AS payload
--     FROM "R11_Puma".payload_traffic_oss_zte_2023_2025 p
--     JOIN branch_map bm
--       ON UPPER(p.kota_kabupaten) = UPPER(bm.kota_kabupaten)
--     WHERE bm.branch ILIKE ANY(ARRAY['Ambon','Jayapura','Sorong','Timika'])
--       AND (
--         (p.tanggal BETWEEN DATE '2024-01-01' AND DATE '2024-09-01')
--         OR
--         (p.tanggal BETWEEN DATE '2025-01-01' AND DATE '2025-09-01')
--       )
--     GROUP BY bm.branch, tahun
-- ),
-- kab_total AS (
--     SELECT 
--         p.kota_kabupaten AS kategori,
--         EXTRACT(YEAR FROM p.tanggal) AS tahun,
--         SUM(p.total_payload_mb)::numeric AS payload
--     FROM "R11_Puma".payload_traffic_oss_zte_2023_2025 p, batas
--     WHERE (p.tanggal BETWEEN DATE '2024-01-01' AND batas.max_date_2024)
--        OR (p.tanggal BETWEEN DATE '2025-01-01' AND batas.max_date_2025)
--     GROUP BY p.kota_kabupaten, tahun
-- ),
-- all_data AS (
--     SELECT * FROM puma_total
--     UNION ALL
--     SELECT * FROM branch_total
--     UNION ALL
--     SELECT * FROM kab_total
-- ),
-- growth AS (
--     SELECT 
--         kategori,
--         ROUND(
--             (
--                 MAX(CASE WHEN tahun = 2025 THEN payload END) -
--                 MAX(CASE WHEN tahun = 2024 THEN payload END)
--             ) / NULLIF(MAX(CASE WHEN tahun = 2024 THEN payload END), 0) * 100
--         , 2) AS ytd_growth_percent
--     FROM all_data
--     GROUP BY kategori
-- )
-- SELECT 
--     g.kategori,
--     g.ytd_growth_percent,
--     b.max_date_2025
-- FROM growth g
-- CROSS JOIN batas b
-- ORDER BY 
--     CASE 
--         WHEN g.kategori = 'Puma' THEN 0
--         WHEN g.kategori LIKE 'Branch Ambon%' THEN 1
--         WHEN g.kategori LIKE 'Branch Jayapura%' THEN 2
--         WHEN g.kategori LIKE 'Branch Sorong%' THEN 3
--         WHEN g.kategori LIKE 'Branch Timika%' THEN 4
--         ELSE 5
--     END,
--     g.kategori;


WITH batas AS (
    SELECT MAX(tanggal) AS max_date_2025
    FROM "R11_Puma".payload_traffic_oss_zte_2023_2025
    WHERE EXTRACT(YEAR FROM tanggal) = 2025
),
batas_2024 AS (
    SELECT 
        MAKE_DATE(
            2024, 
            EXTRACT(MONTH FROM max_date_2025)::int, 
            EXTRACT(DAY FROM max_date_2025)::int
        ) AS max_date_2024,
        max_date_2025
    FROM batas
),
branch_map AS (
    SELECT DISTINCT 
        "Kota / Kabupaten" AS kota_kabupaten,
        branch
    FROM "R11_Puma".marsma
),
puma_total AS (
    SELECT 
        'Puma' AS kategori,
        EXTRACT(YEAR FROM p.tanggal) AS tahun,
        SUM(p.total_payload_mb)::numeric AS payload
    FROM "R11_Puma".payload_traffic_oss_zte_2023_2025 p
    CROSS JOIN batas_2024
    WHERE (p.tanggal BETWEEN DATE '2024-01-01' AND batas_2024.max_date_2024)
       OR (p.tanggal BETWEEN DATE '2025-01-01' AND batas_2024.max_date_2025)
    GROUP BY kategori, tahun
),
branch_total AS (
    SELECT 
        'Branch ' || bm.branch AS kategori,
        EXTRACT(YEAR FROM p.tanggal) AS tahun,
        SUM(p.total_payload_mb)::numeric AS payload
    FROM "R11_Puma".payload_traffic_oss_zte_2023_2025 p
    JOIN branch_map bm
      ON UPPER(p.kota_kabupaten) = UPPER(bm.kota_kabupaten)
    CROSS JOIN batas_2024
    WHERE bm.branch ILIKE ANY(ARRAY['Ambon','Jayapura','Sorong','Timika'])
      AND (
        (p.tanggal BETWEEN DATE '2024-01-01' AND batas_2024.max_date_2024)
        OR
        (p.tanggal BETWEEN DATE '2025-01-01' AND batas_2024.max_date_2025)
      )
    GROUP BY bm.branch, tahun
),
kab_total AS (
    SELECT 
        p.kota_kabupaten AS kategori,
        EXTRACT(YEAR FROM p.tanggal) AS tahun,
        SUM(p.total_payload_mb)::numeric AS payload
    FROM "R11_Puma".payload_traffic_oss_zte_2023_2025 p
    CROSS JOIN batas_2024
    WHERE (p.tanggal BETWEEN DATE '2024-01-01' AND batas_2024.max_date_2024)
       OR (p.tanggal BETWEEN DATE '2025-01-01' AND batas_2024.max_date_2025)
    GROUP BY p.kota_kabupaten, tahun
),
all_data AS (
    SELECT * FROM puma_total
    UNION ALL
    SELECT * FROM branch_total
    UNION ALL
    SELECT * FROM kab_total
),
growth AS (
    SELECT 
        kategori,
        ROUND(
            (
                MAX(CASE WHEN tahun = 2025 THEN payload END) -
                MAX(CASE WHEN tahun = 2024 THEN payload END)
            ) / NULLIF(MAX(CASE WHEN tahun = 2024 THEN payload END), 0) * 100
        , 2) AS ytd_growth_percent
    FROM all_data
    GROUP BY kategori
)
SELECT 
    g.kategori,
    g.ytd_growth_percent,
    b.max_date_2025
FROM growth g
CROSS JOIN batas_2024 b
ORDER BY 
    CASE 
        WHEN g.kategori = 'Puma' THEN 0
        WHEN g.kategori LIKE 'Branch Ambon%' THEN 1
        WHEN g.kategori LIKE 'Branch Jayapura%' THEN 2
        WHEN g.kategori LIKE 'Branch Sorong%' THEN 3
        WHEN g.kategori LIKE 'Branch Timika%' THEN 4
        ELSE 5
    END,
    g.kategori;