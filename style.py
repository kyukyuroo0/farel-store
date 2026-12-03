
import streamlit as st


def apply_custom_style():
    st.markdown("""
        <style>
        /* Background utama */
        .stApp {
            background: linear-gradient(
                135deg,
                #0B1120 0%,
                #111827 55%,
                #172554 100%
            );
            color: #F9FAFB;
        }

        /* Sidebar */
        [data-testid="stSidebar"] {
            background: #0B1220;
            border-right: 1px solid #1E3A5F;
        }

        [data-testid="stSidebar"] p {
            color: #D1D5DB;
        }

        /* Judul */
        h1, h2, h3 {
            color: #F8FAFC !important;
            font-weight: 700 !important;
        }

        /* Kartu statistik */
        [data-testid="stMetric"] {
    background: #1E293B;
    border: 1px solid #334155;
    padding: 12px;
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    font-size: 1.2rem;
    white-space: nowrap;
}

        /* Tombol */
        .stButton > button {
            background: #2563EB;
            color: white;
            border: none;
            border-radius: 9px;
            font-weight: 600;
            transition: 0.2s;
        }

        .stButton > button:hover {
            background: #1D4ED8;
            border: 1px solid #60A5FA;
            color: white;
        }

        /* Input */
        .stTextInput input,
        .stNumberInput input,
        .stSelectbox div[data-baseweb="select"] {
            background: #1E293B;
            border-radius: 8px;
        }

        /* Garis pemisah */
        hr {
            border-color: #334155;
        }

        /* Tabel */
        [data-testid="stDataFrame"] {
            border: 1px solid #334155;
            border-radius: 10px;
            overflow: hidden;
        }
        </style>
    """, unsafe_allow_html=True)
