# 🤖 Kelar.In - Discord Studio Bot System

**Kelar.In** adalah Bot Discord asisten manajemen kantor digital (Digital Agency). Bot ini bertugas mengatur struktur server, mengelola hak akses role (Client vs Core Team), memonitor kesehatan server, dan mengintegrasikan notifikasi dari GitHub & Trello.

---

## 🏗️ Architecture & Zoning
Server Discord dibagi menjadi 3 Zona Keamanan yang diatur otomatis oleh Bot:

### 1️⃣ ZONA 1: FRONT OFFICE (Public/Client)
* **Akses:** Core Team & Clients.
* **Channel:** `welcome-rules`, `portfolio`, `status`, `client-lounge`.
* **Fungsi:** Area penerima tamu dan diskusi dengan klien.

### 2️⃣ ZONA 2: AUTOMATION CENTER (System Only)
* **Akses:** Core Team Only (Hidden for Clients).
* **Channel:** `github-logs`, `trello-updates`, `leads`, `server-monitor`.
* **Fungsi:** Pusat notifikasi webhook (GitHub Push/PR, Trello Cards) & Health Check.

### 3️⃣ ZONA 3: THE KITCHEN (Internal Dev)
* **Akses:** Core Team Only (Hidden for Clients).
* **Channel:** `war-room`, `backend-dev`, `frontend-ui`, `credentials`.
* **Fungsi:** Area kerja developer dan diskusi rahasia.

---

## 🛠️ Tech Stack
* **Language:** Python 3.10+
* **Framework:** `discord.py` (Bot) + `FastAPI` (Webhooks)
* **Package Manager:** `uv` (Ultra fast pip replacement)
* **Utilities:** `psutil` (Server Monitoring), `python-dotenv` (Config)

---

## 🚀 Installation & Setup

### 1. Clone & Install Dependencies
Pastikan Anda sudah menginstall `uv`.
```bash
git clone <repository-url>
cd kelarin-bot
uv sync
```

### 2. Konfigurasi Environment
Buat file .env dan isi dengan kredensial Anda:
```bash
cp .env .env.example
```

### 3. Menjalankan Bot
Gunakan perintah ini untuk menjalankan Bot sekaligus Web Server (FastAPI):
```bash
uv run main.py
```

## 🎮 Commands List

### 👮 Administrator Commands
*(Hanya bisa digunakan oleh user dengan izin Administrator)*

| Command | Parameter | Fungsi | Contoh Penggunaan |
| :--- | :--- | :--- | :--- |
| **`!setup_server`** | - | **Inisialisasi Server.** Membuat otomatis Zona 1, 2, 3, Channel, dan Role. Jalankan ini pertama kali. | `!setup_server` |
| **`!add_team`** | `@user` | **Promosi User.** Mengangkat member menjadi **Core Team** (Membuka akses ke Zona 2 & 3). | `!add_team @Chandra` |
| **`!publish_guide`** | - | **Info Server.** Mengirim panduan visual (Embed) berisi penjelasan Zona ke channel `#welcome-rules`. | `!publish_guide` |

### 🛠️ Utility & Monitoring
*(Bisa digunakan oleh Core Team)*

| Command | Parameter | Fungsi | Contoh Penggunaan |
| :--- | :--- | :--- | :--- |
| **`!check_health`** | - | **Cek Kesehatan.** Menampilkan status penggunaan CPU, RAM, dan Disk server host bot saat ini. | `!check_health` |
| **`!ping`** | - | **Cek Koneksi.** Mengecek latency (ping) respons bot ke Discord. | `!ping` |

---

### ℹ️ Catatan Sistem Otomatis
Selain perintah di atas, bot menjalankan fitur otomatis berikut:
* **Auto-Role:** Setiap member baru yang join otomatis mendapatkan role **Valued Client** (Hanya akses Zona 1).
* **Auto-Monitor:** Bot mengirim laporan kesehatan server setiap **1 Jam** ke channel `#server-monitor`.


