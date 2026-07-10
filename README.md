# 🏥 Healthcare OT/ICS/SCADA Security Lab

Lab keamanan Operational Technology (OT) untuk lingkungan **rumah sakit**, dibangun dari nol di atas virtualisasi. Lab ini menyatukan sistem kontrol industri klasik (PLC/SCADA, building automation) dengan sistem klinis (pencitraan medis & rekam medis elektronik), lalu mendemonstrasikan siklus **serang (red team) → deteksi (blue team)** untuk empat protokol OT/klinis.

> ⚠️ **Disclaimer:** Seluruh aktivitas dilakukan dalam lingkungan tervirtualisasi yang **terisolasi penuh** dari jaringan produksi dan internet publik. Semua target adalah sistem milik sendiri di dalam lab. Repo ini untuk tujuan edukasi & defensif.

---

## 📌 Ringkasan

Rumah sakit adalah salah satu lingkungan OT paling kompleks sekaligus paling kurang tereksplorasi dari sisi keamanan — dan risikonya menyentuh **keselamatan pasien**, bukan sekadar data. Lab ini mensimulasikan komponen OT healthcare nyata dan mempelajari mengapa protokolnya rentan serta bagaimana mempertahankannya.

**Protokol yang diuji:** Modbus · BACnet · DICOM · HL7
**Kompetensi yang didemonstrasikan:** segmentasi jaringan OT, recon protokol, manipulasi ICS, keamanan sistem klinis, deteksi berbasis IDS.

---

## 🏗️ Arsitektur

Segmentasi mengikuti adaptasi **Purdue Model**, dengan pfSense sebagai satu-satunya chokepoint antar-zona.

```
                     Internet (via NAT, terkontrol)
                              │
                         ┌────┴────┐
                         │ pfSense │  ← firewall / router / IDS (Suricata)
                         └────┬────┘
        ┌─────────────────────┼─────────────────────┐
   ┌────┴─────┐          ┌─────┴─────┐          ┌─────┴─────┐
   │  LAB-IT  │          │  LAB-OT   │          │  LAB-MON  │
   │10.10.10. │          │10.10.20.  │          │10.10.30.  │
   │  [Kali]  │          │ OpenPLC   │          │  (IDS     │
   │          │          │ Orthanc   │          │  sensor)  │
   │          │          │ Mirth     │          │           │
   └──────────┘          └───────────┘          └───────────┘
```

| Segmen | Subnet | Isi |
|--------|--------|-----|
| IT / Enterprise | 10.10.10.0/24 | Kali Linux (attacker) |
| OT / Control | 10.10.20.0/24 | OpenPLC, Orthanc (PACS), Mirth (HL7) |
| Monitoring | 10.10.30.0/24 | (sensor IDS) |

**Stack:** VMware · pfSense · Kali · Ubuntu Server + Docker · OpenPLC · Conpot · Orthanc · Mirth Connect · Suricata.

---

## 🔬 Yang Didemonstrasikan

| Protokol | Sistem | Recon | Manipulasi | Temuan inti |
|----------|--------|-------|-----------|-------------|
| **Modbus** | OpenPLC (tekanan ruang isolasi) | `modbus-discover` | write register → picu alarm | Tanpa autentikasi |
| **BACnet** | HVAC ruang operasi | `bacnet-info` | — (konsep) | Membocorkan identitas & fungsi perangkat |
| **DICOM** | Orthanc PACS | `dicom-ping` | C-ECHO / C-STORE / C-FIND | Port DICOM tanpa auth (Any AET) |
| **HL7** | Mirth Connect | pesan MLLP | inject hasil lab (ACK\|AA) | Teks polos, tanpa auth |

**Deteksi (Blue Team):** custom rule Suricata di perimeter OT berhasil menangkap serangan write Modbus dengan atribusi lengkap (source → destination, SID, deskripsi).

---

## 🧭 Struktur Repo

```
.
├── README.md
├── docs/
│   ├── laporan-lab.md          # laporan lengkap (assessment style)
│   └── writeup.md              # write-up teknis / naratif
├── configs/
│   ├── openplc/isolation_room.st   # program PLC tekanan ruang isolasi
│   ├── suricata/custom.rules       # rule deteksi Modbus
│   └── bacnet/hvac_or.py           # simulator HVAC ruang operasi
├── screenshots/                # bukti visual (recon, alert, dll)
└── scripts/                    # skrip serangan/uji (pymodbus, dicom, hl7)
```

---

## 🎯 Prinsip Pembelajaran Utama

1. **Protokol OT & medis umumnya tanpa autentikasi** — keamanan bergantung pada arsitektur, bukan protokol.
2. **Segmentasi jaringan adalah kontrol keamanan OT paling penting.**
3. **Prediktabilitas OT adalah keuntungan defender** — anomali mudah dikenali, deteksi berbasis rule sangat efektif.
4. **Keamanan berlapis** — mengunci satu jalur (web PACS) tidak melindungi jalur lain (protokol DICOM).
5. **Dampak OT healthcare = keselamatan pasien** — bukan sekadar kerahasiaan data, tapi integritas keputusan klinis dan kondisi fisik ruang perawatan.

---

## 🛡️ Rekomendasi Defensif (ringkas)

- Segmentasi ketat (zona & conduit, IEC 62443); default-deny antar zona.
- Batasi akses port protokol (Modbus 502, DICOM 4242, HL7 MLLP, BACnet 47808) hanya ke host sah.
- Aktifkan kontrol AET/whitelist pada PACS; ganti kredensial default; gunakan TLS bila didukung.
- IDS pasif di perimeter zona OT dengan rule protokol-spesifik.
- Nonaktifkan konektivitas internet langsung untuk zona OT.

---

## 📚 Referensi

- MITRE ATT&CK for ICS
- IEC 62443 (zona & conduit)
- CISA — panduan keamanan ICS/OT & Healthcare Delivery Organizations
- OpenPLC · Conpot · Orthanc · Mirth Connect · Suricata (proyek open source)

---

## 📄 Lisensi & Etika

Repo edukasi untuk pembelajaran keamanan **defensif**. Teknik yang ditampilkan hanya boleh digunakan pada sistem milik sendiri atau dengan izin eksplisit. Penyalahgunaan terhadap sistem nyata — terutama infrastruktur kesehatan — dapat membahayakan nyawa dan melanggar hukum.

---

*Dibangun sebagai proyek pembelajaran mandiri di bidang OT/ICS security.*
