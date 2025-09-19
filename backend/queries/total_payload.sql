-- Query untuk mendapatkan total payload
-- Ganti dengan query asli Anda
SELECT 
    COALESCE(SUM(payload_value), 0) as total_payload
FROM your_payload_table 
WHERE date_column >= CURRENT_DATE - INTERVAL '30 days';