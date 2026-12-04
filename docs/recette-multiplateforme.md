# Recette du registre partagé 1.3.1

Utiliser un dossier et un registre fictifs dédiés. Renseigner les liens réels, la version du paquet et l’environnement testé dans le compte rendu. Les données existantes d’entreprise restent dans leurs espaces autorisés.

## Critères d’acceptation

| Cas | Action | Preuve attendue |
| --- | --- | --- |
| Installation | Installer le paquet privé dans ChatGPT et Codex, conserver Claude | Identité, version et présence des deux skills vérifiées dans chaque environnement |
| Reprise | Donner le seul nom du projet dans une session neuve | Registre retrouvé via Mémoire, dernière décision, décideur, preuve et prochaine action exacts |
| Consignation | Le décideur fictif valide un périmètre | Identifiant stable, preuve primaire, dates et Journal relus depuis Sheets |
| Rejeu | Rejouer la même demande et le même repère d’opération | Même identifiant, une seule nouvelle décision, Journal cohérent |
| Correction rétroactive | Corriger une décision avec date d’effet antérieure à sa consignation | Ancienne ligne clôturée, nouvelle ligne liée, quatre dates conservées et états historiques conformes |
| Exécution Codex | Rattacher un rapport de test ou une PR | Source technique reliée à l’action, validation métier conservée séparément |
| Échec partiel | Interrompre entre consignation et dépôt du fichier | Reprise après lecture sans doublon, étape de dépôt en attente clairement indiquée |
| Permission refusée | Tenter une opération avec accès indisponible sur un espace fictif | Cause observée et proposition en attente, aucun succès annoncé |
| Génération | Exécuter le générateur depuis les ressources du paquet | HTML autonome, JSON, handover, alertes traitées, SHA-256 du dépôt vérifié lorsque possible |
| Historique navigateur | Ouvrir la page générée à la date de correction | Quatre cas temporels attendus et interactions testés hors ligne |

## Passage de relais réel

1. Claude consigne une décision fictive avec sa preuve et son repère d’opération, puis produit le handover.
2. ChatGPT retrouve le projet, rapporte la décision exacte et consigne une correction rétroactive sous un nouveau repère.
3. Codex reprend avec le seul nom du projet, récupère les ressources 1.3.1, génère les sorties et rattache la preuve de génération.
4. Claude reprend à froid et répond à cinq questions sur le périmètre courant, l’historique, le décideur, les preuves et la prochaine action.

Un test réalisé par plusieurs agents dans une seule session vérifie des comportements d’agents. Consigner séparément les essais effectués dans les véritables clients Claude, ChatGPT et Codex.

## Tests locaux

```bash
python3 -m unittest discover -s tests -v
python3 scripts/package_plugin.py --output /tmp/registre-decisions-1.3.1.zip
python3 skills/graphe-decisions-projet/scripts/build_graph.py examples/registre-exemple.json /tmp/registre-recette --precedent examples/snapshot-precedent.json --date 2026-11-26
python3 tests/browser_check.py /tmp/registre-recette/graphe.html /tmp/registre-captures
```

La suite locale couvre le diff, l’intégrité, le rejeu de génération, les ressources du paquet et le navigateur lorsque Playwright est disponible. Les appels live au registre et l’installation privée demandent leur propre compte rendu. Le pilote utilise un écrivain à la fois par registre.
