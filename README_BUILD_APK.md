# Panduan Build APK — e-electricsmart (Android & iOS)

Paket proyek ini siap dikompilasi menjadi file **.apk** (Android) maupun **.ipa** (iPhone/iOS) menggunakan **Capacitor**.

## Cara 1: Build APK Otomatis di Cloud (Tanpa Install Android Studio)
1. Ekstrak file ZIP ini.
2. Buat repository baru (gratis) di [GitHub](https://github.com/new) dan unggah seluruh isi folder ini (termasuk folder `.github/workflows/build-apk.yml`).
3. Buka tab **Actions** di repository GitHub Anda.
4. Klik workflow **Build e-electricsmart APK** lalu tekan **Run workflow**.
5. Tunggu sekitar 2–4 menit hingga selesai, lalu unduh **`e-electricsmart-apk`** di bagian **Artifacts** (di dalamnya terdapat file `e-electricsmart-debug.apk` yang siap diinstal di HP Android).

## Cara 2: Build APK Lokal di PC / Laptop (Android Studio / SDK)
Pastikan Node.js 20+, Java 17, dan Android SDK sudah terpasang, lalu jalankan di terminal:
```bash
npm install
npx cap add android
npx cap sync android
cd android
./gradlew assembleDebug
```
Hasil file APK berada di: `android/app/build/outputs/apk/debug/app-debug.apk`.

## Build untuk iPhone (iOS)
Di Mac dengan Xcode terpasang:
```bash
npm install
npx cap add ios
npx cap sync ios
npx cap open ios
```
Lalu lakukan **Archive / Build** melalui Xcode.
