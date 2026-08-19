# Labo Territoire Radar

🔗 **Démo live** : [labo-territoire-radar-wicrjuswcrtkrsmfvfks9h.streamlit.app](https://labo-territoire-radar-wicrjuswcrtkrsmfvfks9h.streamlit.app)

⚠️ **Projet personnel (PoC)**, démonstration de méthode. Données **réelles** : base Sirene (INSEE), via l'API officielle et gratuite [recherche-entreprises.api.gouv.fr](https://recherche-entreprises.api.gouv.fr). Chaque établissement listé est une entreprise réelle, vérifiable par son SIREN sur l'annuaire officiel des entreprises.

Je voulais comprendre comment construire, à partir d'un référentiel public réel, un outil de ciblage territorial directement utilisable par un ingénieur d'affaires ou un Business Manager pour identifier des entreprises pertinentes secteur par secteur, région par région, alors j'ai construit ce projet.

## Ce que ça résout

Une équipe commerciale ou une ESN qui veut cibler des laboratoires, fabricants pharmaceutiques ou entreprises cosmétiques d'une région précise part souvent d'une recherche manuelle, longue et incomplète. Ce projet montre comment :
- interroger un référentiel officiel réel (Sirene/INSEE) par secteur d'activité (NAF) et département,
- structurer le résultat en une liste de ciblage exploitable, triée par taille d'entreprise,
- rester traçable : chaque ligne renvoie à un SIREN réel, vérifiable indépendamment.

## Architecture

```mermaid
flowchart LR
    A[ingest.py<br/>API Sirene reelle, 5 secteurs x 5 departements] --> B[app.py<br/>Dashboard : vue d'ensemble, ciblage, exploration]
```

## Fonctionnalités

1. **Ingestion réelle** (`src/ingest.py`) : interrogation de l'API Sirene sur 5 secteurs NAF (pharmacie, cosmétique, biotechnologie, activités hospitalières) croisés avec les 5 départements normands, déduplication par SIREN, mise en cache locale.
2. **Dashboard Streamlit** : vue d'ensemble (répartition par département et par secteur), liste de ciblage triée par taille d'effectif réelle, exploration filtrable par nom ou commune, filtre établissements actifs/tous.

Sur le dernier chargement : 348 établissements réels récupérés, 299 actifs, répartis sur les 5 départements normands (Calvados, Eure, Manche, Orne, Seine-Maritime).

## Stack

Python · Requests (API Sirene officielle) · Pandas · Streamlit · Plotly · Pytest.

## Lancer en local

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Pour une mission réelle

Cette architecture se transpose à tout croisement secteur/territoire à partir de données Sirene (autre région, autre secteur NAF), ou à l'ajout d'un enrichissement complémentaire (registres ANSM, données de santé publique). Contact via [Sovereign Career](https://www.sovereigncareer.fr/freelance/freelance-consultant-data-steward-gisele-metouck).

---

Playbook complet (Définitions/Process/Documentation/Templates) : [`PLAYBOOK.md`](PLAYBOOK.md).
Construit avec l'IA, méthode documentée dans [`PROMPT_LOG.md`](PROMPT_LOG.md).
**Gisèle Metouck**, Consultante Data Steward & Gouvernance · [GitHub](https://github.com/Kingdmfncr)
