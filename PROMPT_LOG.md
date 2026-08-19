# PROMPT LOG : comment j'ai construit ce projet avec l'IA

> Je n'ai pas de background développeur. La valeur n'est pas dans le code, elle est dans le cadrage et la vérification de ce qui est réellement vrai avant de coder.

---

## Contexte de départ

Troisième projet d'un brief pour préparer un échange avec le Business Manager d'une ESN. Le concept initial de ce 3e projet (SOP-Cleaner, un outil texte vers diagramme) a été remplacé en cours de cadrage : Gisèle a partagé une piste plus alignée avec le reste de la stratégie, un dashboard de ciblage territorial sur données Sirene réelles, pour aider une ESN à identifier des laboratoires ou entreprises de santé d'une région donnée.

## Étape 1, vérifier l'API et les codes NAF avant de coder

L'IA a testé en direct l'API Sirene officielle (recherche-entreprises.api.gouv.fr, déjà utilisée ailleurs dans le portfolio pour un autre projet) sur plusieurs codes NAF candidats (fabrication pharmaceutique, cosmétique, biotechnologie) avant de les fixer dans le code, pour confirmer que chaque code renvoyait bien des résultats réels et pertinents. Un vrai résultat inattendu et positif : la recherche sur le code pharmaceutique en Seine-Maritime a remonté Sanofi Winthrop Industrie, une entreprise réelle et reconnue du secteur, bonne validation que les codes NAF choisis sont pertinents.

## Étape 2, structurer sans filtrer en silence

348 établissements réels récupérés sur 5 secteurs x 5 départements normands, dont 299 actifs et 49 fermés. Décision de cadrage : ne jamais retirer les établissements fermés des données elles-mêmes, seulement les filtrer à l'affichage via une case à cocher explicite, pour que l'utilisateur garde le contrôle sur ce qu'il voit plutôt que de recevoir une liste déjà nettoyée sans le savoir.

## Bug trouvé en testant

Du code de filtrage laissé à moitié écrit pendant le développement (`if False else df_filtre`, qui ne faisait jamais rien) a été repéré et nettoyé avant la mise en test, plutôt que laissé tel quel parce qu'il ne cassait rien visiblement.

---

## Ce que ce projet prouve

| Compétence démontrée | Preuve |
|---|---|
| Croisement de données réelles multi-critères | 5 secteurs x 5 départements, API officielle interrogée en direct |
| Vérification avant codage | Codes NAF testés un par un sur données réelles avant d'être fixés |
| Rigueur sur le filtrage | Établissements fermés jamais retirés silencieusement des données |
| Relecture de son propre code | Code de filtrage mort repéré et nettoyé avant livraison |

---

## Ma conclusion

> Construire un outil de ciblage à partir d'un vrai référentiel public demande de vérifier chaque critère sur des données réelles avant de le figer dans le code, pas de faire confiance à un nom de code NAF qui a l'air correct.

*Gisèle Metouck, Consultante Data Steward & Gouvernance*
