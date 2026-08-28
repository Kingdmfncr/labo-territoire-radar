# Playbook : Labo Territoire Radar

> Guide opératoire en 4 volets (Définitions / Process / Documentation / Templates).
> Rappel : projet personnel (PoC), données réelles (Sirene/INSEE, licence ouverte), voir [`README.md`](README.md).
> **Dernière mise à jour** : 19/08/2026

---

## 1. Définitions

| Terme | Définition |
|---|---|
| **Sirene** | Système d'identification du répertoire des entreprises, référentiel officiel INSEE de toutes les entreprises françaises |
| **SIREN** | Identifiant unique d'une entreprise (9 chiffres), SIRET pour un établissement précis |
| **NAF/APE** | Code officiel de classification d'activité économique |
| **Tranche d'effectif** | Fourchette du nombre de salariés, publiée par l'INSEE, pas un chiffre exact |

---

## 2. Process

```mermaid
flowchart LR
    A[1. Requetes API Sirene par secteur x departement] --> B[2. Deduplication et structuration]
    B --> C[3. Dashboard de ciblage]
```

1. **Ingestion** (`src/ingest.py`) : boucle sur 5 codes NAF x 5 départements, appel de l'API officielle, déduplication par SIREN.
2. **Structuration** : tranches d'effectif traduites en libellés lisibles, statut actif/fermé conservé (jamais filtré silencieusement à l'ingestion).
3. **Dashboard** (`app.py`) : filtres département/secteur/statut, vue d'ensemble, liste de ciblage triée par taille.

**Point de décision réutilisable** : ne jamais masquer les établissements fermés dans les données brutes, seulement au niveau de l'affichage (checkbox explicite), pour que l'utilisateur garde le contrôle sur ce qu'il voit.

---

## 3. Documentation

- [`README.md`](README.md), contexte métier, architecture, chiffres réels du dernier chargement.
- [`PROMPT_LOG.md`](PROMPT_LOG.md), méthode de construction, y compris la vérification des codes NAF sur données réelles avant de les fixer.

---

## 4. Templates réutilisables

- **`src/ingest.py`** : pattern de croisement secteur x territoire sur l'API Sirene, transposable à n'importe quel autre secteur (changer `NAF_CIBLES`) ou région (changer `DEPARTEMENTS_NORMANDIE`).
- **Table `TRANCHES_EFFECTIF`** : mapping officiel INSEE réutilisable tel quel dans tout projet manipulant des tranches d'effectif Sirene.

**Règle de transposition** : pour un cas réel, ajuster `NAF_CIBLES` aux secteurs du client et `DEPARTEMENTS_NORMANDIE` à son territoire de prospection, le reste du pipeline ne change pas.

---

*Gisèle Metouck, Consultante Data Steward & Gouvernance · [GitHub](https://github.com/Kingdmfncr)*
