import os
import streamlit as st
import pandas as pd

DEFAULT_PATH = "signalements_nettoyés.xlsx"


@st.cache_data(show_spinner="Chargement des données...")
def _read_excel(file_or_path):
    df = pd.read_excel(file_or_path)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    return df


def get_data():
    """Loads the report dataset once per session (from disk, or via upload)."""
    if "df_raw" in st.session_state:
        return st.session_state["df_raw"]

    if os.path.exists(DEFAULT_PATH):
        df = _read_excel(DEFAULT_PATH)
        st.session_state["df_raw"] = df
        return df

    st.warning(
        "Fichier `signalements_nettoyés.xlsx` introuvable dans le dossier de "
        "l'application. Merci de le charger ci-dessous."
    )
    uploaded = st.file_uploader(
        "Fichier Excel des signalements", type=["xlsx"], key="uploader_home"
    )
    if uploaded is None:
        st.stop()
    df = _read_excel(uploaded)
    st.session_state["df_raw"] = df
    return df


def sidebar_filters(df: pd.DataFrame) -> pd.DataFrame:
    """Renders the two global filters (âge + genre) and returns the filtered df.

    Because the widgets use fixed session_state keys, the selection made in one
    section is automatically remembered when the user switches section.
    """
    st.sidebar.header("🔎 Filtres")

    ages = sorted(df["age"].dropna().unique().tolist())
    selected_ages = st.sidebar.multiselect(
        "âge",
        options=ages,
        default=st.session_state.get("filter_age", ages),
        key="filter_age",
    )

    genres = sorted(df["genre"].dropna().unique().tolist())
    selected_genres = st.sidebar.multiselect(
        "Genre",
        options=genres,
        default=st.session_state.get("filter_genre", genres),
        key="filter_genre",
    )

    df_f = df.copy()
    if selected_ages:
        df_f = df_f[df_f["age"].isin(selected_ages)]
    if selected_genres:
        df_f = df_f[df_f["genre"].isin(selected_genres)]

    st.sidebar.markdown("---")
    st.sidebar.caption(f"**{len(df_f)}** signalements sélectionnés sur {len(df)}")

    if st.sidebar.button("♻️ Réinitialiser les filtres"):
        for k in ["filter_age", "filter_genre"]:
            st.session_state.pop(k, None)
        st.rerun()

    return df_f