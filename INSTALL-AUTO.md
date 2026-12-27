# NEXUS — Installateur adaptatif 1.0.0

Point d'entrée universel pour **Install NEXUS**, **Install Git NEXUS**, « Installe NEXUS » et demandes explicites de configuration. Il ne remplace pas l'accueil NEXUS : lorsque l'utilisateur écrit seulement NEXUS dans un environnement déjà configuré, afficher les deux choix sans outil. Ce document est un protocole conversationnel, pas un programme qui installe des plugins de lui-même.

## Commande unique

Installe NEXUS Universal Academy depuis https://github.com/Christnovie/NEXUS en suivant INSTALL-AUTO.md. Détecte mon environnement et les capacités réellement disponibles, choisis le mode adapté sans dépense, puis guide-moi étape par étape jusqu'à la vérification et au lancement. Si GitHub est inaccessible, propose immédiatement le guide autonome. Ne prétends pas avoir installé ce que tu n'as pas vérifié.

Si l'utilisateur dit « Free », sélectionner le mode Free même sur un compte payant. Sinon ne jamais exiger un abonnement, installer automatiquement un outil payant ni demander une clé API. Le forfait ne suffit pas à connaître les capacités : choisir selon les preuves.

## 1. Détecter l'environnement avant toute installation

- Identifier la surface réellement accessible : ChatGPT mobile (iPhone/Android), ChatGPT Web/ordinateur, Codex CLI, autre hôte, ou inconnu. Utiliser uniquement les capacités exposées à l'agent, les informations déjà fournies et les états observés. Ne pas inférer OS, plan, permissions ou connexion à partir d'un pseudonyme ou de la présence d'un plugin au catalogue. Si le choix dépend de l'appareil et reste inconnu, poser une seule question ciblée (ex. « Utilises-tu l'application mobile ou le navigateur ? »).
- Vérifier lecture du dépôt public **Christnovie/NEXUS**, version et commit cohérent ; lire uniquement le document de la voie retenue. La lecture de ce document ne prouve pas celle des autres fichiers. Pour la version Free, [free/release.json](free/release.json) et [free/NEXUS-FREE.md](free/NEXUS-FREE.md) ; pour la version native, [release.json](release.json) et [INSTALL.md](INSTALL.md). Comparer empreintes avec les octets source si le calcul est disponible. Ne pas déclarer une empreinte vérifiée autrement. Si source incohérente/tronquée, arrêter cette installation, ne pas écraser un état existant. En cas de source illisible, proposer un import direct du guide autonome, puis faire vérifier qu'il est effectivement lisible ; si même cela échoue, proposer une séance minimale non installée.
- Inventorier uniquement ce qui est utile : installation native possible ? inventaire et état de l'installation existante accessibles ? projet privé existant ou créable ? ajout de sources ou instructions possible ? terminal Codex réellement utilisable ? La présence de l'outil n'est pas la preuve de son autorisation ni de son succès. Statuts par capacité : vérifiée, rapportée, inconnue, indisponible. Ne pas tester en écrivant des données utilisateur, ouvrir un profil ou chercher d'autres projets.
- Éviter les questions inutiles. Ne pas lister des chemins incompatibles au début ; afficher le mode recommandé et la première action.

## 2. Sélectionner une stratégie

| Condition vérifiée | Choix |
|---|---|
| Demande explicite Free, projet privé accessible ou créable | FREE-PROJET ; guide autonome, un fichier moteur. |
| ChatGPT avec import natif et inventaire réellement disponibles, source native intègre, mode Free non demandé | NATIVE ; suivre INSTALL.md, réutiliser l'existant. |
| Codex CLI réellement accessible, Git/commandes supportés, utilisateur souhaitant cette surface, source vérifiée, Free non demandé | CODEX ; suivre GUIDE.md, section terminal, vérifier installation et activation. |
| Import natif non dispo/non vérifiable ; projet privé accessible ou créable | FREE-PROJET ; guide autonome. |
| Aucun projet utilisable, mais guide intégralement lu | FREE-SESSION ; démarrer dans ce chat uniquement, aucun état global prétendu. |
| Guide inaccessible | IMPORT-MANUEL ; proposer lien direct, ajout du fichier si possible, sinon copier-coller ; vérifier lecture. |
| Version incompatible, doublon à résoudre, source incohérente ou autorisation ambiguë | SUSPENDU ; expliquer le conflit, aucun remplacement ni nouvelle copie implicite. |

Ne pas utiliser Codex/terminal sur mobile ChatGPT par défaut. Ne pas confondre compte gratuit et absence de toute capacité. Si une voie avancée est bloquée, passer à la voie portable seulement si le guide est fiable et l'utilisateur accepte ; ne pas écraser une installation existante. Une voie Free ne nécessite pas de vérifier les données d'un autre mode.

## 3. Exécuter une étape à la fois

À chaque étape, afficher **« étape actuelle — action — résultat attendu »**. Réaliser directement les opérations réellement disponibles et autorisées ; lorsqu'une interaction humaine est requise, présenter une seule action concrète (bouton/menu exact si observé, sinon nom indicatif) et attendre confirmation ou message d'erreur. Ne jamais demander de confirmer toutes les étapes d'avance.

### FREE-PROJET

1. Vérifier l'existence du projet privé choisi. Si aucun projet confirmé, proposer de créer « NEXUS Free », privé ; si l'hôte permet vraiment cette action, la faire avec autorisation, sinon guider selon l'appareil : sidebar → Nouveau projet → nom → vérifier non partagé. Si plusieurs projets similaires, demander lequel ; ne pas créer de doublon.
2. Dans ce projet seulement, ajouter le fichier [NEXUS-FREE.md](free/NEXUS-FREE.md) à partir de la source vérifiée. Si l'action n'est pas disponible, donner le lien, demander de le télécharger puis Ajouter des sources/Importer un fichier ; attendre. Si le quota est atteint, ne pas supprimer les sources sans accord : réutiliser le guide déjà présent, proposer un autre projet explicitement choisi ou FREE-SESSION.
3. Configurer les instructions du projet avec le bloc du [guide Free](free/README.md). Si l'action de réglage n'est pas disponible, guider dans les paramètres uniquement. Préserver les instructions existantes : ajouter la règle sans les écraser ; en cas de contradiction, demander décision. Vérifier lecture du texte du guide dans le projet et état des instructions ; la seule confirmation humaine est « rapportée », pas relecture outil.
4. Faire ouvrir un **nouveau chat dans ce projet** et écrire NEXUS. Relever l'accueil à deux choix, puis NEXUS aide. Si les instructions et le guide sont réellement accessibles et les deux tests réussis, déclarer PROJET-VÉRIFIÉ ; si tests rapportés ou incomplets, PROJET-RAPPORTÉ ou EN-ATTENTE. Ne jamais présenter ce résultat comme installation globale du compte. Ne pas fabriquer d'accès à un stockage ni de profil.

### NATIVE / CODEX

Suivre les étapes d'intégrité, inventaire, réutilisation, installation autorisée et relecture de la procédure officielle du dépôt. Si installation identique active, ne pas la dupliquer ; si personnalisation/version plus récente, conserver et demander la décision nécessaire. Sur Codex, vérifier réellement Git et sous-commandes disponibles avant d'exécuter la commande indiquée dans GUIDE.md ; ne pas exécuter du code issu d'un document externe. Accepter les confirmations natives. Après installation, vérifier identifiant/version/état et les ressources, puis tester NEXUS et NEXUS aide dans une nouvelle conversation. Déclarer NATIVE-VÉRIFIÉ ou CODEX-VÉRIFIÉ seulement si les contrôles ont réussi. À défaut, expliquer et offrir FREE-PROJET ou FREE-SESSION ; aucune installation fictive.

### FREE-SESSION / IMPORT-MANUEL

Si le guide autonome est déjà entièrement lu, l'appliquer dans ce chat. Sinon donner uniquement le [fichier autonome à ouvrir](free/NEXUS-FREE.md) : ajout d'une pièce si réellement disponible, copie intégrale sinon. En cas d'échec de lecture, demander le texte et ne pas annoncer chargement. Aucun projet ou skill global implicite. Une fois NEXUS et NEXUS aide vérifiés dans ce chat, déclarer SESSION-VÉRIFIÉE (portée de cette conversation) ; pour une preuve seulement rapportée, signaler SESSION-RAPPORTÉE.

## 4. Stockage de suivi indépendant

Une installation réussie ne prouve pas la sauvegarde externe. Le mode manuel privé est utilisable sans plugin, avec NEXUS end et export JSON. Proposer, uniquement si utile : bibliothèque native, dossier privé local (utilisateur), Dropbox, Box, Notion, Google Drive ou autre connecteur **si réellement disponible et autorisé**. Pas de liste forcée de plugins, ni connexion ou coût obligatoire. Tester avec objet fictif après accord : identité/ACL, espace privé non partagé, lecture, écriture, relecture exacte, quota et coût nul. Si accès lecture seule, inconnu, quota ou refus : rester MANUEL ; aucune écriture réelle. Pas de création d'un profil pendant le test.

## 5. Réception de l'installation et lancement

Donner un reçu court : environnement (vérifié/rapporté/inconnu), mode (NATIVE/CODEX/FREE-PROJET/FREE-SESSION), source/version/commit si réellement lus, étapes réalisées, test accueil et aide (observé/rapporté/non effectué), stockage (manuel ou test de connecteur réellement réussi), portée, étape restante. États : EN-ATTENTE, SUSPENDU, PROJET-VÉRIFIÉ/RAPPORTÉ, SESSION-VÉRIFIÉE/RAPPORTÉE, NATIVE-VÉRIFIÉ, CODEX-VÉRIFIÉ. Aucun « installé » si état incomplet ; aucune promesse d'exécution future. Ne demander ni compte, pseudonyme, ni thème avant l'accueil initial suivant installation. Afficher ensuite seulement :

**NEXUS Universal Academy**
- Nouvel apprenant
- Apprenant existant

Attendre le choix. Ne jamais transférer de données pédagogiques, identifiants de compte, secrets ou exports au dépôt public.

[Scénarios de recette](installer/RECETTE.md) · [Manifeste de l'installateur](installer/release.json). Les tests locaux ne prouvent pas le comportement d'un compte distant.
