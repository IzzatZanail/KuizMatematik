# Ekspedisi Nombor

Permainan latihan Matematik Bahasa Melayu untuk Tahun 1 hingga Tahun 6. Aplikasi statik tanpa pemasangan pakej. Bank soalan permainan merujuk topik dan gaya item daripada `Bank_Soalan_Matematik_Tahun_1-6_Lengkap.docx` yang dibekalkan pengguna.

## Jalankan

1. Buka `index.html` dalam pelayar web, atau jalankan `python -m http.server 8000` dalam folder ini.
2. Buka `http://localhost:8000`.
3. Pilih Tahun dan tekan **Mula ekspedisi**.

## Kandungan dan status silibus

Dokumen rujukan menyusun 7–9 topik bagi setiap Tahun dan menyediakan contoh latihan serta skema jawapan. `questions.js` menggunakan susunan topik dan gaya soalan dalam dokumen itu untuk menjana variasi baharu setiap sesi, termasuk operasi, pecahan, wang, masa, ukuran, geometri, data, nisbah dan algebra pada Tahun yang berkenaan. Skema jawapan asal tidak dipindahkan secara automatik; setiap variasi permainan mengira jawapan dan menyertakan huraian.

- Dokumen yang dilampirkan menyatakan skop umum KSSR Semakan 2017, tetapi bukan dokumen rasmi KPM yang mengesahkan pemetaan standard setiap item. Beberapa contoh juga menunjukkan julat nombor/format yang wajar disemak untuk kesesuaian Tahun. Maka, kandungan permainan ialah **variasi latihan berasaskan rujukan**, bukan bukti pematuhan DSKP terkini.
- Status rujukan dan batasan ini dipaparkan dalam permainan dan pandangan guru. Permainan ini bukan produk rasmi KPM atau UASA.
- Guru perlu menyemak item dengan DSKP dan dokumen penjajaran KPM semasa sebelum penggunaan berasaskan standard khusus.
- KPM menerbitkan [Surat Siaran Bil. 6 Tahun 2024](https://www.moe.gov.my/surat-siaran-kpm-bil-6-tahun-2024) mengenai Dokumen Penjajaran KSSR Edisi 3 bagi Sains dan Matematik Tahap I; rujukan ini tidak mengesahkan bank DOCX atau kandungan Tahun 4–6.

## Menyemak dan mengemas kini soalan

Kandungan dan penjana variasi berada dalam `questions.js`, terpisah daripada paparan dan logik dalam `game.js`. Setiap Tahun mempunyai 36 variasi asas dan sesi memilih 20 item tanpa penggantian. Item menggunakan `numeric` atau `choice`, dengan jawapan, pilihan munasabah dan huraian. Ubah `QUESTION_BANK.verified` kepada `true` hanya selepas kandungan dipadankan dan disemak oleh guru mengikut dokumen KPM yang sesuai.

Kocokan menggunakan Fisher–Yates dengan penjana rawak berbenih. Dalam konsol pelayar, jalankan `startGame(3, 12345)` untuk Tahun 3 dengan seed tetap. ID item unik dalam setiap bank; soalan boleh berulang pada permainan akan datang kerana sejarah permainan tidak disimpan.

Pandangan guru/ibu bapa membolehkan semakan bank item, jawapan, huraian, rasional dan keputusan sesi terakhir.

## PWA dan pakej pengeluaran

- `index.html` menggunakan viewport mudah alih, ikon dan manifest `manifest.webmanifest`.
- `responsive.css` menetapkan susun atur mudah alih sebagai asas, kemudian menambah susun atur skrin lebar melalui `min-width`.
- `sw.js` menyimpan app shell dalam cache supaya permainan boleh dibuka semula tanpa rangkaian selepas lawatan pertama.
- PWA/service worker perlu dihidangkan melalui HTTPS (atau `localhost` semasa pembangunan); buka terus sebagai `file://` tidak mengaktifkan service worker.

### Bina folder untuk muat naik

Dalam PowerShell dari folder projek:

```powershell
./build.ps1
```

Hasil siap berada dalam `dist/`. Muat naik **kandungan dalam `dist/`** ke direktori akar laman web hosting anda. Kekalkan struktur `icons/`; jangan muat naik fail sumber atau DOCX yang tidak diperlukan. Pastikan hosting menyajikan `sw.js` dari akar skop aplikasi dan laman menggunakan HTTPS.

Untuk GitHub Pages, workflow `.github/workflows/deploy.yml` membina `dist/` dan menerbitkannya apabila ada push ke `main`. Selepas menambah remote repositori GitHub sebenar dan menolak branch `main`, semak tab **Actions** sehingga deploy berjaya. URL Pages akan muncul dalam job deployment. Pautan aset relatif menjadikan aplikasi serasi dengan URL projek Pages di bawah `/owner/repository/`.

### Tambah ke Skrin Utama

- **Chrome Android:** buka URL HTTPS, tekan menu `⋮` → **Install and create shortcut** → **Install** apabila pilihan itu tersedia. [Panduan rasmi Chrome](https://support.google.com/chrome/answer/9658361?co=GENIE.Platform%3DAndroid&hl=en-EN)
- **Huawei Browser:** buka laman, tekan menu di bahagian bawah kanan → **添加至 / Add to** → **桌面 / Home screen**; label boleh berubah mengikut versi. [Panduan rasmi Huawei](https://consumer.huawei.com/cn/support/content/zh-cn00448896/)
