# Portofolio Akademik Teosofi Hidayah Agung

Saya mahasiswa S2 Matematika di Institut Teknologi Sepuluh Nopember dengan minat akademik di bidang analisis dan aljabar.

[Buka situs](https://tetewheroez.github.io/academic-pages/) · [ORCID](https://orcid.org/0009-0000-6049-5496)

## Isi situs

- Riwayat pendidikan, beasiswa, dan pencapaian. [Profil](https://tetewheroez.github.io/academic-pages/id/)
- Pengalaman sebagai asisten Kalkulus serta Algoritma dan Pemrograman. [Pengajaran](https://tetewheroez.github.io/academic-pages/id/teaching/)
- Proyek dari repositori yang saya pin di GitHub. [Portofolio](https://tetewheroez.github.io/academic-pages/id/portfolio/)
- CV yang dapat dibaca langsung di penampil PDF. [CV](https://tetewheroez.github.io/academic-pages/id/cv/)

Situs tersedia dalam bahasa Indonesia, Inggris, dan Jepang. Pengunjung dapat mengganti bahasa lewat **EN / ID / JP** di header.

## Menjalankan secara lokal

Siapkan Ruby dengan Bundler serta Node.js dengan npm. Jalankan perintah berikut dari folder repo.

```sh
bundle install
npm install
npm run build:js
bundle exec jekyll serve --host localhost --port 4000
```

Buka [preview lokal](http://localhost:4000/academic-pages/). Jalankan ulang Jekyll setelah mengubah `_config.yml`. Menu CV pada preview muncul saat salinan PDF tersedia di `files/cv.pdf`.

## Mengelola isi situs

- Identitas, foto profil, dan tautan di sidebar diatur di [`_config.yml`](_config.yml).
- Halaman dalam tiga bahasa ada di [`_pages/`](_pages/). Teks profil bahasa Inggris ada di [`_includes/home-en.md`](_includes/home-en.md).
- Entri pengajaran dan detail proyek ada di [`_teaching/`](_teaching/) dan [`_portfolio/`](_portfolio/).

## Publikasi

Situs dibangun dengan Jekyll dan dipublikasikan ke GitHub Pages saat ada push ke `master`, melalui jadwal harian, atau saat workflow dijalankan manual. Saat build, GitHub Actions menyinkronkan daftar proyek yang di-pin beserta deskripsinya dan mengambil PDF CV melalui Actions Secrets. [Workflow publikasi](.github/workflows/jekyll.yml)

Situs ini menggunakan tema [Academic Pages](https://academicpages.github.io/). Lisensi template tercantum di [LICENSE](LICENSE).
