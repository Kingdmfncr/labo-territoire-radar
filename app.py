"""Labo Territoire Radar : dashboard de ciblage territorial d'entreprises
santé/pharma/cosmétique en Normandie, données réelles Sirene (INSEE).
"""
import sys
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st

SRC_DIR = Path(__file__).resolve().parent / "src"
sys.path.insert(0, str(SRC_DIR))

import ingest

C_PRIMARY = "#0071E3"
C_GOOD    = "#34C759"
C_WARNING = "#FF9F0A"
C_DANGER  = "#FF3B30"
C_SURF    = "#F5F5F7"
C_TEXT    = "#1D1D1F"
C_MUTED   = "#6E6E73"
C_BORDER  = "#E8E8ED"

CHART_DEFAULTS = dict(
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color=C_TEXT, family="Inter, -apple-system, sans-serif", size=13),
    margin=dict(l=20, r=20, t=40, b=20),
)

st.set_page_config(page_title="Labo Territoire Radar", page_icon="🧭",
                   layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
html, body, [class*="css"] { font-family:'Inter',-apple-system,sans-serif; }
div[data-testid="stMetricValue"] { font-size: 1.6rem; font-weight: 700; }
.stTabs [aria-selected="true"] { font-weight: 700; }
</style>
""", unsafe_allow_html=True)


@st.cache_data(ttl=86400, show_spinner="Interrogation de la base Sirene (recherche-entreprises.api.gouv.fr)...")
def load_all():
    return ingest.telecharger_entreprises()


df = load_all()
df["tranche_effectif_libelle"] = df["tranche_effectif"].map(ingest.TRANCHES_EFFECTIF).fillna("Non renseigné")

with st.sidebar:
    st.markdown(
        "<div style='text-align:center;padding:12px 0;'>"
        "<div style='font-size:1.8rem;'>🧭</div>"
        f"<div style='color:{C_PRIMARY};font-size:1.0rem;font-weight:700;'>Labo Territoire Radar</div>"
        f"<div style='color:{C_MUTED};font-size:0.72rem;'>Ciblage territorial, données Sirene réelles</div>"
        "</div>", unsafe_allow_html=True)
    st.markdown(f"<hr style='border-color:{C_BORDER};'>", unsafe_allow_html=True)

    departements = ["Tous"] + sorted(df["nom_departement"].unique().tolist())
    dept_choisi = st.selectbox("Département", departements)

    naf_options = ["Tous"] + sorted(df["libelle_naf"].unique().tolist())
    naf_choisi = st.selectbox("Secteur (NAF)", naf_options)

    actifs_uniquement = st.checkbox("Établissements actifs uniquement", value=True)

    st.markdown(f"<hr style='border-color:{C_BORDER};'>", unsafe_allow_html=True)
    st.markdown(
        f"<div style='background:{C_SURF};border-radius:8px;padding:10px;font-size:0.75rem;color:{C_MUTED};'>"
        "📖 <strong>Données réelles, licence ouverte</strong><br>"
        "Base Sirene (INSEE), via l'API officielle recherche-entreprises.api.gouv.fr. "
        "Chaque établissement listé est une entreprise réelle (SIREN vérifiable), "
        "5 secteurs NAF santé/pharma/cosmétique, 5 départements normands."
        "</div>", unsafe_allow_html=True)
    st.caption("Construit avec l'IA, Gisèle Metouck")
    st.caption("[GitHub](https://github.com/Kingdmfncr)")

df_filtre = df.copy()
if dept_choisi != "Tous":
    df_filtre = df_filtre[df_filtre["nom_departement"] == dept_choisi]
if naf_choisi != "Tous":
    df_filtre = df_filtre[df_filtre["libelle_naf"] == naf_choisi]
if actifs_uniquement:
    df_filtre = df_filtre[df_filtre["etat_administratif"] == "A"]

st.title("Labo Territoire Radar")
st.caption("Cartographie et ciblage d'entreprises santé/pharma/cosmétique en Normandie, à partir de la base Sirene réelle.")

c1, c2, c3 = st.columns(3)
c1.metric("Établissements trouvés", len(df_filtre))
c2.metric("Départements couverts", df_filtre["nom_departement"].nunique())
c3.metric("Secteurs représentés", df_filtre["libelle_naf"].nunique())

tabs = st.tabs(["Vue d'ensemble", "Liste de ciblage", "Explorer"])

with tabs[0]:
    rep_dept = df_filtre["nom_departement"].value_counts()
    fig = go.Figure(go.Bar(x=rep_dept.index, y=rep_dept.values, marker_color=C_PRIMARY))
    fig.update_layout(title="Établissements par département", height=340, **CHART_DEFAULTS)
    st.plotly_chart(fig, use_container_width=True, key="chart_par_dept")

    rep_naf = df_filtre["libelle_naf"].value_counts()
    fig2 = go.Figure(go.Pie(labels=rep_naf.index, values=rep_naf.values, hole=0.55,
                            marker=dict(colors=[C_PRIMARY, C_GOOD, C_WARNING, C_DANGER, "#A855F7"])))
    fig2.update_layout(title="Répartition par secteur NAF", height=360, **CHART_DEFAULTS)
    st.plotly_chart(fig2, use_container_width=True, key="chart_par_naf")

with tabs[1]:
    st.caption("Établissements triés par taille (tranche d'effectif Sirene), les plus significatifs en premier.")
    ordre_taille = list(ingest.TRANCHES_EFFECTIF.keys())
    df_cible = df_filtre.copy()
    df_cible["_ordre"] = df_cible["tranche_effectif"].apply(lambda t: ordre_taille.index(t) if t in ordre_taille else -1)
    df_cible = df_cible.sort_values("_ordre", ascending=False)
    st.dataframe(
        df_cible[["nom", "commune", "nom_departement", "libelle_naf", "tranche_effectif_libelle", "date_creation"]],
        use_container_width=True, hide_index=True,
    )

with tabs[2]:
    recherche = st.text_input("Filtrer par nom d'entreprise ou commune")
    df_affiche = df_filtre
    if recherche:
        masque = (df_affiche["nom"].str.contains(recherche, case=False, na=False)
                  | df_affiche["commune"].str.contains(recherche, case=False, na=False))
        df_affiche = df_affiche[masque]
    st.dataframe(
        df_affiche[["siren", "nom", "commune", "code_postal", "libelle_naf", "tranche_effectif_libelle", "etat_administratif"]],
        use_container_width=True, hide_index=True,
    )
    st.caption(f"{len(df_affiche)} établissement(s) affiché(s). SIREN vérifiable sur annuaire-entreprises.data.gouv.fr.")
