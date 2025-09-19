-- Query untuk mendapatkan payload YTD PUMA
-- Ganti dengan query asli Anda
SELECT 
    1048576 as payload_2024,  -- dalam bytes
    1572864 as payload_2025,  -- dalam bytes
    25.50 as growth,
    '2024-12-31'::date as max_date_2024,
    CURRENT_DATE as max_date_2025;