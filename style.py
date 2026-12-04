
import streamlit as st
import textwrap


def apply_custom_style(theme="Dark"):

    css = textwrap.dedent("""
    <style>

    /* =========================================
       1. GLOBAL THEME
    ========================================= */

    :root {
        color-scheme: dark;

        --bg: #0B0912;
        --bg-soft: #151020;

        --panel: rgba(30, 23, 44, 0.72);
        --panel-strong: rgba(39, 29, 57, 0.90);
        --panel-hover: rgba(58, 43, 82, 0.82);

        --border: rgba(218, 198, 255, 0.15);
        --border-light: rgba(235, 222, 255, 0.24);

        --text: #F8F5FF;
        --muted: #B8AACF;
        --subtle: #8E80A8;

        --accent: #B69AFF;
        --accent-strong: #9B75F5;
        --accent-soft: rgba(167, 139, 250, 0.16);

        --shadow:
            0 12px 35px rgba(0, 0, 0, 0.25),
            0 3px 10px rgba(0, 0, 0, 0.16);
    }


    /* =========================================
       2. GLOBAL BACKGROUND
    ========================================= */

    html,
    body {
        background: var(--bg) !important;
        color: var(--text) !important;
    }

    [data-testid="stAppViewContainer"] {
        position: relative;
        isolation: isolate;

        background:
            radial-gradient(
                ellipse at 15% 5%,
                rgba(112, 75, 170, 0.19),
                transparent 36%
            ),
            radial-gradient(
                ellipse at 90% 18%,
                rgba(89, 61, 143, 0.15),
                transparent 32%
            ),
            radial-gradient(
                ellipse at 55% 100%,
                rgba(92, 63, 139, 0.12),
                transparent 42%
            ),
            linear-gradient(
                135deg,
                #0B0912 0%,
                #110D1B 48%,
                #100C19 100%
            ) !important;
    }

    [data-testid="stHeader"] {
        background: rgba(11, 9, 18, 0.55) !important;
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
    }

    [data-testid="stMain"] {
        position: relative;
        z-index: 2;
        background: transparent !important;
    }

    .main .block-container {
        max-width: 1500px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
        position: relative;
        z-index: 2;
    }


    /* =========================================
       3. FLOATING GLOW
    ========================================= */

    [data-testid="stAppViewContainer"]::before,
    [data-testid="stAppViewContainer"]::after {
        content: "";
        position: fixed;

        display: block;
        width: 480px;
        height: 480px;

        border-radius: 50%;
        pointer-events: none;

        z-index: 0;
        filter: blur(65px);

        opacity: 0.45;
        will-change: transform;
    }

    [data-testid="stAppViewContainer"]::before {
        top: 4%;
        left: -210px;

        background: radial-gradient(
            circle,
            rgba(157, 111, 255, 0.90) 0%,
            rgba(128, 83, 218, 0.42) 38%,
            transparent 72%
        );

        animation: floating-glow-one 16s ease-in-out infinite alternate;
    }

    [data-testid="stAppViewContainer"]::after {
        right: -210px;
        bottom: -5%;

        background: radial-gradient(
            circle,
            rgba(126, 94, 232, 0.85) 0%,
            rgba(157, 112, 239, 0.38) 38%,
            transparent 72%
        );

        animation: floating-glow-two 20s ease-in-out infinite alternate;
    }

    @keyframes floating-glow-one {
        0% {
            transform: translate3d(0, 0, 0) scale(0.9);
        }

        50% {
            transform: translate3d(130px, 100px, 0) scale(1.18);
        }

        100% {
            transform: translate3d(45px, 210px, 0) scale(1);
        }
    }

    @keyframes floating-glow-two {
        0% {
            transform: translate3d(0, 0, 0) scale(1);
        }

        50% {
            transform: translate3d(-120px, -100px, 0) scale(1.2);
        }

        100% {
            transform: translate3d(-50px, -170px, 0) scale(0.92);
        }
    }


    /* =========================================
       4. GLOBAL TEXT
    ========================================= */

    html,
    body,
    p,
    li,
    label,
    span,
    div {
        scrollbar-color: #594475 transparent;
    }

    .stApp,
    .stApp p,
    .stApp label,
    .stApp li {
        color: var(--text);
    }

    h1, h2, h3, h4, h5, h6 {
        color: var(--text) !important;
        letter-spacing: -0.035em;
        font-weight: 650 !important;
    }

    h1 {
        font-size: 2.25rem !important;
        line-height: 1.2 !important;
    }

    h2 {
        font-size: 1.55rem !important;
    }

    h3 {
        font-size: 1.2rem !important;
    }

    [data-testid="stCaptionContainer"] p,
    .stCaption {
        color: var(--muted) !important;
    }

    .page-eyebrow {
        color: var(--accent) !important;
        font-size: 0.72rem;
        font-weight: 750;
        letter-spacing: 0.19em;
        margin-bottom: 0.4rem;
    }

    .page-description {
        color: var(--muted) !important;
        font-size: 0.94rem;
        margin-top: -0.65rem;
        margin-bottom: 1.1rem;
    }

    .metric-eyebrow {
        color: var(--muted) !important;
        font-size: 0.68rem;
        font-weight: 750;
        letter-spacing: 0.13em;
        margin-bottom: 0.55rem;
    }

    .summary-note {
        color: var(--muted) !important;
        font-size: 0.76rem;
        line-height: 1.5;
        padding-top: 0.65rem;
        border-top: 1px solid var(--border);
        margin-top: 0.7rem;
    }


    /* =========================================
       5. LIQUID GLASS SIDEBAR
    ========================================= */

    [data-testid="stSidebar"] {
        position: relative;
        z-index: 3;

        background:
            linear-gradient(
                155deg,
                rgba(49, 36, 70, 0.94),
                rgba(19, 15, 29, 0.97) 52%,
                rgba(28, 20, 42, 0.95)
            ) !important;

        border-right: 1px solid var(--border-light) !important;

        box-shadow: 12px 0 45px rgba(0, 0, 0, 0.22);

        backdrop-filter: blur(24px);
        -webkit-backdrop-filter: blur(24px);
    }

    [data-testid="stSidebar"] > div:first-child {
        background: transparent !important;
    }

    [data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
        gap: 0.85rem;
    }

    [data-testid="stSidebar"] .stMarkdown {
        color: var(--text) !important;
    }

    .brand-wrapper {
        position: relative;
        overflow: hidden;

        padding: 1.35rem 1rem 1.2rem;
        margin: 0.2rem 0 1.1rem;

        background:
            linear-gradient(
                145deg,
                rgba(177, 145, 255, 0.18),
                rgba(100, 70, 150, 0.07) 55%,
                rgba(255, 255, 255, 0.035)
            );

        border: 1px solid rgba(220, 199, 255, 0.2);
        border-radius: 17px;

        box-shadow:
            inset 0 1px 0 rgba(255, 255, 255, 0.13),
            0 8px 25px rgba(0, 0, 0, 0.17);

        backdrop-filter: blur(18px);
        -webkit-backdrop-filter: blur(18px);
    }

    .brand-wrapper::before {
        content: "";
        position: absolute;

        width: 145px;
        height: 145px;

        top: -90px;
        right: -45px;

        border-radius: 50%;
        background: rgba(185, 151, 255, 0.2);

        filter: blur(32px);
        pointer-events: none;
    }

    .brand-icon {
        position: relative;

        display: inline-flex;
        align-items: center;
        justify-content: center;

        width: 45px;
        height: 45px;

        border-radius: 13px;
        font-size: 1.45rem;
        margin-bottom: 0.85rem;

        background:
            linear-gradient(
                145deg,
                rgba(194, 166, 255, 0.32),
                rgba(128, 91, 198, 0.18)
            );

        border: 1px solid rgba(231, 216, 255, 0.25);

        box-shadow:
            inset 0 1px 0 rgba(255, 255, 255, 0.2),
            0 5px 18px rgba(0, 0, 0, 0.18);
    }

    .brand-name {
        position: relative;
        color: #FFFFFF !important;
        font-size: 1.16rem;
        font-weight: 850;
        letter-spacing: 0.08em;
        line-height: 1.4;
    }

    .brand-subtitle {
        position: relative;
        color: #C4B5DC !important;
        font-size: 0.62rem;
        font-weight: 700;
        letter-spacing: 0.13em;
        margin-top: 0.25rem;
    }

    .brand-indicator {
        position: relative;

        display: inline-flex;
        align-items: center;
        gap: 0.45rem;

        margin-top: 1rem;
        padding: 0.32rem 0.58rem;

        border-radius: 7px;

        background: rgba(74, 222, 128, 0.09);
        border: 1px solid rgba(74, 222, 128, 0.15);

        color: #9AE6B4 !important;
        font-size: 0.59rem;
        font-weight: 750;
        letter-spacing: 0.09em;
    }

    .brand-indicator span {
        width: 6px;
        height: 6px;

        border-radius: 50%;
        background: #62D995;

        box-shadow: 0 0 9px rgba(98, 217, 149, 0.7);
    }

    .sidebar-section-label {
        color: #A99ABD !important;
        font-size: 0.66rem;
        font-weight: 800;
        letter-spacing: 0.16em;
        padding: 0.4rem 0.2rem;
    }

    .sidebar-footer {
        margin-top: 2.2rem;
        padding: 1rem 0.35rem 0.5rem;
        text-align: center;
    }

    .sidebar-footer-line {
        height: 1px;

        background: linear-gradient(
            90deg,
            transparent,
            rgba(207, 184, 255, 0.25),
            transparent
        );

        margin-bottom: 1.1rem;
    }

    .sidebar-footer-title {
        color: #DCD1ED !important;
        font-size: 0.68rem;
        font-weight: 800;
        letter-spacing: 0.12em;
    }

    .sidebar-footer-subtitle {
        color: #9283A9 !important;
        font-size: 0.68rem;
        margin-top: 0.35rem;
    }

    .sidebar-version {
        color: #79688F !important;
        font-size: 0.55rem;
        letter-spacing: 0.13em;
        margin-top: 0.85rem;
    }


    /* =========================================
       6. SIDEBAR NAVIGATION
    ========================================= */

    [data-testid="stSidebar"] [data-testid="stRadio"] {
        gap: 0.35rem;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] > label {
        display: none;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] > div {
        gap: 0.35rem;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        position: relative;

        padding: 0.78rem 0.85rem !important;

        border-radius: 10px !important;
        border: 1px solid transparent;

        background: rgba(255, 255, 255, 0.015);

        cursor: pointer;

        transition: all 0.3s ease !important;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        background: rgba(179, 147, 255, 0.10);
        border-color: rgba(198, 174, 255, 0.13);
        transform: translateX(3px);
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
        background:
            linear-gradient(
                100deg,
                rgba(167, 139, 250, 0.25),
                rgba(167, 139, 250, 0.09)
            ) !important;

        border: 1px solid rgba(194, 169, 255, 0.24) !important;

        box-shadow:
            inset 3px 0 0 #B69AFF,
            0 5px 16px rgba(0, 0, 0, 0.12);
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label p {
        color: #D8CDEB !important;
        font-size: 0.87rem;
        font-weight: 550;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) p {
        color: #FFFFFF !important;
        font-weight: 750;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] input {
        accent-color: #B69AFF;
    }


    /* =========================================
       7. GLASS CONTAINERS
    ========================================= */

    [data-testid="stVerticalBlockBorderWrapper"] {
        position: relative !important;
        overflow: hidden !important;
        isolation: isolate !important;

        background:
            linear-gradient(
                145deg,
                rgba(54, 41, 75, 0.72),
                rgba(28, 22, 41, 0.78)
            ) !important;

        border: 1px solid var(--border) !important;
        border-radius: 17px !important;

        box-shadow:
            inset 0 1px 0 rgba(255, 255, 255, 0.075),
            0 10px 30px rgba(0, 0, 0, 0.16);

        backdrop-filter: blur(18px);
        -webkit-backdrop-filter: blur(18px);

        transition:
            border-color 0.3s ease,
            box-shadow 0.35s ease,
            transform 0.3s ease !important;
    }

    [data-testid="stVerticalBlockBorderWrapper"] > div {
        position: relative;
        z-index: 2;
        border-radius: inherit;
    }

    [data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: rgba(204, 181, 255, 0.30) !important;

        box-shadow:
            inset 0 1px 0 rgba(255, 255, 255, 0.10),
            0 13px 35px rgba(0, 0, 0, 0.20),
            0 0 18px rgba(157, 112, 245, 0.08);
    }


    /* =========================================
       8. GLASS SHIMMER
    ========================================= */

    [data-testid="stVerticalBlockBorderWrapper"]::after {
        content: "";

        position: absolute;
        top: 0;
        left: -130%;

        width: 75%;
        height: 100%;

        z-index: 3;
        pointer-events: none;

        background: linear-gradient(
            110deg,
            transparent 0%,
            rgba(255, 255, 255, 0.015) 20%,
            rgba(224, 207, 255, 0.10) 42%,
            rgba(255, 255, 255, 0.17) 50%,
            rgba(204, 177, 255, 0.08) 58%,
            transparent 100%
        );

        transform: skewX(-18deg);

        animation: glass-shimmer 7s ease-in-out infinite;
    }

    @keyframes glass-shimmer {
        0%, 55% {
            left: -130%;
        }

        100% {
            left: 160%;
        }
    }


    /* =========================================
       9. METRICS
    ========================================= */

    [data-testid="stMetric"] {
        background: transparent !important;
        padding: 0.15rem 0;
    }

    [data-testid="stMetricLabel"] {
        color: var(--muted) !important;
        font-size: 0.78rem !important;
    }

    [data-testid="stMetricLabel"] p {
        color: var(--muted) !important;
    }

    [data-testid="stMetricValue"] {
        color: #FFFFFF !important;
        font-size: clamp(1.35rem, 2vw, 1.9rem) !important;
        font-weight: 750 !important;
        letter-spacing: -0.045em;
    }

    [data-testid="stMetricDelta"] {
        font-size: 0.75rem !important;
    }


    /* =========================================
       10. BUTTONS
    ========================================= */

    .stButton > button,
    .stFormSubmitButton > button,
    .stDownloadButton > button,
    [data-testid="stDownloadButton"] button {
        color: #FFFFFF !important;

        background:
            linear-gradient(
                115deg,
                #9670E8 0%,
                #8057D2 52%,
                #7049BD 100%
            ) !important;

        border: 1px solid rgba(218, 199, 255, 0.3) !important;
        border-radius: 9px !important;

        min-height: 2.55rem;
        padding: 0.48rem 1rem !important;

        font-weight: 700 !important;
        letter-spacing: 0.01em;

        box-shadow:
            inset 0 1px 0 rgba(255, 255, 255, 0.19),
            0 5px 15px rgba(105, 71, 170, 0.22);

        transition: all 0.28s ease !important;
    }

    .stButton > button:hover,
    .stFormSubmitButton > button:hover,
    .stDownloadButton > button:hover,
    [data-testid="stDownloadButton"] button:hover {
        color: #FFFFFF !important;

        background:
            linear-gradient(
                115deg,
                #AA8AF2,
                #8E68DF
            ) !important;

        border-color: rgba(231, 218, 255, 0.45) !important;

        box-shadow:
            inset 0 1px 0 rgba(255, 255, 255, 0.25),
            0 7px 22px rgba(140, 103, 221, 0.32);

        transform: translateY(-2px);
    }

    .stButton > button:active,
    .stFormSubmitButton > button:active,
    .stDownloadButton > button:active {
        transform: translateY(0);
    }

    .stButton > button:disabled,
    .stFormSubmitButton > button:disabled {
        background: rgba(100, 85, 125, 0.4) !important;
        color: #A99DBA !important;
        border-color: var(--border) !important;
        box-shadow: none !important;
    }


    /* =========================================
       11. INPUTS
    ========================================= */

    .stTextInput input,
    .stNumberInput input,
    .stDateInput input,
    .stTimeInput input,
    .stTextArea textarea {
        color: var(--text) !important;
        background: rgba(16, 12, 25, 0.76) !important;

        border: 1px solid rgba(196, 174, 235, 0.19) !important;
        border-radius: 9px !important;

        box-shadow: inset 0 2px 7px rgba(0, 0, 0, 0.13);

        transition: all 0.3s ease !important;
    }

    .stTextInput input:focus,
    .stNumberInput input:focus,
    .stDateInput input:focus,
    .stTimeInput input:focus,
    .stTextArea textarea:focus {
        border-color: rgba(182, 154, 255, 0.72) !important;

        box-shadow:
            0 0 0 2px rgba(167, 139, 250, 0.13),
            inset 0 2px 7px rgba(0, 0, 0, 0.13);
    }

    input::placeholder,
    textarea::placeholder {
        color: #817493 !important;
        opacity: 1 !important;
    }

    [data-testid="stWidgetLabel"] p {
        color: #D7CBEA !important;
        font-weight: 600;
    }


    /* =========================================
       12. SELECTBOX
    ========================================= */

    [data-testid="stSelectbox"] > div > div,
    [data-testid="stMultiSelect"] > div > div {
        color: var(--text) !important;
        background: rgba(22, 16, 33, 0.84) !important;

        border: 1px solid rgba(196, 174, 235, 0.2) !important;
        border-radius: 9px !important;
    }

    [data-testid="stSelectbox"] input,
    [data-testid="stMultiSelect"] input {
        color: var(--text) !important;
    }

    [data-baseweb="popover"],
    [data-baseweb="menu"],
    [role="listbox"] {
        background: #21182F !important;
        border: 1px solid var(--border-light) !important;
        border-radius: 10px !important;
    }

    [role="option"] {
        color: var(--text) !important;
        background: transparent !important;
    }

    [role="option"]:hover,
    [aria-selected="true"] {
        background: rgba(167, 139, 250, 0.2) !important;
    }


    /* =========================================
       13. RADIO / CHECKBOX / SLIDER
    ========================================= */

    [data-testid="stRadio"] label,
    [data-testid="stCheckbox"] label {
        color: var(--text) !important;
    }

    [data-testid="stRadio"] input,
    [data-testid="stCheckbox"] input {
        accent-color: var(--accent);
    }

    [data-testid="stSlider"] [role="slider"] {
        background: var(--accent) !important;
        border-color: #D8C6FF !important;
    }


    /* =========================================
       14. TABS
    ========================================= */

    [data-testid="stTabs"] [role="tab"] {
        color: var(--muted) !important;
        border-radius: 8px 8px 0 0;

        transition: all 0.25s ease;
    }

    [data-testid="stTabs"] [role="tab"][aria-selected="true"] {
        color: #FFFFFF !important;
        border-bottom-color: var(--accent) !important;
    }

    [data-testid="stTabs"] [role="tabpanel"] {
        padding-top: 1rem;
    }


    /* =========================================
       15. DATAFRAME / TABLE
    ========================================= */

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        border: 1px solid var(--border) !important;
        border-radius: 12px !important;
        overflow: hidden;
    }

    [data-testid="stDataFrame"] iframe {
        background: transparent !important;
    }

    [data-testid="stTable"] table {
        background: rgba(27, 20, 40, 0.72) !important;
        color: var(--text) !important;
    }

    [data-testid="stTable"] th {
        background: rgba(111, 81, 158, 0.3) !important;
        color: #EDE5FA !important;
    }

    [data-testid="stTable"] td {
        color: #E2D9EF !important;
        border-color: var(--border) !important;
    }


    /* =========================================
       16. ALERTS / EMPTY STATES
    ========================================= */

    [data-testid="stAlert"] {
        background: rgba(49, 37, 68, 0.72) !important;
        border: 1px solid rgba(194, 169, 255, 0.2) !important;
        border-radius: 11px !important;

        color: #EDE5FA !important;

        box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.05);
    }

    [data-testid="stAlert"] p,
    [data-testid="stAlert"] span {
        color: #EDE5FA !important;
    }

    [data-testid="stEmpty"] {
        color: var(--muted) !important;
        background: rgba(40, 30, 57, 0.45) !important;
        border: 1px dashed var(--border-light) !important;
        border-radius: 12px !important;
    }


    /* =========================================
       17. EXPANDER
    ========================================= */

    [data-testid="stExpander"] {
        background: rgba(37, 28, 53, 0.62) !important;
        border: 1px solid var(--border) !important;
        border-radius: 12px !important;
        overflow: hidden;
    }

    [data-testid="stExpander"] summary {
        color: var(--text) !important;
    }


    /* =========================================
       18. DIVIDERS
    ========================================= */

    hr {
        border-color: rgba(207, 188, 239, 0.13) !important;
        margin-top: 1.15rem !important;
        margin-bottom: 1.15rem !important;
    }


    /* =========================================
       19. CHART
    ========================================= */

    [data-testid="stVegaLiteChart"] {
        background: transparent !important;
        border-radius: 10px;
    }


    /* =========================================
       20. PAGE NAVIGATION ANIMATION
    ========================================= */

    @keyframes page-navigation-enter {
        0% {
            opacity: 0;
            transform: translateY(18px);
            filter: blur(4px);
        }

        60% {
            opacity: 0.85;
            filter: blur(1px);
        }

        100% {
            opacity: 1;
            transform: translateY(0);
            filter: blur(0);
        }
    }

    /* Dashboard */

    .st-key-page-animation-dashboard {
        animation: page-navigation-enter 0.65s cubic-bezier(.2, .8, .2, 1) both;
        transform-origin: top center;
        will-change: opacity, transform, filter;
    }

    /* Manajemen Produk */

    .st-key-page-animation-manajemen-produk {
        animation: page-navigation-enter 0.65s cubic-bezier(.2, .8, .2, 1) both;
        transform-origin: top center;
        will-change: opacity, transform, filter;
    }

    /* Kasir */

    .st-key-page-animation-kasir {
        animation: page-navigation-enter 0.65s cubic-bezier(.2, .8, .2, 1) both;
        transform-origin: top center;
        will-change: opacity, transform, filter;
    }

    /* Riwayat Transaksi */

    .st-key-page-animation-riwayat-transaksi {
        animation: page-navigation-enter 0.65s cubic-bezier(.2, .8, .2, 1) both;
        transform-origin: top center;
        will-change: opacity, transform, filter;
    }

    /* Animasi judul halaman */

    .st-key-page-animation-dashboard h1,
    .st-key-page-animation-manajemen-produk h1,
    .st-key-page-animation-kasir h1,
    .st-key-page-animation-riwayat-transaksi h1 {
        animation: page-title-enter 0.7s ease both;
    }

    @keyframes page-title-enter {
        from {
            opacity: 0;
            transform: translateY(9px);
        }

        to {
            opacity: 1;
            transform: translateY(0);
        }
    }


    /* =========================================
       21. PAYMENT SUCCESS ANIMATION
    ========================================= */

    .payment-success-card {
        position: relative;
        overflow: hidden;
        isolation: isolate;

        margin: 0.4rem 0 1.5rem;
        padding: 2rem 1.2rem;

        text-align: center;

        background:
            radial-gradient(
                circle at 50% 0%,
                rgba(151, 111, 232, 0.2),
                transparent 60%
            ),
            linear-gradient(
                145deg,
                rgba(48, 36, 69, 0.9),
                rgba(25, 19, 38, 0.92)
            );

        border: 1px solid rgba(205, 180, 255, 0.24);
        border-radius: 19px;

        box-shadow:
            inset 0 1px 0 rgba(255, 255, 255, 0.12),
            0 14px 40px rgba(0, 0, 0, 0.23);

        animation: success-card-enter 0.65s cubic-bezier(.2,.8,.2,1) both;
    }

    .payment-success-card::before {
        content: "";
        position: absolute;

        width: 220px;
        height: 220px;

        left: 50%;
        top: -155px;

        transform: translateX(-50%);

        border-radius: 50%;
        background: rgba(166, 128, 255, 0.3);

        filter: blur(45px);
        z-index: -1;
    }

    .success-icon-wrap {
        position: relative;

        display: flex;
        align-items: center;
        justify-content: center;

        width: 86px;
        height: 86px;

        margin: 0 auto 1.2rem;
    }

    .success-orbit {
        position: absolute;
        inset: 0;

        border: 1px solid rgba(190, 164, 255, 0.55);
        border-radius: 50%;

        animation: success-orbit 2.8s ease-out infinite;
    }

    .success-orbit.second {
        animation-delay: 1.4s;
    }

    .success-icon-circle {
        display: flex;
        align-items: center;
        justify-content: center;

        width: 66px;
        height: 66px;

        border-radius: 50%;

        background: linear-gradient(
            145deg,
            rgba(173, 142, 255, 0.35),
            rgba(112, 78, 183, 0.22)
        );

        border: 1px solid rgba(220, 203, 255, 0.45);

        box-shadow:
            0 0 22px rgba(167, 139, 250, 0.35),
            inset 0 1px 0 rgba(255, 255, 255, 0.2);

        animation: success-icon-pop 0.6s 0.15s cubic-bezier(.2,1.5,.5,1) both;
    }

    .success-check {
        width: 29px;
        height: 29px;

        fill: none;
        stroke: #FFFFFF;

        stroke-width: 3;
        stroke-linecap: round;
        stroke-linejoin: round;
    }

    .success-check path {
        stroke-dasharray: 40;
        stroke-dashoffset: 40;

        animation: success-check-draw 0.55s 0.55s ease forwards;
    }

    .success-title {
        color: #F5EEFF !important;
        font-size: 1.45rem;
        font-weight: 800;
        letter-spacing: -0.025em;
        margin-bottom: 0.4rem;
    }

    .success-description {
        color: #C6B8DC !important;
        font-size: 0.88rem;
        margin-bottom: 1.2rem;
    }

    .success-status {
        display: inline-block;

        padding: 0.38rem 0.75rem;
        border-radius: 7px;

        color: #B9F5D0 !important;
        background: rgba(74, 222, 128, 0.1);

        border: 1px solid rgba(74, 222, 128, 0.2);

        font-size: 0.65rem;
        font-weight: 800;
        letter-spacing: 0.12em;
    }

    .success-transaction {
        margin-top: 1.2rem;
        padding-top: 1rem;

        border-top: 1px solid rgba(220, 200, 255, 0.13);

        color: #AFA0C8 !important;
        font-size: 0.7rem;
        letter-spacing: 0.08em;
    }

    .success-transaction code {
        display: inline-block;

        margin-top: 0.5rem;
        padding: 0.5rem 0.8rem;

        border-radius: 7px;

        color: #E8DCFF !important;
        background: rgba(9, 7, 15, 0.38);

        border: 1px solid rgba(207, 184, 255, 0.16);

        font-size: 0.78rem;
    }

    .success-particle {
        position: absolute;

        width: 5px;
        height: 5px;

        border-radius: 50%;
        background: #D9C6FF;

        box-shadow: 0 0 12px rgba(196, 164, 255, 0.9);

        pointer-events: none;

        animation: success-particle 2.8s ease-in-out infinite;
    }

    .success-particle.p1 {
        left: 20%;
        top: 29%;
        animation-delay: 0s;
    }

    .success-particle.p2 {
        left: 78%;
        top: 24%;
        animation-delay: 0.5s;
    }

    .success-particle.p3 {
        left: 15%;
        top: 65%;
        animation-delay: 1s;
    }

    .success-particle.p4 {
        left: 85%;
        top: 68%;
        animation-delay: 1.5s;
    }

    .success-particle.p5 {
        left: 32%;
        top: 80%;
        animation-delay: 0.8s;
    }

    .success-particle.p6 {
        left: 68%;
        top: 82%;
        animation-delay: 1.2s;
    }

    @keyframes success-card-enter {
        from {
            opacity: 0;
            transform: translateY(18px) scale(0.98);
        }

        to {
            opacity: 1;
            transform: translateY(0) scale(1);
        }
    }

    @keyframes success-icon-pop {
        from {
            opacity: 0;
            transform: scale(0.45);
        }

        to {
            opacity: 1;
            transform: scale(1);
        }
    }

    @keyframes success-check-draw {
        to {
            stroke-dashoffset: 0;
        }
    }

    @keyframes success-orbit {
        0% {
            opacity: 0.65;
            transform: scale(0.8);
        }

        100% {
            opacity: 0;
            transform: scale(1.55);
        }
    }

    @keyframes success-particle {
        0%, 100% {
            opacity: 0.2;
            transform: translateY(0) scale(0.7);
        }

        50% {
            opacity: 0.95;
            transform: translateY(-9px) scale(1.2);
        }
    }


    /* =========================================
       22. SCROLLBAR
    ========================================= */

    ::-webkit-scrollbar {
        width: 7px;
        height: 7px;
    }

    ::-webkit-scrollbar-track {
        background: rgba(14, 10, 22, 0.45);
    }

    ::-webkit-scrollbar-thumb {
        background: rgba(158, 128, 210, 0.48);
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: rgba(182, 154, 255, 0.75);
    }


    /* =========================================
       23. ACCESSIBILITY
    ========================================= */

    button:focus-visible,
    input:focus-visible,
    textarea:focus-visible {
        outline: 2px solid rgba(182, 154, 255, 0.75) !important;
        outline-offset: 2px;
    }


    /* =========================================
       24. RESPONSIVE
    ========================================= */

    @media (max-width: 900px) {

        .main .block-container {
            padding-left: 1.2rem;
            padding-right: 1.2rem;
            padding-top: 1.5rem;
        }

        h1 {
            font-size: 1.85rem !important;
        }

        [data-testid="stVerticalBlockBorderWrapper"] {
            border-radius: 13px !important;
        }

        [data-testid="stAppViewContainer"]::before,
        [data-testid="stAppViewContainer"]::after {
            width: 320px;
            height: 320px;
            filter: blur(55px);
        }
    }


    /* =========================================
       25. REDUCED MOTION
    ========================================= */

    @media (prefers-reduced-motion: reduce) {

        *,
        *::before,
        *::after {
            animation-duration: 0.01ms !important;
            animation-iteration-count: 1 !important;
            scroll-behavior: auto !important;
            transition-duration: 0.01ms !important;
        }
    }

    </style>
    """)

    st.markdown(css, unsafe_allow_html=True)
