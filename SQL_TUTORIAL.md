# 📝 Tutorial Mengganti SQL Queries

## 🎯 Lokasi File SQL

File SQL query berada di folder: `/app/backend/queries/`

### File yang perlu diupdate:

1. **`total_payload.sql`** - Query untuk total payload PUMA
2. **`ytd_branch_cities.sql`** - Query untuk data YTD branch dan cities
3. **`payload_ytd.sql`** - Query untuk YTD PUMA spesifik

## 🔧 Cara Mengganti Query

### Option 1: Via Dashboard (Recommended)
1. Buka dashboard: https://indonesian-chat-3.preview.emergentagent.com
2. Login ke server atau gunakan code editor online

### Option 2: Via SSH/Terminal
```bash
# Connect ke server dan edit file
nano /app/backend/queries/total_payload.sql
nano /app/backend/queries/ytd_branch_cities.sql
nano /app/backend/queries/payload_ytd.sql
```

### Option 3: Via File Manager
Upload file SQL baru ke lokasi yang sama

## 📊 Format Query yang Expected

### 1. total_payload.sql
```sql
-- Query harus return 1 kolom: total_payload (dalam bytes atau TB)
SELECT 
    SUM(your_payload_column) as total_payload
FROM your_table_name 
WHERE your_conditions;
```

### 2. ytd_branch_cities.sql  
```sql
-- Query harus return 3 kolom: kategori, growth, max_date
SELECT 
    'Puma' as kategori,
    growth_percentage as growth,
    max_update_date as max_date
FROM your_puma_table
UNION ALL
SELECT 
    'Branch ' + branch_name as kategori,
    growth_percentage as growth,
    max_update_date as max_date  
FROM your_branch_table
UNION ALL
SELECT 
    'Kabupaten ' + kabupaten_name as kategori,
    growth_percentage as growth,
    max_update_date as max_date
FROM your_kabupaten_table;
```

### 3. payload_ytd.sql
```sql
-- Query harus return 5 kolom: payload_2024, payload_2025, growth, max_date_2024, max_date_2025
SELECT 
    payload_2024,
    payload_2025,
    ((payload_2025 - payload_2024) / payload_2024 * 100) as growth,
    max_date_2024,
    max_date_2025
FROM your_ytd_comparison_table;
```

## 📁 File Excel Location

### MARSMA Files:
- Path: `/app/backend/marsma/marsma.xlsx`
- Ganti file dengan Excel asli Anda

### USO MP3T Files:  
- Path: `/app/backend/uso/uso.xlsx`
- Ganti file dengan Excel asli Anda

## 🔄 Restart Setelah Update

Setelah mengganti file SQL atau Excel, restart backend:
```bash
sudo supervisorctl restart backend
```

## ✅ Test Query

Untuk test apakah query bekerja:
1. Buka dashboard
2. Cek apakah data payload, YTD muncul dengan benar
3. Test bot command: `/payload`, `/ytd`, `/ytdpuma`

## 🔐 Database Connection

Connection ke PostgreSQL sudah dikonfigurasi:
- Host: 10.54.68.244
- Port: 5432  
- Database: production
- User: aldisus

Jika ada masalah koneksi, bot akan fallback ke demo data.

## 📞 Support

Jika ada masalah dengan query atau perlu bantuan:
1. Cek log: `tail -f /var/log/supervisor/backend.err.log`
2. Test query di database langsung
3. Pastikan format return query sesuai expected format di atas