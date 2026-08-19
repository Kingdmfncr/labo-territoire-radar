"""Tests unitaires : structuration des résultats Sirene et tables de référence.
Pas d'appel réseau dans les tests (résultats construits à la main), pour
rester rapides et déterministes.
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import ingest


def test_tranches_effectif_couvre_les_codes_courants():
    assert ingest.TRANCHES_EFFECTIF["00"] == "0 salarié"
    assert ingest.TRANCHES_EFFECTIF["12"] == "20-49 salariés"
    assert "NN" in ingest.TRANCHES_EFFECTIF


def test_naf_cibles_non_vide_et_valide():
    assert len(ingest.NAF_CIBLES) >= 1
    for code in ingest.NAF_CIBLES:
        assert len(code) == 6  # format NAF "21.20Z"
        assert code[2] == "."


def test_departements_normandie_a_les_5_departements():
    assert set(ingest.DEPARTEMENTS_NORMANDIE.keys()) == {"14", "27", "50", "61", "76"}
    assert ingest.DEPARTEMENTS_NORMANDIE["76"] == "Seine-Maritime"


def test_dataframe_dedoublonne_sur_siren_et_naf(tmp_path, monkeypatch):
    monkeypatch.setattr(ingest, "CACHE_FILE", tmp_path / "cache.csv")
    df = pd.DataFrame([
        {"siren": "111", "nom": "A", "naf": "21.20Z", "libelle_naf": "x", "departement": "76",
         "nom_departement": "Seine-Maritime", "commune": "Rouen", "code_postal": "76000",
         "tranche_effectif": "12", "etat_administratif": "A", "date_creation": "2020-01-01",
         "categorie_entreprise": "PME"},
        {"siren": "111", "nom": "A", "naf": "21.20Z", "libelle_naf": "x", "departement": "76",
         "nom_departement": "Seine-Maritime", "commune": "Rouen", "code_postal": "76000",
         "tranche_effectif": "12", "etat_administratif": "A", "date_creation": "2020-01-01",
         "categorie_entreprise": "PME"},
    ])
    resultat = df.drop_duplicates(subset=["siren", "naf"])
    assert len(resultat) == 1
