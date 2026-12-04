# Adaptations par environnement

Identifier les outils réellement exposés et leurs paramètres avant tout appel. Appliquer le même modèle de registre et les mêmes règles de preuve dans chaque environnement. La connexion à Google Drive/Sheets et à Mémoire est gérée séparément du paquet de skills.

## Claude

Conserver les commandes `/registre-decisions:consigner-decision` et `/registre-decisions:graphe-decisions-projet`. Utiliser les connecteurs Drive et Sheets autorisés dans le compte. Si l’outil de dépôt attend une référence `sha256:<empreinte>:<chemin absolu>`, fournir cette référence selon son contrat. Les skills importées individuellement doivent contenir leurs références et, pour le graphe, le dossier `scripts/` complet.

Pour un aperçu Claude, publier le même `graphe.html` comme `index.html` d’un Artifact si ce mécanisme est disponible et demandé. Déclarer la capacité `downloads` si le client l’exige. Le HTML conserve le téléchargement autonome via Blob pour les autres navigateurs. Vérifier la visibilité réelle de l’Artifact avant d’en annoncer l’accès.

## ChatGPT Work

Découvrir les actions Google Drive exposées, dont la lecture de plages Sheets, la mise à jour par lot et le dépôt de fichiers. Résoudre chaque nom à partir de la liste d’outils disponible. Lire l’index de Mémoire puis la note pertinente avant le registre. Les autorisations portent sur le compte Google réellement connecté.

Monter les ressources du paquet selon le mécanisme de skills disponible et lancer le Python embarqué dans l’environnement d’exécution. Pour déposer le résultat, utiliser les paramètres et le transfert de fichiers du connecteur Drive disponible. Lorsque `update_file` accepte `fileId`, `file_uri` et `mime_type`, archiver d’abord une copie datée de la version courante, puis remplacer ses octets en conservant son identifiant. Relire le contenu et l’identifiant après la mise à jour. Si cette capacité manque, déposer une nouvelle version dans le même dossier et conserver le lien stable du dossier. Les références de fichier propres à Claude doivent être adaptées au contrat de cet outil. Présenter le lien Drive après confirmation du dépôt. Un aperçu local ou un lien de fichier peut compléter le résultat si la surface le permet.

## Codex

Lire les instructions `AGENTS.md` applicables au checkout et charger la skill depuis le plugin installé ou ses fichiers locaux. Utiliser Python 3.9+ et le générateur embarqué. Chercher le registre via Mémoire si cette connexion existe, sinon via le Drive accessible ou un lien déjà fourni par l’utilisateur.

Si le registre est lisible mais que l’écriture manque, préparer une proposition avec l’identifiant de décision, la preuve et l’action cible. La présenter comme en attente de consignation. Les commits et PR servent de sources d’exécution. Si les connecteurs manquent complètement, demander l’export JSON et le handover ou travailler à partir de ceux déjà fournis, en indiquant leur date.

## Accès, dépôt et planification

Après une écriture, relire la destination et vérifier identifiants, dates et preuves. Après un dépôt, télécharger le fichier et comparer son SHA-256 si l’outil permet l’accès aux octets. Si seul un aperçu textuel est disponible, vérifier ce qui est lisible et signaler que l’intégrité binaire reste à confirmer. Si le transfert est bloqué, conserver les sorties et annoncer le dépôt en attente avec la cause observée.

Découvrir le mécanisme de tâches planifiées uniquement lorsqu’une planification est demandée. Vérifier qu’il peut accéder au registre, aux scripts et au dossier cible au moment de l’exécution. Conserver une tâche existante si elle correspond déjà au projet. La disponibilité varie selon la surface et les autorisations. Rapporter séparément les étapes préparées, installées et vérifiées en comportement.
