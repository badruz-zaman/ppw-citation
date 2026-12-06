"""Dashboard Streamlit — Network Analysis Sitasi & Referensi Jurnal (Proposal BBC News)."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

import networkx as nx
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from build_citation_graph import generate_interactive_vis_html
from bibliometric_analysis import (
    compute_co_citation_groups,
    compute_bibliographic_coupling_groups,
    generate_bibliometric_vis_html,
)


def _apply_custom_css() -> None:
    st.markdown(
        """
        <style>
            html, body, [data-testid="stAppViewContainer"], .main {
                background-color: #faf9f7 !important;
                color: #111111 !important;
                font-family: 'Consolas', 'Courier New', monospace !important;
            }
            header[data-testid="stHeader"],
            [data-testid="stHeader"],
            [data-testid="stSidebarCollapseButton"],
            [data-testid="collapsedControl"] {
                display: none !important;
                visibility: hidden !important;
                height: 0 !important;
            }
            [class*="material-symbols"],
            [data-testid="stIconMaterial"] {
                font-family: 'Material Symbols Rounded', 'Material Icons', sans-serif !important;
            }
            [data-testid="stSidebar"] {
                background-color: #f3f0ea !important;
                border-right: 1px solid #e5e0d8 !important;
            }
            [data-testid="stSidebar"] * {
                font-family: 'Consolas', 'Courier New', monospace !important;
                color: #222222 !important;
            }

            /* ── Perbaikan Inline Code & Blok Kode (Sidebar & Main) ── */
            code,
            [data-testid="stSidebar"] code {
                background-color: #e8e3da !important;
                color: #141425 !important;
                -webkit-text-fill-color: #141425 !important;
                padding: 0.12rem 0.38rem !important;
                border-radius: 4px !important;
                border: 1px solid #d5d0c8 !important;
                font-size: 0.85em !important;
            }
            [data-testid="stCode"],
            [data-testid="stCode"] pre,
            pre {
                background-color: #ffffff !important;
                color: #141425 !important;
                border: 1px solid #d5d0c8 !important;
                border-radius: 6px !important;
            }
            [data-testid="stCode"] code,
            pre code {
                background-color: transparent !important;
                border: none !important;
                color: #141425 !important;
                -webkit-text-fill-color: #141425 !important;
            }

            .block-container {
                padding-top: 2.0rem !important;
                padding-bottom: 4.0rem !important;
                max-width: 1020px !important;
                margin: 0 auto !important;
            }
            .hero { text-align: center; padding: 10px 0 0; }
            .hero-kicker {
                font-size: 0.82rem !important;
                font-weight: 700 !important;
                text-transform: uppercase !important;
                letter-spacing: 2px !important;
                color: #777777 !important;
                margin-bottom: 0.5rem !important;
            }
            .hero h1 {
                font-size: 2.05rem !important;
                font-weight: 700 !important;
                line-height: 1.3 !important;
                color: #111111 !important;
                margin-bottom: 10px !important;
            }
            .hero-subtitle {
                font-size: 0.90rem !important;
                color: #555555 !important;
                line-height: 1.6 !important;
                max-width: 860px;
                margin: 0 auto 0.5rem auto !important;
            }
            .divider {
                width: 40px;
                height: 2px;
                background: #bbb;
                margin: 20px auto 24px;
            }
            .metric-pill {
                background: #ffffff;
                border: 1px solid #dcd8d0;
                border-radius: 6px;
                padding: 0.8rem 1.1rem;
                font-size: 0.84rem;
                color: #555555;
                text-align: center;
                box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
            }
            .metric-pill-val {
                font-size: 1.4rem;
                font-weight: 700;
                color: #111111;
                margin-top: 0.2rem;
            }

            /* ── Tombol Download CSV (Kotak Putih, Teks Gelap Kontras Tinggi) ── */
            .stDownloadButton,
            .stDownloadButton > button,
            [data-testid="stDownloadButton"] > button {
                font-family: 'Consolas', 'Courier New', monospace !important;
                background-color: #ffffff !important;
                background: #ffffff !important;
                color: #141425 !important;
                -webkit-text-fill-color: #141425 !important;
                border: 1.5px solid #d5d0c8 !important;
                border-radius: 6px !important;
                font-size: 0.88rem !important;
                font-weight: 600 !important;
                padding: 0.55rem 1.3rem !important;
                margin: 0.6rem 0 !important;
                box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04) !important;
                transition: all 0.15s ease !important;
            }
            .stDownloadButton > button *,
            [data-testid="stDownloadButton"] > button * {
                color: #141425 !important;
                -webkit-text-fill-color: #141425 !important;
                font-family: 'Consolas', 'Courier New', monospace !important;
                font-size: 0.88rem !important;
                font-weight: 600 !important;
            }
            .stDownloadButton > button:hover,
            [data-testid="stDownloadButton"] > button:hover {
                border-color: #141425 !important;
                background-color: #f4f1eb !important;
                background: #f4f1eb !important;
            }

            /* ── Styling Tab Streamlit (st.tabs) ── */
            div[data-baseweb="tab-list"] {
                gap: 8px;
                border-bottom: 2px solid #e0ddd7 !important;
            }
            button[data-baseweb="tab"],
            button[data-baseweb="tab"] * {
                font-family: 'Consolas', 'Courier New', monospace !important;
                color: #555555 !important;
                -webkit-text-fill-color: #555555 !important;
                font-weight: 600 !important;
                font-size: 0.9rem !important;
                background: transparent !important;
            }
            button[data-baseweb="tab"] {
                padding: 0.5rem 1rem !important;
            }
            button[data-baseweb="tab"][aria-selected="true"],
            button[data-baseweb="tab"][aria-selected="true"] * {
                color: #141425 !important;
                -webkit-text-fill-color: #141425 !important;
                font-weight: 700 !important;
            }
            button[data-baseweb="tab"][aria-selected="true"] {
                border-bottom: 2px solid #141425 !important;
            }

            /* ── Styling TextInput, Selectbox, Radio & Expander (Kotak Putih, Teks Hitam) ── */
            .stTextInput label p,
            .stSelectbox label p,
            .stRadio label p,
            div[data-testid="stRadio"] * {
                color: #111111 !important;
                -webkit-text-fill-color: #111111 !important;
                font-family: 'Consolas', 'Courier New', monospace !important;
            }
            .stTextInput label p,
            .stSelectbox label p,
            .stRadio > label p {
                font-weight: 700 !important;
            }
            div[data-baseweb="input"],
            div[data-baseweb="base-input"],
            div[data-baseweb="select"] > div {
                background-color: #ffffff !important;
                background: #ffffff !important;
                border: 1.5px solid #c8c3ba !important;
                border-radius: 6px !important;
                color: #111111 !important;
            }
            div[data-baseweb="input"] input,
            div[data-baseweb="select"] span,
            div[data-baseweb="select"] div {
                color: #111111 !important;
                -webkit-text-fill-color: #111111 !important;
                font-family: 'Consolas', 'Courier New', monospace !important;
            }
            [data-testid="stExpander"] {
                background-color: #ffffff !important;
                border: 1px solid #d5d0c8 !important;
                border-radius: 6px !important;
            }
            [data-testid="stExpander"] summary,
            [data-testid="stExpander"] summary p {
                color: #111111 !important;
                -webkit-text-fill-color: #111111 !important;
                font-weight: 600 !important;
            }
            [data-testid="stAlert"] {
                background-color: #f4f1eb !important;
                border: 1px solid #d5d0c8 !important;
                color: #111111 !important;
            }
            [data-testid="stAlert"] * {
                color: #111111 !important;
                -webkit-text-fill-color: #111111 !important;
            }

            div[data-testid="stVerticalBlockBorderWrapper"] {
                background: #ffffff !important;
                border: 1px solid #e0ddd7 !important;
                border-radius: 6px !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _read_csv_smart(path: Path) -> pd.DataFrame:
    """Baca CSV secara aman baik berpemisah koma (,) maupun titik koma (;) hasil simpan Excel."""
    first_line = ""
    with open(path, "r", encoding="utf-8-sig", errors="ignore") as f:
        first_line = f.readline()
    sep = ";" if first_line.count(";") > first_line.count(",") else ","
    return pd.read_csv(path, sep=sep, encoding="utf-8-sig")


@st.cache_data
def _load_all_data() -> dict:
    base_dir = Path(CURRENT_DIR)
    crawled_df = _read_csv_smart(base_dir / "hasil_referensi" / "jurnal_crawled.csv")
    refs_df = _read_csv_smart(base_dir / "hasil_referensi" / "referensi_per_jurnal.csv")
    ranking_df = _read_csv_smart(base_dir / "hasil_graf" / "peringkat_pagerank_graf.csv")
    edges_df = _read_csv_smart(base_dir / "hasil_graf" / "relasi_sitasi_graf.csv")
    summary = json.loads((base_dir / "hasil_graf" / "ringkasan_graf.json").read_text(encoding="utf-8"))
    net_payload = json.loads((base_dir / "hasil_referensi" / "citation_network_data.json").read_text(encoding="utf-8"))
    kw_text = (base_dir / "Kata_Kunci_Proposal.txt").read_text(encoding="utf-8")
    png_path = base_dir / "hasil_graf" / "graf_sitasi_referensi.png"

    DG = nx.DiGraph()
    for nid, info in net_payload["nodes"].items():
        DG.add_node(nid, **info)
    for e in net_payload["edges"]:
        DG.add_edge(e["source_id"], e["target_id"])
    pagerank = nx.pagerank(DG, alpha=0.85, max_iter=500, tol=1e-9)

    return {
        "crawled_df": crawled_df,
        "refs_df": refs_df,
        "ranking_df": ranking_df,
        "edges_df": edges_df,
        "summary": summary,
        "kw_text": kw_text,
        "png_path": png_path,
        "DG": DG,
        "pagerank": pagerank,
    }


@st.cache_data
def _compute_bibliometric_cached(
    _DG: nx.DiGraph,
    mode: str,
    k: int,
    scope: str,
    min_val: int,
) -> tuple[pd.DataFrame, str]:
    if mode == "cocitation":
        df, G_bib = compute_co_citation_groups(_DG, k=k, min_freq=min_val)
    else:
        df, G_bib = compute_bibliographic_coupling_groups(_DG, k=k, scope=scope, min_shared=min_val)
    html_str = generate_bibliometric_vis_html(G_bib, mode=mode, k=k, height=540)
    return df, html_str


def main() -> None:
    st.set_page_config(
        page_title="Tugas Jurnal — Network Analysis Referensi (Proposal BBC News)",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    _apply_custom_css()

    data = _load_all_data()
    crawled_df = data["crawled_df"]
    refs_df = data["refs_df"]
    ranking_df = data["ranking_df"]
    edges_df = data["edges_df"]
    summary = data["summary"]
    DG = data["DG"]
    pagerank = data["pagerank"]

    with st.sidebar:
        st.markdown("### Info Tugas")
        st.markdown(
            "**Sumber Kata Kunci:**\n"
            "Proposal BBC News (`24-140_Badruz Zaman Ash Sholih_Proposal.pdf`)\n\n"
            "**Kata Kunci Abstrak:**\n"
            "- Klasifikasi Teks\n"
            "- BBC News\n"
            "- TF-IDF\n"
            "- Support Vector Machine\n"
            "- Multinomial Naive Bayes\n"
            "- SMOTE"
        )
        max_vis_nodes = st.slider(
            "Jumlah Simpul di Graf Interaktif",
            min_value=20,
            max_value=min(250, DG.number_of_nodes()),
            value=min(100, DG.number_of_nodes()),
            step=10,
            help="Memprioritaskan jurnal hasil crawling, referensi bersama (>=2 sitasi), dan skor PageRank tertinggi.",
        )

    st.markdown(
        """
        <div class="hero">
            <div class="hero-kicker">TUGAS JURNAL — NETWORK ANALYSIS REFERENSI</div>
            <h1>Jaringan Sitasi &amp; Referensi Proposal BBC News</h1>
            <p class="hero-subtitle">
                Crawling Scopus &amp; Web of Science berdasarkan kata kunci abstrak proposal, ekstraksi daftar referensi per jurnal, serta analisis graf &amp; PageRank.
            </p>
            <div class="divider"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(
            f"""<div class="metric-pill">Jurnal Hasil Crawling<div class="metric-pill-val">{summary['crawled_papers']}</div></div>""",
            unsafe_allow_html=True,
        )
    with m2:
        st.markdown(
            f"""<div class="metric-pill">Total Simpul (Nodes)<div class="metric-pill-val">{summary['total_nodes']}</div></div>""",
            unsafe_allow_html=True,
        )
    with m3:
        st.markdown(
            f"""<div class="metric-pill">Total Sitasi (Edges)<div class="metric-pill-val">{summary['total_edges']}</div></div>""",
            unsafe_allow_html=True,
        )
    with m4:
        st.markdown(
            f"""<div class="metric-pill">Referensi Bersama (&ge;2)<div class="metric-pill-val">{summary['shared_references_count']}</div></div>""",
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)
    st.subheader("Top 15 Simpul Terpenting Berdasarkan PageRank & Sitasi Masuk")
    st.dataframe(
        ranking_df.head(15),
        hide_index=True,
        width="stretch",
        column_config={
            "PageRank": st.column_config.NumberColumn(format="%.6f"),
        },
    )

    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
    st.subheader("Visualisasi Graf Berarah Hubungan Jurnal & Referensi")

    vis_html = generate_interactive_vis_html(DG, pagerank, max_nodes=max_vis_nodes, height=640)
    components.html(vis_html, height=660)

    with st.expander("Lihat Gambar Graf Statis Subgraf Inti (PNG Resolusi Tinggi)"):
        if data["png_path"].exists():
            st.image(str(data["png_path"]), width="stretch")

    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
    tab1, tab2, tab3, tab_bib, tab4 = st.tabs([
        f"Jurnal Hasil Crawling ({len(crawled_df)})",
        f"Referensi per Jurnal ({len(refs_df)})",
        f"Semua Peringkat Graf ({len(ranking_df)})",
        "Ko-Sitasi & Bibliographic Coupling (2-5)",
        "Kata Kunci & Metodologi",
    ])

    with tab1:
        st.dataframe(crawled_df, hide_index=True, width="stretch")
        st.download_button(
            "Download Daftar Jurnal Crawling (CSV)",
            data=crawled_df.to_csv(index=False).encode("utf-8-sig"),
            file_name="jurnal_crawled.csv",
            mime="text/csv",
        )

    with tab2:
        selected_journal = st.selectbox(
            "Filter berdasarkan Jurnal Asal:",
            options=["Semua Jurnal"] + sorted(refs_df["Judul_Jurnal_Asal"].dropna().unique().tolist()),
        )
        view_refs = refs_df if selected_journal == "Semua Jurnal" else refs_df[refs_df["Judul_Jurnal_Asal"] == selected_journal]
        st.dataframe(view_refs, hide_index=True, width="stretch")
        st.download_button(
            "Download Semua Referensi terekstrak (CSV)",
            data=refs_df.to_csv(index=False).encode("utf-8-sig"),
            file_name="referensi_per_jurnal.csv",
            mime="text/csv",
        )

    with tab3:
        q_rank = st.text_input("Cari judul paper/referensi:", placeholder="Misal: SMOTE, Joachims, TF-IDF...")
        view_rank = ranking_df
        if q_rank.strip():
            view_rank = ranking_df[
                ranking_df["Judul_Jurnal_atau_Referensi"].str.contains(q_rank.strip(), case=False, na=False)
            ]
        st.dataframe(view_rank, hide_index=True, width="stretch")
        st.download_button(
            "Download Peringkat PageRank Lengkap (CSV)",
            data=ranking_df.to_csv(index=False).encode("utf-8-sig"),
            file_name="peringkat_pagerank_graf.csv",
            mime="text/csv",
        )

    with tab_bib:
        st.markdown("### Analisis Ko-Sitasi & Bibliographic Coupling Multi-Orde (2, 3, 4, 5 Jurnal)")
        c_mode, c_k = st.columns([1.4, 1.0])
        with c_mode:
            bib_mode_label = st.radio(
                "Pilih Jenis Analisis:",
                options=[
                    "Ko-Sitasi (Co-Citation) — Referensi yang Dikutip Bersama",
                    "Bibliographic Coupling — Jurnal dengan Daftar Pustaka Sama",
                ],
                horizontal=False,
            )
        with c_k:
            k_val = st.radio(
                "Jumlah Jurnal per Kelompok (Orde):",
                options=[2, 3, 4, 5],
                horizontal=True,
                help="Pilih apakah ingin menganalisis keterhubungan 2, 3, 4, atau 5 jurnal/referensi sekaligus.",
            )

        is_cocit = bib_mode_label.startswith("Ko-Sitasi")
        mode_key = "cocitation" if is_cocit else "bibcoupling"

        if is_cocit:
            scope_key = "all"
            min_val = st.slider(
                "Minimal Frekuensi Dikutip Bersamaan:",
                min_value=1,
                max_value=10,
                value=2,
                help="Minimal berapa kali kelompok berisi k referensi ini muncul bersamaan di daftar pustaka jurnal.",
            )
            st.info(
                f"Menampilkan kelompok berisi **{k_val} jurnal/referensi** yang dikutip secara bersamaan "
                f"(minimal muncul bareng **{min_val} kali**). Semakin tinggi nilainya, semakin erat kesatuan temanya."
            )
        else:
            c_sc, c_ms = st.columns([1.2, 1.0])
            with c_sc:
                scope_label = st.radio(
                    "Cakupan Jurnal yang Dianalisis:",
                    options=["Hanya 24 Jurnal Hasil Crawling", "Seluruh Jaringan Graf (Top 38 Penyitasi)"],
                    horizontal=False,
                )
                scope_key = "crawled" if scope_label.startswith("Hanya") else "all"
            with c_ms:
                min_val = st.slider(
                    "Minimal Jumlah Referensi Sama:",
                    min_value=1,
                    max_value=5,
                    value=1 if scope_key == "crawled" else 2,
                    help="Minimal jumlah referensi identik yang sama-sama dikutip oleh kelompok berisi k jurnal ini.",
                )
            st.info(
                f"Menampilkan kelompok berisi **{k_val} jurnal** yang sama-sama mengutip minimal **{min_val} referensi identik** "
                f"dalam daftar pustakanya."
            )

        bib_df, bib_vis_html = _compute_bibliometric_cached(DG, mode_key, k_val, scope_key, min_val)

        if bib_df.empty:
            st.warning(
                f"Tidak ditemukan kelompok berisi {k_val} jurnal dengan batas minimal {min_val}. "
                "Coba turunkan nilai slider minimalnya menjadi 1."
            )
        else:
            st.markdown(f"**Ditemukan {len(bib_df)} kelompok teratas (Orde k = {k_val}):**")
            st.dataframe(bib_df, hide_index=True, width="stretch")
            st.download_button(
                f"Download Hasil {mode_key.upper()} k={k_val} (CSV)",
                data=bib_df.to_csv(index=False).encode("utf-8-sig"),
                file_name=f"hasil_{mode_key}_k{k_val}.csv",
                mime="text/csv",
            )
            st.markdown(f"#### Visualisasi Graf Klaster (Orde k = {k_val})")
            components.html(bib_vis_html, height=560)

    with tab4:
        st.markdown("#### Kata Kunci dari Abstrak Proposal")
        st.code(data["kw_text"], language="text")
        st.markdown("#### Jejak Konvergensi Power Iteration (PageRank d = 0.85)")
        st.dataframe(summary.get("power_trace", []), hide_index=True, width="stretch")


if __name__ == "__main__":
    main()
