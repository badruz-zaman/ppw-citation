# Tugas Jurnal — Network Analysis Referensi Proposal BBC News

Folder ini berisi seluruh rangkaian alur tugas:
1. **Ekstraksi Kata Kunci dari Abstrak Proposal:**
   Sumber: `D:\Mata Kuliah\Semester 5\Metopenn\BBC News\Proposal\24-140_Badruz Zaman Ash Sholih_Proposal.pdf`
   Kata Kunci: *Klasifikasi Teks, BBC News, TF-IDF, Support Vector Machine, Multinomial Naive Bayes, SMOTE* (tersimpan di [`Kata_Kunci_Proposal.txt`](Kata_Kunci_Proposal.txt) & [`kueri.py`](kueri.py)).
2. **Crawling Metadata Jurnal (`slr_fetch.py`):**
   Mengambil 26 rekaman (23 Scopus + 3 WoS) $\to$ **24 artikel unik** (2 duplikat dihapus, 21/24 abstrak terisi) di [`hasil_slr/`](hasil_slr/).
3. **Ekstraksi Daftar Referensi per Jurnal (`extract_references.py`):**
   Mengekstrak daftar pustaka dari ke-24 jurnal melalui OpenAlex & Crossref API menghasilkan **498 simpul unik** dan **1.008 relasi sitasi berarah** di [`hasil_referensi/`](hasil_referensi/).
4. **Pembangunan Graf Sitasi & PageRank (`build_citation_graph.py`):**
   Menghitung skor PageRank ($d = 0.85$) dan sentralitas jaringan, serta menghasilkan:
   - [`hasil_graf/peringkat_pagerank_graf.csv`](hasil_graf/peringkat_pagerank_graf.csv)
   - [`hasil_graf/relasi_sitasi_graf.csv`](hasil_graf/relasi_sitasi_graf.csv)
   - [`hasil_graf/graf_sitasi_referensi.png`](hasil_graf/graf_sitasi_referensi.png)
   - [`hasil_graf/graf_sitasi_interaktif.html`](hasil_graf/graf_sitasi_interaktif.html)

## Cara Menjalankan Dashboard Interaktif

### 1. Lokal (Python)
```powershell
streamlit run app.py
```
*(Dari folder induk `e:\ppw`: `.\enWebmining\Scripts\python.exe -m streamlit run citation_bibliographic/app.py`)*

### 2. Docker (Server Deployment — Port `9003`)
```bash
docker compose up -d --build
```
Aplikasi akan aktif di port `9003` (`http://<server-ip>:9003`).
