import streamlit as st


def apply_custom_design():

    st.markdown("""
    <style>

    /* Main background */
    .stApp {
        background: linear-gradient(
            135deg,
            #f0f5ff,
            #f8fbff
        );
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #102a43,
            #176b87
        );
    }

    [data-testid="stSidebar"] * {
        color: white;
    }

    /* Main headings */
    h1 {
        color: #12345a;
        font-weight: 800;
    }

    h2, h3 {
        color: #176b87;
        font-weight: 700;
    }

    /* Paragraphs */
    p {
        color: #334e68;
    }

    /* Buttons */
    div.stButton > button {
        background: linear-gradient(
            90deg,
            #176b87,
            #2389a8
        );
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: 600;
        transition: 0.3s;
    }

    div.stButton > button:hover {
        background: #102a43;
        color: white;
        transform: translateY(-2px);
    }

    /* Metric cards */
    [data-testid="stMetric"] {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #dce8f5;
        box-shadow: 0 4px 12px rgba(16, 42, 67, 0.07);
    }

    /* Expanders */
    [data-testid="stExpander"] {
        background-color: white;
        border: 1px solid #dce8f5;
        border-radius: 12px;
    }

    /* Input fields */
    .stTextInput input,
    .stTextArea textarea {
        border-radius: 10px;
    }

    /* Select boxes */
    [data-testid="stSelectbox"] {
        border-radius: 10px;
    }

    /* Progress bar */
    .stProgress > div > div > div {
        background-color: #176b87;
    }

    /* Download buttons */
    .stDownloadButton button {
        background-color: #176b87;
        color: white;
        border-radius: 10px;
        border: none;
    }

    /* Divider */
    hr {
        border-color: #dce8f5;
    }

    </style>
    """, unsafe_allow_html=True)