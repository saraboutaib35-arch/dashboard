import streamlit as st
from streamlit_echarts import st_echarts

from utils import get_data, sidebar_filters
import calcul_kpi
import graphes

st.set_page_config(page_title="Dashboard Signalements", layout="wide")

st.title("Dashboard – Signalements de cyberviolence")



df = get_data()
df_f = sidebar_filters(df)


all_ages = sorted(df["age"].dropna().unique().tolist())
all_genres = sorted(df["genre"].dropna().unique().tolist())
all_plateformes = sorted(df["plateforme"].dropna().unique().tolist())

selected_ages = st.session_state.get("filter_age", all_ages)
selected_genres = st.session_state.get("filter_genre", all_genres)
selected_plateformes = st.session_state.get("filter_plateforme", all_plateformes)





def render_filter_column(col, label, selected, all_values):
    values = selected if selected else all_values
    lines = "<br>".join(str(v).upper() for v in values)
    col.markdown(
        f"""
        <div style="font-size:0.875rem;color:rgba(49,51,63,0.6);margin-bottom:2px;">
            {label}
        </div>
        <div style="font-size:1.05rem;font-weight:600;line-height:1.6;">
            {lines}
        </div>
        """,
        unsafe_allow_html=True,
    )


col1, col2, col3, col4 = st.columns(4)
col1.metric("Signalements (total)", len(df))
render_filter_column(col2, "Âge", selected_ages, all_ages)
render_filter_column(col3, "Genres", selected_genres, all_genres)
render_filter_column(col4, "Plateformes", selected_plateformes, all_plateformes)

st.markdown("---")


if "active_section" not in st.session_state:
    st.session_state["active_section"] = 1  # 1re partie affichée par défaut

SECTIONS = {
    1: " Vue générale",
    2: " Analyses croisées",
}

nav_cols = st.columns(2)
for (num, label), col in zip(SECTIONS.items(), nav_cols):
    is_active = st.session_state["active_section"] == num
    if col.button(
        label,
        use_container_width=True,
        type="primary" if is_active else "secondary",
        key=f"nav_btn_{num}",
    ):
        st.session_state["active_section"] = num

st.markdown("---")

if df_f.empty:
    st.warning("Aucune donnée ne correspond aux filtres sélectionnés.")
    st.stop()



def render_section_1():
    st.header("Vue générale")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.subheader("Évolution du nombre de signalements")
        x, y = calcul_kpi.kpi1_nombre_signalements(df_f)
        st_echarts(graphes.line_option(x, y, "", "Date", "Nombre de signalements"), height="420px")
    with c2:
        st.subheader(" Répartition par genre")
        labels, values = calcul_kpi.kpi2_genre(df_f)
        st_echarts(graphes.pie_option(labels, values, ""), height="330px")
    with c3:
        st.subheader(" Répartition par plateforme")
        labels, values = calcul_kpi.kpi5_plateforme(df_f)
        st_echarts(graphes.pie_option(labels, values, ""), height="330px")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.subheader("Répartition par tranche d'âge")
        labels, values = calcul_kpi.kpi3_age(df_f)
        st_echarts(
            graphes.bar_option(labels, values, "", "Tranche d'âge", "Pourcentage (%)"),
            height="420px",
        )
    with c2:
        st.subheader("Répartition par anonymat")
        labels, values = calcul_kpi.kpi6_anonymat(df_f)
        st_echarts(graphes.pie_option(labels, values, ""), height="380px")
    with c3:
        st.subheader("Répartition par Demande d'accompagnement")
        labels, values = calcul_kpi.kpi8_accompagnement(df_f)
        st_echarts(graphes.pie_option(labels, values, ""), height="380px")

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Répartition par type de cyberviolence")
        labels, values = calcul_kpi.kpi4_type_cyberviolence(df_f)
        h = max(400, 55 * len(labels))
        st_echarts(
            graphes.bar_option(
                labels, values, "", "Pourcentage (%)", "Type de cyberviolence", horizontal=True
            ),
            height=f"{h}px",
        )
    with c2:
        st.subheader("Répartition par langue")
        labels, values = calcul_kpi.kpi7_langue(df_f)
        st_echarts(
            graphes.bar_option(labels, values, "", "Langue", "Pourcentage (%)"),
            height="360px",
        )



def render_section_2():
    st.header(" Analyses croisées ")

    st.subheader(" Genre × Tranche d'âge")
    cats, series = calcul_kpi.kpi9_genre_age(df_f)
    st_echarts(
        graphes.grouped_bar_option(cats, series, "", "Tranche d'âge", "Pourcentage (%)"),
        height="420px",
    )

    st.subheader("Genre × Type de cyberviolence")
    cats, series = calcul_kpi.kpi10_genre_cyberviolence(df_f)
    h = max(400, 45 * len(cats))
    st_echarts(
        graphes.grouped_bar_option(
            cats, series, "", "Pourcentage (%)", "Type de cyberviolence", horizontal=True
        ),
        height=f"{h}px",
    )

    st.subheader(" Tranche d'âge × Type de cyberviolence")
    cats, series = calcul_kpi.kpi11_age_cyberviolence(df_f)
    h = max(400, 60 * len(cats))
    st_echarts(
       graphes.grouped_bar_option(
            cats, series, "", "Pourcentage (%)", "Tranche d'âge", horizontal=True
        ),
        height=f"{h}px",
    )

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Genre × Anonymat")
        cats, series = calcul_kpi.kpi12_genre_anonymat(df_f)
        st_echarts(
            graphes.grouped_bar_option(cats, series, "", "Genre", "Pourcentage (%)"),
            height="400px",
        )
    with c2:
        st.subheader(" Genre × Langue")
        cats, series = calcul_kpi.kpi13_genre_langue(df_f)
        st_echarts(
            graphes.grouped_bar_option(cats, series, "", "Genre", "Pourcentage (%)"),
            height="400px",
        )

    st.subheader(" Type de cyberviolence × Plateforme")
    cats, series = calcul_kpi.kpi14_cyberviolence_plateforme(df_f)
    h = max(400, 55 * len(cats))
    st_echarts(
        graphes.grouped_bar_option(
            cats,
            series,
            "",
            "Pourcentage (%)",
            "Type de cyberviolence",
            horizontal=True,
            stack=True,
        ),
        height=f"{h}px",
    )

    st.subheader(" Types d'accompagnement par plateforme")
    categories, series_dict = calcul_kpi.kpi15_plateforme_accompagnement(df_f)
    if categories:
        h = max(400, 55 * len(categories))
        st_echarts(
            graphes.grouped_bar_option(
                categories,
                series_dict,
                "",
                "Pourcentage (%)",
                "Plateforme",
                horizontal=True,
                stack=True,
            ),
            height=f"{h}px",
        )
    else:
        st.info(
            "Aucune donnée d'accompagnement disponible pour la sélection actuelle "
            "(aucun signalement avec accompagnement = « Oui »)."
        )


RENDERERS = {1: render_section_1, 2: render_section_2}
RENDERERS[st.session_state["active_section"]]()
