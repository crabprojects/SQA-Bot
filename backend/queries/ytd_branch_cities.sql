-- Query untuk mendapatkan data YTD branch dan cities
-- Ganti dengan query asli Anda
SELECT 
    'Puma' as kategori,
    15.25 as growth,
    CURRENT_DATE as max_date
UNION ALL
SELECT 
    'Branch Jakarta' as kategori,
    12.50 as growth,
    CURRENT_DATE as max_date
UNION ALL
SELECT 
    'Kabupaten Bandung' as kategori,
    18.75 as growth,
    CURRENT_DATE as max_date;