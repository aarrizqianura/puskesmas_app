-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Waktu pembuatan: 13 Nov 2025 pada 12.04
-- Versi server: 10.4.28-MariaDB
-- Versi PHP: 8.2.4

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `db_puskesmas`
--

-- --------------------------------------------------------

--
-- Struktur dari tabel `data_jabatan`
--

CREATE TABLE `data_jabatan` (
  `ID_Jabatan` varchar(250) NOT NULL,
  `Nama_Jabatan` varchar(250) DEFAULT NULL,
  `Level_Jabatan` varchar(25) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `data_jabatan`
--

INSERT INTO `data_jabatan` (`ID_Jabatan`, `Nama_Jabatan`, `Level_Jabatan`) VALUES
('J01', 'Bidan Pelaksana', '1'),
('J02', 'Administrator', '2'),
('J03', 'Kepala Klinik', '3');

-- --------------------------------------------------------

--
-- Struktur dari tabel `data_pasien`
--

CREATE TABLE `data_pasien` (
  `ID_Pasien` varchar(16) NOT NULL,
  `ID_Wilayah` varchar(20) DEFAULT NULL,
  `ID_Pegawai` varchar(20) DEFAULT NULL,
  `Alamat_Pasien` varchar(250) DEFAULT NULL,
  `BBL` int(11) DEFAULT NULL,
  `Jenis_Kelamin_Bayi` varchar(1) DEFAULT NULL,
  `KTP_Suami` varchar(16) DEFAULT NULL,
  `Nama_Anak` varchar(16) DEFAULT NULL,
  `Nama_Ibu` varchar(250) DEFAULT NULL,
  `Nama_Suami` varchar(250) DEFAULT NULL,
  `Tgl_Lahir` varchar(250) DEFAULT NULL,
  `KTP_IBU` varchar(250) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `data_pasien`
--

INSERT INTO `data_pasien` (`ID_Pasien`, `ID_Wilayah`, `ID_Pegawai`, `Alamat_Pasien`, `BBL`, `Jenis_Kelamin_Bayi`, `KTP_Suami`, `Nama_Anak`, `Nama_Ibu`, `Nama_Suami`, `Tgl_Lahir`, `KTP_IBU`) VALUES
('S001', 'W01', 'P001', 'Jl Mawar 1', 3, 'L', '5432109876543210', 'Bayi A', 'Anita Sari', 'Joko Susilo', '2023-11-01', '1234567890123456'),
('S002', 'W02', 'P001', 'Jl Anggrek 5', 3, 'P', '0987654321098765', 'Bayi B', 'Desi Ratna', 'Taufik H', '2023-10-25', '6789012345678901');

-- --------------------------------------------------------

--
-- Struktur dari tabel `data_pegawai`
--

CREATE TABLE `data_pegawai` (
  `ID_Pegawai` varchar(20) NOT NULL,
  `ID_Jabatan` varchar(250) DEFAULT NULL,
  `Password` varchar(250) DEFAULT NULL,
  `Nama_Pegawai` varchar(250) DEFAULT NULL,
  `No_Telp_Pegawai` varchar(15) DEFAULT NULL,
  `Alamat_Peg` varchar(250) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `data_pegawai`
--

INSERT INTO `data_pegawai` (`ID_Pegawai`, `ID_Jabatan`, `Password`, `Nama_Pegawai`, `No_Telp_Pegawai`, `Alamat_Peg`) VALUES
('P001', 'J01', 'bidan123', 'Siti Aminah', '081212345678', 'Jl Mawar No 1'),
('P002', 'J02', 'admin456', 'Budi Santoso', '085798765432', 'Jl Anggrek No 5'),
('P003', 'J03', 'kepala789', 'Rina Dewi', '087855443322', 'Jl Melati No 10');

-- --------------------------------------------------------

--
-- Struktur dari tabel `data_wilayah`
--

CREATE TABLE `data_wilayah` (
  `ID_Wilayah` varchar(20) NOT NULL,
  `nomor_RW` int(11) DEFAULT NULL,
  `Nama_Kelurahan` varchar(250) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `data_wilayah`
--

INSERT INTO `data_wilayah` (`ID_Wilayah`, `nomor_RW`, `Nama_Kelurahan`) VALUES
('W01', 1, 'Suka Maju'),
('W02', 2, 'Aman Damai'),
('W03', 3, 'Sentosa Indah');

-- --------------------------------------------------------

--
-- Struktur dari tabel `riwayat_pemeriksaan_awal`
--

CREATE TABLE `riwayat_pemeriksaan_awal` (
  `ID_P_awal` varchar(20) NOT NULL,
  `ID_P_Lanjutan` varchar(200) DEFAULT NULL,
  `ID_Pasien` varchar(16) DEFAULT NULL,
  `ID_Pegawai` varchar(20) DEFAULT NULL,
  `Kriteria_Pasien` varchar(250) DEFAULT NULL,
  `Tanggal_Pemeriksaan` datetime DEFAULT NULL,
  `4T` varchar(250) DEFAULT NULL,
  `ALKI` varchar(250) DEFAULT NULL,
  `BB_dan_TB` varchar(250) DEFAULT NULL,
  `Gol_Darah` varchar(250) DEFAULT NULL,
  `Hamil_Ke` int(11) DEFAULT NULL,
  `HB` varchar(250) DEFAULT NULL,
  `Ibu_Nifas` varchar(250) DEFAULT NULL,
  `Imunisasi_T` varchar(250) DEFAULT NULL,
  `Jarak_Kehamilan` varchar(250) DEFAULT NULL,
  `Jumlah_Anak` int(11) DEFAULT NULL,
  `KB_Pasca_Persalinan` varchar(250) DEFAULT NULL,
  `Kunjungan_Balita` varchar(250) DEFAULT NULL,
  `Kunjungan_Bayi` varchar(250) DEFAULT NULL,
  `LILA_dan_IMT` varchar(250) DEFAULT NULL,
  `Pendeteksi_Faktor_Resiko` varchar(250) DEFAULT NULL,
  `TENSI_ROT_MAP` varchar(250) DEFAULT NULL,
  `Umur_Kehamilan` int(11) DEFAULT NULL,
  `Status_Gakin` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Struktur dari tabel `riwayat_pemeriksaan_lanjutan`
--

CREATE TABLE `riwayat_pemeriksaan_lanjutan` (
  `ID_P_Lanjutan` varchar(200) NOT NULL,
  `ID_Pegawai` varchar(20) DEFAULT NULL,
  `ID_P_awal` varchar(20) DEFAULT NULL,
  `Kunjungan_Ibu` varchar(250) DEFAULT NULL,
  `Penolong_Persalinan` varchar(250) DEFAULT NULL,
  `Status_Kelahiran` varchar(250) DEFAULT NULL,
  `Berat_Badan_Lahir` int(11) DEFAULT NULL,
  `Jenis_Kel_Bayi_Lahir` varchar(1) DEFAULT NULL,
  `Kunjungan_Nifas` datetime DEFAULT NULL,
  `Ket_Kehamilan` varchar(250) DEFAULT NULL,
  `Hasil_Penimbangan_Bayi` varchar(250) DEFAULT NULL,
  `Imunisasi_Bayi` varchar(250) DEFAULT NULL,
  `Ket_Meninggal` varchar(250) DEFAULT NULL,
  `Ket_Bayi` varchar(250) DEFAULT NULL,
  `Status_Pertumbuhan_Balita` varchar(250) DEFAULT NULL,
  `Ket_Balita` varchar(250) DEFAULT NULL,
  `Kunjungan_KB` int(11) DEFAULT NULL,
  `Ket_KB` varchar(250) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Indexes for dumped tables
--

--
-- Indeks untuk tabel `data_jabatan`
--
ALTER TABLE `data_jabatan`
  ADD PRIMARY KEY (`ID_Jabatan`);

--
-- Indeks untuk tabel `data_pasien`
--
ALTER TABLE `data_pasien`
  ADD PRIMARY KEY (`ID_Pasien`),
  ADD KEY `ID_Wilayah` (`ID_Wilayah`),
  ADD KEY `ID_Pegawai` (`ID_Pegawai`);

--
-- Indeks untuk tabel `data_pegawai`
--
ALTER TABLE `data_pegawai`
  ADD PRIMARY KEY (`ID_Pegawai`),
  ADD KEY `ID_Jabatan` (`ID_Jabatan`);

--
-- Indeks untuk tabel `data_wilayah`
--
ALTER TABLE `data_wilayah`
  ADD PRIMARY KEY (`ID_Wilayah`);

--
-- Indeks untuk tabel `riwayat_pemeriksaan_awal`
--
ALTER TABLE `riwayat_pemeriksaan_awal`
  ADD PRIMARY KEY (`ID_P_awal`),
  ADD KEY `ID_P_Lanjutan` (`ID_P_Lanjutan`),
  ADD KEY `ID_Pasien` (`ID_Pasien`),
  ADD KEY `ID_Pegawai` (`ID_Pegawai`);

--
-- Indeks untuk tabel `riwayat_pemeriksaan_lanjutan`
--
ALTER TABLE `riwayat_pemeriksaan_lanjutan`
  ADD PRIMARY KEY (`ID_P_Lanjutan`),
  ADD KEY `ID_Pegawai` (`ID_Pegawai`);

--
-- Ketidakleluasaan untuk tabel pelimpahan (Dumped Tables)
--

--
-- Ketidakleluasaan untuk tabel `data_pasien`
--
ALTER TABLE `data_pasien`
  ADD CONSTRAINT `data_pasien_ibfk_1` FOREIGN KEY (`ID_Wilayah`) REFERENCES `data_wilayah` (`ID_Wilayah`),
  ADD CONSTRAINT `data_pasien_ibfk_2` FOREIGN KEY (`ID_Pegawai`) REFERENCES `data_pegawai` (`ID_Pegawai`);

--
-- Ketidakleluasaan untuk tabel `data_pegawai`
--
ALTER TABLE `data_pegawai`
  ADD CONSTRAINT `data_pegawai_ibfk_1` FOREIGN KEY (`ID_Jabatan`) REFERENCES `data_jabatan` (`ID_Jabatan`);

--
-- Ketidakleluasaan untuk tabel `riwayat_pemeriksaan_awal`
--
ALTER TABLE `riwayat_pemeriksaan_awal`
  ADD CONSTRAINT `riwayat_pemeriksaan_awal_ibfk_1` FOREIGN KEY (`ID_P_Lanjutan`) REFERENCES `riwayat_pemeriksaan_lanjutan` (`ID_P_Lanjutan`),
  ADD CONSTRAINT `riwayat_pemeriksaan_awal_ibfk_2` FOREIGN KEY (`ID_Pasien`) REFERENCES `data_pasien` (`ID_Pasien`),
  ADD CONSTRAINT `riwayat_pemeriksaan_awal_ibfk_3` FOREIGN KEY (`ID_Pegawai`) REFERENCES `data_pegawai` (`ID_Pegawai`);

--
-- Ketidakleluasaan untuk tabel `riwayat_pemeriksaan_lanjutan`
--
ALTER TABLE `riwayat_pemeriksaan_lanjutan`
  ADD CONSTRAINT `riwayat_pemeriksaan_lanjutan_ibfk_1` FOREIGN KEY (`ID_Pegawai`) REFERENCES `data_pegawai` (`ID_Pegawai`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
