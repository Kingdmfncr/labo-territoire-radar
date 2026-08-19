"""Ingestion d'entreprises réelles du secteur santé/pharma/cosmétique en
Normandie, via l'API officielle Recherche d'entreprises (recherche-entreprises.api.gouv.fr,
alimentée par l'INSEE, base Sirene, aucune clé requise, licence ouverte).

Aucune entreprise inventée : chaque ligne est un SIREN réel, avec adresse,
dirigeants et tranche d'effectif réels au moment de la requête.
"""
import time
from pathlib import Path

import pandas as pd
import requests

API_URL = "https://recherche-entreprises.api.gouv.fr/search"
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
CACHE_FILE = RAW_DIR / "entreprises_sante_normandie.csv"

DEPARTEMENTS_NORMANDIE = {
    "14": "Calvados", "27": "Eure", "50": "Manche", "61": "Orne", "76": "Seine-Maritime",
}

# Codes NAF/APE ciblés secteur santé/pharma/cosmétique.
NAF_CIBLES = {
    "21.10Z": "Fabrication de produits pharmaceutiques de base",
    "21.20Z": "Fabrication de préparations pharmaceutiques",
    "20.42Z": "Fabrication de parfums et de produits pour la toilette",
    "72.11Z": "Recherche-développement en biotechnologie",
    "86.10Z": "Activités hospitalières",
}


def _requete(naf, departement, per_page=25):
    reponse = requests.get(API_URL, params={
        "activite_principale": naf, "departement": departement, "per_page": per_page,
    }, timeout=20, headers={"User-Agent": "PortfolioPoC-LaboTerritoireRadar/1.0"})
    reponse.raise_for_status()
    return reponse.json().get("results", [])


def telecharger_entreprises(force=False):
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    if not force and CACHE_FILE.exists():
        return pd.read_csv(CACHE_FILE, dtype=str)

    lignes = []
    for naf, libelle_naf in NAF_CIBLES.items():
        for dept, nom_dept in DEPARTEMENTS_NORMANDIE.items():
            try:
                resultats = _requete(naf, dept)
            except requests.RequestException:
                continue
            for r in resultats:
                siege = r.get("siege") or {}
                lignes.append({
                    "siren": r.get("siren", ""),
                    "nom": r.get("nom_complet", ""),
                    "naf": naf,
                    "libelle_naf": libelle_naf,
                    "departement": dept,
                    "nom_departement": nom_dept,
                    "commune": siege.get("libelle_commune", ""),
                    "code_postal": siege.get("code_postal", ""),
                    "tranche_effectif": siege.get("tranche_effectif_salarie", ""),
                    "etat_administratif": r.get("etat_administratif", ""),
                    "date_creation": r.get("date_creation", ""),
                    "categorie_entreprise": r.get("categorie_entreprise", ""),
                })
            time.sleep(0.2)

    df = pd.DataFrame(lignes).drop_duplicates(subset=["siren", "naf"])
    df.to_csv(CACHE_FILE, index=False, encoding="utf-8")
    return df


# Tranches d'effectif Sirene (code -> libellé lisible), officiel INSEE.
TRANCHES_EFFECTIF = {
    "NN": "Non renseigné", "00": "0 salarié", "01": "1-2 salariés", "02": "3-5 salariés",
    "03": "6-9 salariés", "11": "10-19 salariés", "12": "20-49 salariés", "21": "50-99 salariés",
    "22": "100-199 salariés", "31": "200-249 salariés", "32": "250-499 salariés",
    "41": "500-999 salariés", "42": "1000-1999 salariés", "51": "2000-4999 salariés",
    "52": "5000-9999 salariés", "53": "10000 salariés et plus",
}


def main():
    df = telecharger_entreprises()
    print(f"{len(df)} établissements réels récupérés (Normandie, secteur santé/pharma/cosmétique).")
    print(df["nom_departement"].value_counts().to_string())
    print()
    print(df["libelle_naf"].value_counts().to_string())


if __name__ == "__main__":
    main()
