# Accès au registre selon l’environnement

Appliquer la [procédure commune d’écriture et de rejeu](ecriture.md). Identifier les fonctions de recherche Drive, lecture Sheets, mise à jour Sheets et Mémoire réellement disponibles avant d’appeler un outil.

- Claude utilise les connecteurs autorisés du compte et conserve `/registre-decisions:consigner-decision`.
- ChatGPT utilise les actions Google Drive/Sheets exposées et le plugin Mémoire lorsqu’il est connecté. Les noms et les paramètres des actions sont à découvrir dans la session.
- Codex utilise les connexions MCP disponibles dans son environnement et les instructions `AGENTS.md` applicables. Une absence d’écriture permet de préparer une proposition sourcée en attente de consignation.

Une connexion absente, une permission refusée ou un timeout doit être rapporté avec l’étape concernée. Après timeout, relire les lignes et le Journal avant de réessayer. Vérifier une écriture par relecture avant d’annoncer sa consignation. Les conversations de l’autre assistant nécessitent un export ou un document partagé accessible. Pour régénérer le graphe, charger la skill complète `graphe-decisions-projet` et ses ressources embarquées.
