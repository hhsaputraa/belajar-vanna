# 🔐 Panduan Setup Environment Variables

## Daftar Isi
1. [Instalasi Dependencies](#instalasi-dependencies)
2. [Setup File .env](#setup-file-env)
3. [Verifikasi Setup](#verifikasi-setup)
4. [Troubleshooting](#troubleshooting)

---

## 📦 Instalasi Dependencies

Sebelum menjalankan aplikasi, pastikan library `python-dotenv` sudah terinstall:

```bash
pip install python-dotenv
```

Atau jika menggunakan requirements.txt:

```bash
pip install -r requirements.txt
```

---

## ⚙️ Setup File .env

### Langkah 1: Salin Template
Salin file `.env.example` menjadi `.env`:

```bash
# Windows (PowerShell)
Copy-Item .env.example .env

# Linux/Mac
cp .env.example .env
```

### Langkah 2: Isi Kredensial
Edit file `.env` dan isi dengan kredensial yang sebenarnya:

```env
# DATABASE CONFIGURATION
DB_HOST=localhost
DB_PORT=5432
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=password_database_anda_disini

# PINECONE CONFIGURATION
PINECONE_API_KEY=api_key_pinecone_anda_disini
PINECONE_ENVIRONMENT=us-east-1
PINECONE_INDEX_NAME=vanna-memory

# OLLAMA LLM CONFIGURATION
OLLAMA_MODEL=gpt-oss:120b-cloud
OLLAMA_HOST=http://localhost:11434

# USER AUTHENTICATION
ADMIN_EMAIL=admin@example.com
GUEST_EMAIL=guest@example.com
```

### Langkah 3: Pastikan .env Tidak Ter-commit
File `.env` sudah otomatis diabaikan oleh Git melalui `.gitignore`. 

**PENTING:** Jangan pernah commit file `.env` ke repository!

---

## ✅ Verifikasi Setup

### Test 1: Cek File .env Terbaca
Buat file test sederhana `test_env.py`:

```python
import os
from dotenv import load_dotenv

load_dotenv()

print("=== VERIFIKASI ENVIRONMENT VARIABLES ===")
print(f"DB_HOST: {os.getenv('DB_HOST')}")
print(f"DB_USER: {os.getenv('DB_USER')}")
print(f"DB_PASSWORD: {'***' if os.getenv('DB_PASSWORD') else 'TIDAK ADA'}")
print(f"PINECONE_API_KEY: {'***' if os.getenv('PINECONE_API_KEY') else 'TIDAK ADA'}")
print(f"OLLAMA_MODEL: {os.getenv('OLLAMA_MODEL')}")
print(f"ADMIN_EMAIL: {os.getenv('ADMIN_EMAIL')}")
```

Jalankan:
```bash
python test_env.py
```

Output yang diharapkan:
```
=== VERIFIKASI ENVIRONMENT VARIABLES ===
DB_HOST: localhost
DB_USER: postgres
DB_PASSWORD: ***
PINECONE_API_KEY: ***
OLLAMA_MODEL: gpt-oss:120b-cloud
ADMIN_EMAIL: admin@example.com
```

### Test 2: Jalankan Aplikasi
```bash
python app.py
```

Jika berhasil, aplikasi akan berjalan di `http://localhost:8000`

---

## 🔧 Troubleshooting

### Error: "No module named 'dotenv'"
**Solusi:** Install python-dotenv
```bash
pip install python-dotenv
```

### Error: Database Connection Failed
**Kemungkinan Penyebab:**
1. Password database salah di `.env`
2. PostgreSQL tidak berjalan
3. Port database salah

**Solusi:**
- Cek kredensial di file `.env`
- Pastikan PostgreSQL berjalan: `pg_ctl status`
- Cek port dengan: `netstat -an | findstr 5432`

### Error: Pinecone API Key Invalid
**Solusi:**
- Pastikan API key di `.env` benar
- Cek di dashboard Pinecone: https://app.pinecone.io/

### Environment Variables Tidak Terbaca
**Solusi:**
1. Pastikan file `.env` ada di root project
2. Pastikan `load_dotenv()` dipanggil sebelum `os.getenv()`
3. Restart aplikasi setelah mengubah `.env`

---

## 🔒 Keamanan Best Practices

### ✅ DO (Lakukan):
- Simpan kredensial di file `.env`
- Commit file `.env.example` (tanpa nilai sensitif)
- Gunakan password yang kuat
- Rotasi API keys secara berkala
- Backup file `.env` di tempat aman (tidak di Git!)

### ❌ DON'T (Jangan):
- Commit file `.env` ke Git
- Share file `.env` via email/chat
- Hardcode kredensial di kode
- Gunakan kredensial production di development
- Screenshot file `.env` dan share

---

## 📝 Catatan Tambahan

### Menggunakan Environment Variables di Production

Untuk production, jangan gunakan file `.env`. Gunakan:
- **Heroku:** Config Vars di dashboard
- **AWS:** Systems Manager Parameter Store / Secrets Manager
- **Docker:** Environment variables di docker-compose.yml atau Kubernetes secrets
- **Azure:** App Configuration / Key Vault

### Contoh Docker Compose
```yaml
version: '3.8'
services:
  vanna-app:
    build: .
    environment:
      - DB_HOST=${DB_HOST}
      - DB_PASSWORD=${DB_PASSWORD}
      - PINECONE_API_KEY=${PINECONE_API_KEY}
    env_file:
      - .env
```

---

## 📞 Bantuan

Jika masih ada masalah, cek:
1. File `.env` ada dan formatnya benar
2. Tidak ada spasi sebelum/sesudah `=`
3. Tidak ada tanda kutip di sekitar nilai (kecuali jika nilai mengandung spasi)

Contoh BENAR:
```env
DB_PASSWORD=mypassword123
```

Contoh SALAH:
```env
DB_PASSWORD = "mypassword123"  # Ada spasi dan tanda kutip tidak perlu
```

---

**Selamat! Environment variables Anda sudah aman! 🎉**

