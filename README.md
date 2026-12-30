# AripWall-Kalkulator Dinding
**by Arip & Interex Studios**

Aplikasi kalkulator kebutuhan material pasangan dinding presisi teknik sipil, **100% offline** (HTML tunggal + PWA + Capacitor Android).
- **App ID:** `com.interexstudios.aripwall`
- **App Name:** `AripWall`

---

## Struktur Paket
- `www/index.html` — Aplikasi lengkap AripWall (zero CDN / offline penuh)
- `www/manifest.json` & `www/sw.js` — Konfigurasi PWA offline
- `www/icon-192.png`, `www/icon-512.png`, `www/icon.svg` — Ikon aplikasi
- `scripts/generate-icons.py` — Script regenerasi ikon PNG (opsional)
- `package.json` & `capacitor.config.json` — Konfigurasi Capacitor Android
- `.github/workflows/build-android.yml` — Build otomatis `app-debug.apk` & `app-release.aab`

---

## (a) Setup & Push ke GitHub dari Termux

1. Install kebutuhan dasar di Termux:
   ```bash
   pkg update && pkg upgrade -y
   pkg install git unzip -y
   ```
2. Ekstrak file zip proyek:
   ```bash
   unzip AripWall-Android-Project.zip -d AripWall
   cd AripWall
   ```
3. Buat repository baru (kosong, tanpa README) di GitHub, misalnya `aripwall-app`.
4. Inisialisasi Git & push ke GitHub (pastikan termasuk folder tersembunyi `.github`):
   ```bash
   git init -b main
   git add -A
   git status
   git commit -m "Initial commit AripWall by Arip & Interex Studios"
   git remote add origin https://github.com/USERNAME_ANDA/aripwall-app.git
   git push -u origin main
   ```
   *(Gunakan Personal Access Token GitHub sebagai password saat diminta push HTTPS.)*

---

## (b) Mengunduh APK & AAB dari GitHub Actions

1. Buka repository `aripwall-app` di browser.
2. Klik tab **Actions**.
3. Pilih workflow **Build AripWall Android (APK & AAB)** yang sedang/sudah selesai berjalan (centang hijau ±2–4 menit).
4. Scroll ke bagian **Artifacts** di halaman bawah.
5. Unduh:
   - **`AripWall-debug-apk`** → berisi `app-debug.apk` (bisa langsung di-install di HP Android).
   - **`AripWall-release-aab`** → berisi `app-release.aab` (untuk distribusi / Google Play Console).

> **Catatan Signing AAB (Opsional untuk Play Store):**
> Secara default `app-release.aab` dihasilkan dalam kondisi *unsigned* agar build selalu sukses. Untuk menghasilkan AAB *signed*, tambahkan 4 Repository Secrets di **Settings → Secrets and variables → Actions**:
> `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, dan `KEY_PASSWORD`.

---

## Penggunaan Cepat Offline (Tanpa Build)
Buka langsung file `www/index.html` di browser HP maupun PC — seluruh fitur kalkulasi, efek suara Web Audio API, dan cetak PDF A4 langsung berjalan tanpa internet.
