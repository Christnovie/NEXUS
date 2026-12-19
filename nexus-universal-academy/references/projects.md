# projects

## Source · library/catalogues/computing.md

# Catalogue NEXUS — 144 projets
Chaque entrée est un brief initial, pas un tutoriel ni un cahier des charges complet. Le mentor contextualise contraintes, outils, tests indépendants et livrables. Les durées sont des hypothèses de travail à ajuster, hors révisions et théorie. Les prédécesseurs sont indicatifs et peuvent être sautés sur preuve.
Niveaux de projet : 1 fondations; 2 application; 3 conception; 4 intégration/recherche. Ces niveaux ne sont pas des niveaux SFIA.

## Mathématiques et algorithmique
Notions : logique, preuves, complexité, graphes, probabilités, optimisation numérique.

### P001 — Calculatrice rationnelle
Niveau 1 · 3–5 h · Prédécesseur indicatif : diagnostic.

**Notions :** Fractions exactes et exceptions. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer aux résultats symboliques et tester division par zéro. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P002 — Simulateur de probabilités
Niveau 1 · 3–5 h · Prédécesseur indicatif : P001.

**Notions :** Monte-Carlo et distributions. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer fréquence et valeur théorique avec intervalle d'incertitude. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P003 — Benchmark de tris
Niveau 1 · 3–5 h · Prédécesseur indicatif : P002.

**Notions :** Complexité et invariants. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Mesurer plusieurs tailles et distributions avec graines fixes. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P004 — Bibliothèque de structures
Niveau 2 · 6–10 h · Prédécesseur indicatif : P003.

**Notions :** Listes, piles, files, hash. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tests de propriétés et comparaison à une référence. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P005 — Moteur de recherche de chemin
Niveau 2 · 6–10 h · Prédécesseur indicatif : P004.

**Notions :** BFS, Dijkstra, A*. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vérifier coût optimal sur graphes connus et obstacles. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P006 — Solveur de Sudoku
Niveau 2 · 6–10 h · Prédécesseur indicatif : P005.

**Notions :** Contraintes et backtracking. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Détecter absence ou multiplicité de solutions. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P007 — Moteur de recommandation simple
Niveau 3 · 12–20 h · Prédécesseur indicatif : P006.

**Notions :** Vecteurs et similarité. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer à une baseline de popularité. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P008 — Simulateur de files d'attente
Niveau 3 · 12–20 h · Prédécesseur indicatif : P007.

**Notions :** Processus stochastiques. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer au modèle analytique sous hypothèses explicites. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P009 — Optimiseur de planning
Niveau 3 · 12–20 h · Prédécesseur indicatif : P008.

**Notions :** Programmation linéaire et contraintes. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vérifier faisabilité et écart à une borne. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P010 — Solveur numérique d'EDO
Niveau 4 · 25–40 h · Prédécesseur indicatif : P009.

**Notions :** Euler, Runge-Kutta, erreurs. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tracer convergence sur solution analytique. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P011 — Moteur de calcul matriciel
Niveau 4 · 25–40 h · Prédécesseur indicatif : P010.

**Notions :** Algèbre linéaire et précision. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer erreurs et performances à une bibliothèque fiable. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P012 — Étude de performance algorithmique
Niveau 4 · 25–40 h · Prédécesseur indicatif : P011.

**Notions :** Recherche expérimentale. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Rapport reproductible avec hypothèses, intervalles et limites. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

## Programmation et génie logiciel
Notions : C, Python, C#, types, mémoire, conception, tests, architecture.

### P013 — Gestionnaire de tâches CLI
Niveau 1 · 3–5 h · Prédécesseur indicatif : diagnostic.

**Notions :** Entrées, fichiers, validation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Persistance et entrées invalides testées. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P014 — Bibliothèque de chaînes en C
Niveau 1 · 3–5 h · Prédécesseur indicatif : P013.

**Notions :** Pointeurs, allocation, tailles. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tests de limites et analyse mémoire. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P015 — Outil de conversion CSV
Niveau 1 · 3–5 h · Prédécesseur indicatif : P014.

**Notions :** Parsing et erreurs. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Gérer guillemets, Unicode et lignes malformées. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P016 — Gestionnaire de budget local
Niveau 2 · 6–10 h · Prédécesseur indicatif : P015.

**Notions :** Modélisation et transactions. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Rapprocher un jeu de transactions connu. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P017 — Bibliothèque de chiffrement d'exercice
Niveau 2 · 6–10 h · Prédécesseur indicatif : P016.

**Notions :** Concepts cryptographiques et interfaces. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vecteurs de test; distinguer exercice et production avec bibliothèque éprouvée. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P018 — Analyseur de logs
Niveau 2 · 6–10 h · Prédécesseur indicatif : P017.

**Notions :** Streaming et modularité. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Traiter fichier volumineux à mémoire bornée. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P019 — Gestionnaire de versions miniature
Niveau 3 · 12–20 h · Prédécesseur indicatif : P018.

**Notions :** Hash, objets et historique. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Reconstituer versions et signaler corruption. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P020 — Interpréteur de langage
Niveau 3 · 12–20 h · Prédécesseur indicatif : P019.

**Notions :** Lexer, parseur, AST. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tests de syntaxe, portée et erreurs. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P021 — Moteur de plugins
Niveau 3 · 12–20 h · Prédécesseur indicatif : P020.

**Notions :** Interfaces et isolation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Charger extension compatible et refuser une incompatible. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P022 — Refonte d'un monolithe
Niveau 4 · 25–40 h · Prédécesseur indicatif : P021.

**Notions :** Découplage et migration. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tests de non-régression avant/après. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P023 — Service de facturation fictive
Niveau 4 · 25–40 h · Prédécesseur indicatif : P022.

**Notions :** Idempotence et invariants métier. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Pannes injectées sans double facturation. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P024 — Bibliothèque open source maintenable
Niveau 4 · 25–40 h · Prédécesseur indicatif : P023.

**Notions :** API, compatibilité et documentation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Version publiée localement, changelog et revue indépendante. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

## Systèmes, Linux et architecture machine
Notions : processus, mémoire virtuelle, fichiers, concurrence, systèmes d'exploitation.

### P025 — Laboratoire Linux
Niveau 1 · 3–5 h · Prédécesseur indicatif : diagnostic.

**Notions :** Shell, permissions, processus. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Reproduire configuration depuis un script et vérifier droits. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P026 — Mini-shell
Niveau 1 · 3–5 h · Prédécesseur indicatif : P025.

**Notions :** Processus et redirections. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester pipelines, erreurs et codes de sortie. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P027 — Moniteur système
Niveau 1 · 3–5 h · Prédécesseur indicatif : P026.

**Notions :** CPU, RAM, I/O. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer métriques aux outils du système. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P028 — Gestionnaire de sauvegardes
Niveau 2 · 6–10 h · Prédécesseur indicatif : P027.

**Notions :** Snapshots et intégrité. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Restaurer fichier supprimé et vérifier hash. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P029 — Allocateur mémoire pédagogique
Niveau 2 · 6–10 h · Prédécesseur indicatif : P028.

**Notions :** Heap et fragmentation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Stress tests et invariant de non-chevauchement. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P030 — Serveur concurrent local
Niveau 2 · 6–10 h · Prédécesseur indicatif : P029.

**Notions :** Threads, synchronisation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tests de charge et détection de courses. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P031 — Simulateur d'ordonnancement
Niveau 3 · 12–20 h · Prédécesseur indicatif : P030.

**Notions :** Politiques CPU. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer latence et équité sur traces fixes. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P032 — Système de fichiers miniature
Niveau 3 · 12–20 h · Prédécesseur indicatif : P031.

**Notions :** Blocs et métadonnées. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Remonter après interruption simulée. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P033 — Machine virtuelle à bytecode
Niveau 3 · 12–20 h · Prédécesseur indicatif : P032.

**Notions :** ISA, pile et exécution. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Exécuter programmes de référence et refuser opcodes invalides. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P034 — Bootloader de laboratoire
Niveau 4 · 25–40 h · Prédécesseur indicatif : P033.

**Notions :** Démarrage et mémoire. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Démarrer uniquement dans émulateur et documenter étapes. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P035 — Noyau minimal en émulateur
Niveau 4 · 25–40 h · Prédécesseur indicatif : P034.

**Notions :** Interruptions et mémoire. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Démontrer exceptions et tests reproductibles. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P036 — Analyse de panne système
Niveau 4 · 25–40 h · Prédécesseur indicatif : P035.

**Notions :** Profilage et diagnostic. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Rapport causal avec hypothèses falsifiées et correctif mesuré. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

## Réseaux et télécommunications
Notions : TCP/IP, DNS, HTTP, routage, TLS, IPv6, diagnostic.

### P037 — Cartographie réseau domestique autorisé
Niveau 1 · 3–5 h · Prédécesseur indicatif : diagnostic.

**Notions :** Topologie et adressage. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Documenter appareils autorisés et limites. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P038 — Calculateur de sous-réseaux
Niveau 1 · 3–5 h · Prédécesseur indicatif : P037.

**Notions :** CIDR et IPv4/IPv6. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester préfixes limites et adresses invalides. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P039 — Client DNS pédagogique
Niveau 1 · 3–5 h · Prédécesseur indicatif : P038.

**Notions :** Résolution et format DNS. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer réponses au résolveur système. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P040 — Serveur HTTP minimal
Niveau 2 · 6–10 h · Prédécesseur indicatif : P039.

**Notions :** TCP et protocole HTTP. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester requêtes valides et malformées en local. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P041 — Laboratoire VLAN virtuel
Niveau 2 · 6–10 h · Prédécesseur indicatif : P040.

**Notions :** Segmentation et routage. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vérifier flux autorisés et refusés. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P042 — Proxy HTTP local
Niveau 2 · 6–10 h · Prédécesseur indicatif : P041.

**Notions :** Intermédiation et cache. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vérifier expiration et absence de fuite de données. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P043 — Superviseur réseau
Niveau 3 · 12–20 h · Prédécesseur indicatif : P042.

**Notions :** Latence, perte et disponibilité. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Injecter perte et alerter selon seuil. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P044 — Laboratoire VPN personnel
Niveau 3 · 12–20 h · Prédécesseur indicatif : P043.

**Notions :** Tunnels et clés. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vérifier routes et absence de fuite sur réseau de test. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P045 — Simulateur de routage
Niveau 3 · 12–20 h · Prédécesseur indicatif : P044.

**Notions :** Graphes et convergence. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Panne de lien et reconvergence mesurée. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P046 — Service de transfert fiable
Niveau 4 · 25–40 h · Prédécesseur indicatif : P045.

**Notions :** Retransmission et contrôle de flux. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Injecter pertes et comparer intégrité. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P047 — Réseau multi-sites virtualisé
Niveau 4 · 25–40 h · Prédécesseur indicatif : P046.

**Notions :** Routage et redondance. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Panne d'un lien sans perte durable de service. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P048 — Diagnostic de panne réseau complexe
Niveau 4 · 25–40 h · Prédécesseur indicatif : P047.

**Notions :** Méthode par couches. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Localiser cause injectée à partir de traces et justifier. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

## Web, mobile et interfaces
Notions : HTML, CSS, JavaScript, API, accessibilité, UX, PWA.

### P049 — Portfolio accessible
Niveau 1 · 3–5 h · Prédécesseur indicatif : diagnostic.

**Notions :** HTML sémantique et CSS. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Navigation clavier et audit accessibilité. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P050 — Tableau de bord interactif
Niveau 1 · 3–5 h · Prédécesseur indicatif : P049.

**Notions :** État et événements. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester erreurs et petits écrans. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P051 — Application de notes hors ligne
Niveau 1 · 3–5 h · Prédécesseur indicatif : P050.

**Notions :** Stockage et PWA. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Créer, modifier et relire sans réseau. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P052 — API de réservation fictive
Niveau 2 · 6–10 h · Prédécesseur indicatif : P051.

**Notions :** HTTP et validation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Conflits de réservation et contrats testés. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P053 — Gestionnaire de tâches collaboratif
Niveau 2 · 6–10 h · Prédécesseur indicatif : P052.

**Notions :** Auth et autorisation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Un utilisateur ne lit pas les tâches privées d'un autre. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P054 — Catalogue avec recherche
Niveau 2 · 6–10 h · Prédécesseur indicatif : P053.

**Notions :** Pagination et UX. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester filtres combinés et états vides. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P055 — Application mobile de journal
Niveau 3 · 12–20 h · Prédécesseur indicatif : P054.

**Notions :** Cycle de vie et stockage. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Reprise après fermeture et hors ligne. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P056 — Éditeur collaboratif simplifié
Niveau 3 · 12–20 h · Prédécesseur indicatif : P055.

**Notions :** WebSocket et concurrence. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Deux clients convergent après reconnexion. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P057 — Tableau de bord temps réel
Niveau 3 · 12–20 h · Prédécesseur indicatif : P056.

**Notions :** Streaming et backpressure. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Mesurer latence et gérer déconnexion. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P058 — Application e-commerce de test
Niveau 4 · 25–40 h · Prédécesseur indicatif : P057.

**Notions :** Panier, transactions, accessibilité. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Paiement simulé et absence de commandes doublées. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P059 — Migration d'une application web
Niveau 4 · 25–40 h · Prédécesseur indicatif : P058.

**Notions :** Compatibilité et performance. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Mesurer avant/après avec scénarios identiques. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P060 — Produit web complet
Niveau 4 · 25–40 h · Prédécesseur indicatif : P059.

**Notions :** Design système et exploitation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tests utilisateurs consentants, sécurité et déploiement de démonstration. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

## Données et bases de données
Notions : SQL, modélisation, index, transactions, ETL, gouvernance.

### P061 — Base d'inventaire
Niveau 1 · 3–5 h · Prédécesseur indicatif : diagnostic.

**Notions :** Schéma et contraintes. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Rejeter doublons et relations invalides. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P062 — Tableau de requêtes SQL
Niveau 1 · 3–5 h · Prédécesseur indicatif : P061.

**Notions :** Jointures et agrégations. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer résultats à des cas calculés manuellement. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P063 — Import de données publiques
Niveau 1 · 3–5 h · Prédécesseur indicatif : P062.

**Notions :** Nettoyage et types. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Rapport lignes rejetées et provenance. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P064 — Analyse de performances SQL
Niveau 2 · 6–10 h · Prédécesseur indicatif : P063.

**Notions :** Index et plans. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer EXPLAIN et temps sur jeux identiques. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P065 — Gestionnaire de stock transactionnel
Niveau 2 · 6–10 h · Prédécesseur indicatif : P064.

**Notions :** Isolation et concurrence. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Empêcher stock négatif sous accès concurrent. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P066 — Entrepôt analytique
Niveau 2 · 6–10 h · Prédécesseur indicatif : P065.

**Notions :** Dimensions et faits. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Rapprocher totaux source et entrepôt. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P067 — Pipeline ETL idempotent
Niveau 3 · 12–20 h · Prédécesseur indicatif : P066.

**Notions :** Transformations et reprise. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Relancer sans doublons après panne injectée. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P068 — Moteur de recherche textuelle
Niveau 3 · 12–20 h · Prédécesseur indicatif : P067.

**Notions :** Index et pertinence. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Mesurer rappel et précision sur corpus annoté. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P069 — Catalogue de données
Niveau 3 · 12–20 h · Prédécesseur indicatif : P068.

**Notions :** Métadonnées et lignage. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tracer un indicateur jusqu'à sa source. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P070 — Réplication de base de test
Niveau 4 · 25–40 h · Prédécesseur indicatif : P069.

**Notions :** Cohérence et reprise. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Mesurer retard et restauration contrôlée. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P071 — Moteur clé-valeur persistant
Niveau 4 · 25–40 h · Prédécesseur indicatif : P070.

**Notions :** WAL et compaction. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Récupérer après arrêt brutal et tester intégrité. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P072 — Plateforme de données publique
Niveau 4 · 25–40 h · Prédécesseur indicatif : P071.

**Notions :** Gouvernance et qualité. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Pipeline reproductible, contrôles et documentation. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

## Cybersécurité et protection
Notions : modèle de menace, auth, cryptographie appliquée, durcissement, réponse à incident.

### P073 — Inventaire de risques
Niveau 1 · 3–5 h · Prédécesseur indicatif : diagnostic.

**Notions :** Actifs et menaces. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Prioriser risques et justifier mesures. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P074 — Durcissement d'une VM
Niveau 1 · 3–5 h · Prédécesseur indicatif : P073.

**Notions :** Moindre privilège et mises à jour. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer configuration et tests avant/après. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P075 — Gestionnaire de secrets de démonstration
Niveau 1 · 3–5 h · Prédécesseur indicatif : P074.

**Notions :** Clés et séparation des secrets. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vérifier absence de secrets dans Git et logs. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P076 — Audit d'une application jouet
Niveau 2 · 6–10 h · Prédécesseur indicatif : P075.

**Notions :** Modèle de menace et validation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Reproduire puis corriger défauts sur cible locale. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P077 — Laboratoire de journaux de sécurité
Niveau 2 · 6–10 h · Prédécesseur indicatif : P076.

**Notions :** Détection et faux positifs. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Détecter scénarios synthétiques annotés. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P078 — Authentification robuste
Niveau 2 · 6–10 h · Prédécesseur indicatif : P077.

**Notions :** Hash de mots de passe et MFA de test. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester expiration, verrouillage et révocation. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P079 — PKI locale de test
Niveau 3 · 12–20 h · Prédécesseur indicatif : P078.

**Notions :** Certificats et chaîne de confiance. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Refuser certificat invalide ou expiré. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P080 — Pipeline de vérification de dépendances
Niveau 3 · 12–20 h · Prédécesseur indicatif : P079.

**Notions :** SBOM et vulnérabilités. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Identifier paquet de test et documenter priorisation. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P081 — Plan de réponse à incident fictif
Niveau 3 · 12–20 h · Prédécesseur indicatif : P080.

**Notions :** Triage et conservation des preuves. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Exercice chronométré sur artefacts synthétiques. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P082 — Laboratoire de segmentation défensive
Niveau 4 · 25–40 h · Prédécesseur indicatif : P081.

**Notions :** Isolation et contrôle d'accès. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vérifier matrice des flux et logs. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P083 — Analyse forensique de disque synthétique
Niveau 4 · 25–40 h · Prédécesseur indicatif : P082.

**Notions :** Intégrité et chronologie. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Hash initial/final et timeline vérifiable. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P084 — Architecture zero trust de démonstration
Niveau 4 · 25–40 h · Prédécesseur indicatif : P083.

**Notions :** Identités, politiques et observabilité. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tests de privilèges et simulation d'incident. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

## Intelligence artificielle et apprentissage automatique
Notions : statistiques, ML, réseaux neuronaux, LLM, évaluation, sécurité.

### P085 — Classificateur de règles
Niveau 1 · 3–5 h · Prédécesseur indicatif : diagnostic.

**Notions :** Baseline et métriques. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Matrice de confusion sur exemples annotés. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P086 — Régression de prix fictifs
Niveau 1 · 3–5 h · Prédécesseur indicatif : P085.

**Notions :** Régression et erreurs. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer au prédicteur médian sur test séparé. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P087 — Classification de textes publics
Niveau 1 · 3–5 h · Prédécesseur indicatif : P086.

**Notions :** Features et validation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Évaluer F1 et analyser erreurs. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P088 — Détection d'anomalies synthétiques
Niveau 2 · 6–10 h · Prédécesseur indicatif : P087.

**Notions :** Seuils et faux positifs. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tracer compromis précision/rappel. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P089 — Réseau neuronal simple de zéro
Niveau 2 · 6–10 h · Prédécesseur indicatif : P088.

**Notions :** Gradient et propagation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vérifier gradient numérique et apprentissage. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P090 — Classificateur d'images public
Niveau 2 · 6–10 h · Prédécesseur indicatif : P089.

**Notions :** CNN et augmentation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Évaluer sur jeu indépendant et classes rares. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P091 — Système de recommandation
Niveau 3 · 12–20 h · Prédécesseur indicatif : P090.

**Notions :** Ranking et biais. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer à baseline sur découpage temporel. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P092 — Assistant RAG sur documents publics
Niveau 3 · 12–20 h · Prédécesseur indicatif : P091.

**Notions :** Embeddings et citations. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester fidélité des citations et refus hors corpus. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P093 — Évaluateur de prompts
Niveau 3 · 12–20 h · Prédécesseur indicatif : P092.

**Notions :** Tests et robustesse. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer variantes sur jeu caché et cas adverses bénins. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P094 — Assistant à outils sandbox
Niveau 4 · 25–40 h · Prédécesseur indicatif : P093.

**Notions :** Orchestration et permissions. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester erreurs, autorisations et absence d'actions inattendues. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P095 — Pipeline ML reproductible
Niveau 4 · 25–40 h · Prédécesseur indicatif : P094.

**Notions :** Versionnement et dérive. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Reproduire métriques et simuler changement de distribution. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P096 — Reproduction d'un article ML
Niveau 4 · 25–40 h · Prédécesseur indicatif : P095.

**Notions :** Méthode scientifique. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Rapport d'écarts, ablations et limites matérielles. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

## Électronique et systèmes embarqués
Notions : circuits, logique numérique, microcontrôleurs, capteurs, temps réel.

### P097 — Simulateur de circuits résistifs
Niveau 1 · 3–5 h · Prédécesseur indicatif : diagnostic.

**Notions :** Ohm et Kirchhoff. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer tensions et courants aux calculs. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P098 — Porte logique en simulateur
Niveau 1 · 3–5 h · Prédécesseur indicatif : P097.

**Notions :** Booléen et tables de vérité. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester toutes combinaisons. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P099 — Feu de signalisation simulé
Niveau 1 · 3–5 h · Prédécesseur indicatif : P098.

**Notions :** GPIO et machines à états. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vérifier séquences et temporisations. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P100 — Station météo simulée
Niveau 2 · 6–10 h · Prédécesseur indicatif : P099.

**Notions :** Capteurs et calibration. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer entrées connues et erreurs. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P101 — Enregistreur de mesures
Niveau 2 · 6–10 h · Prédécesseur indicatif : P100.

**Notions :** Échantillonnage et stockage. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vérifier fréquence et données après redémarrage. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P102 — Contrôleur de moteur simulé
Niveau 2 · 6–10 h · Prédécesseur indicatif : P101.

**Notions :** PWM et retour. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Mesurer réponse et limites sans matériel dangereux. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P103 — Protocole série de test
Niveau 3 · 12–20 h · Prédécesseur indicatif : P102.

**Notions :** UART/I2C et framing. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Injecter trames invalides et vérifier reprise. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P104 — Système temps réel simulé
Niveau 3 · 12–20 h · Prédécesseur indicatif : P103.

**Notions :** Ordonnancement et délais. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Mesurer deadlines manquées sous charge. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P105 — CPU 8 bits logique
Niveau 3 · 12–20 h · Prédécesseur indicatif : P104.

**Notions :** ALU et ISA. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Exécuter tests d'instructions et overflow. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P106 — Nœud IoT basse tension simulé
Niveau 4 · 25–40 h · Prédécesseur indicatif : P105.

**Notions :** Télémétrie et énergie. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Mesurer budget énergétique estimé et reprise réseau. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P107 — Contrôleur embarqué tolérant aux pannes
Niveau 4 · 25–40 h · Prédécesseur indicatif : P106.

**Notions :** Watchdog et états sûrs. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Injecter panne capteur et vérifier arrêt sûr simulé. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P108 — Prototype embarqué documenté
Niveau 4 · 25–40 h · Prédécesseur indicatif : P107.

**Notions :** Architecture HW/SW. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Schéma, nomenclature, tests, contraintes et revue de sécurité. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

## Robotique et automatique
Notions : cinématique, dynamique, PID, perception, planification, simulation.

### P109 — Simulateur de robot différentiel
Niveau 1 · 3–5 h · Prédécesseur indicatif : diagnostic.

**Notions :** Cinématique. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer trajectoires analytiques et simulées. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P110 — Suiveur de ligne simulé
Niveau 1 · 3–5 h · Prédécesseur indicatif : P109.

**Notions :** Capteurs et états. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester courbes et perte de ligne. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P111 — Contrôleur PID simulé
Niveau 1 · 3–5 h · Prédécesseur indicatif : P110.

**Notions :** Stabilité et réponse. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Mesurer dépassement et temps d'établissement. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P112 — Bras robotique virtuel
Niveau 2 · 6–10 h · Prédécesseur indicatif : P111.

**Notions :** Cinématique inverse. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vérifier pose cible et limites articulaires. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P113 — Estimateur de position
Niveau 2 · 6–10 h · Prédécesseur indicatif : P112.

**Notions :** Fusion de capteurs. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Mesurer erreur avec bruit synthétique. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P114 — Planificateur de navigation
Niveau 2 · 6–10 h · Prédécesseur indicatif : P113.

**Notions :** Cartes et obstacles. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Atteindre objectif sans collision en simulation. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P115 — Robot explorateur
Niveau 3 · 12–20 h · Prédécesseur indicatif : P114.

**Notions :** Exploration et couverture. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Mesurer couverture et énergie simulée. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P116 — Robot de tri virtuel
Niveau 3 · 12–20 h · Prédécesseur indicatif : P115.

**Notions :** Vision et manipulation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Mesurer taux de tri et cas d'échec. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P117 — Flotte de robots simulés
Niveau 3 · 12–20 h · Prédécesseur indicatif : P116.

**Notions :** Coordination et conflits. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vérifier absence de collision sur scénarios fixés. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P118 — Jumeau numérique de robot
Niveau 4 · 25–40 h · Prédécesseur indicatif : P117.

**Notions :** Modélisation et validation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer traces simulées à données de référence. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P119 — Robot mobile autonome virtuel
Niveau 4 · 25–40 h · Prédécesseur indicatif : P118.

**Notions :** Intégration ROS et sûreté. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester perte capteur, obstacles et arrêt d'urgence. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P120 — Étude de contrôleurs
Niveau 4 · 25–40 h · Prédécesseur indicatif : P119.

**Notions :** Recherche expérimentale. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer contrôleurs sur scénarios reproductibles et limites. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

## Infrastructure, DevOps et systèmes distribués
Notions : Git, CI/CD, conteneurs, observabilité, fiabilité, consensus.

### P121 — Pipeline CI local
Niveau 1 · 3–5 h · Prédécesseur indicatif : diagnostic.

**Notions :** Git et automatisation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Bloquer commit de test défaillant. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P122 — Service conteneurisé
Niveau 1 · 3–5 h · Prédécesseur indicatif : P121.

**Notions :** Images et configuration. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Reproduire démarrage sur environnement propre. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P123 — Stack de services locale
Niveau 1 · 3–5 h · Prédécesseur indicatif : P122.

**Notions :** Réseau et volumes. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Redémarrer sans perte de données. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P124 — Déploiement automatisé de test
Niveau 2 · 6–10 h · Prédécesseur indicatif : P123.

**Notions :** Artefacts et rollback. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Retour version stable après test échoué. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P125 — Supervision d'application
Niveau 2 · 6–10 h · Prédécesseur indicatif : P124.

**Notions :** Métriques, logs et traces. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Détecter dégradation injectée. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P126 — Répartiteur de charge local
Niveau 2 · 6–10 h · Prédécesseur indicatif : P125.

**Notions :** Health checks et équilibrage. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Retirer instance défaillante. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P127 — File de messages
Niveau 3 · 12–20 h · Prédécesseur indicatif : P126.

**Notions :** Livraison et idempotence. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Rejouer messages sans double effet. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P128 — Cache distribué pédagogique
Niveau 3 · 12–20 h · Prédécesseur indicatif : P127.

**Notions :** TTL et invalidation. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vérifier cohérence selon contrat. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P129 — Laboratoire Kubernetes local
Niveau 3 · 12–20 h · Prédécesseur indicatif : P128.

**Notions :** Orchestration et ressources. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Panne de pod et redémarrage mesuré. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P130 — Service avec objectifs SLO
Niveau 4 · 25–40 h · Prédécesseur indicatif : P129.

**Notions :** Budget d'erreur et latence. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Calculer SLO sur traces et alerter. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P131 — Simulateur de consensus
Niveau 4 · 25–40 h · Prédécesseur indicatif : P130.

**Notions :** Élections et partitions. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester scénarios de panne et invariants du modèle. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P132 — Plateforme résiliente de démonstration
Niveau 4 · 25–40 h · Prédécesseur indicatif : P131.

**Notions :** Architecture distribuée et coûts. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Test de charge, reprise, runbook et budget. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

## Graphisme, jeux et simulation
Notions : algèbre 3D, rendu, physique, IA de jeu, performance.

### P133 — Moteur de sprites 2D
Niveau 1 · 3–5 h · Prédécesseur indicatif : diagnostic.

**Notions :** Boucle de jeu et entrées. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Mouvement stable à différents FPS. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P134 — Simulation de particules
Niveau 1 · 3–5 h · Prédécesseur indicatif : P133.

**Notions :** Intégration et collisions. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester énergie et limites numériques. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P135 — Puzzle procédural
Niveau 1 · 3–5 h · Prédécesseur indicatif : P134.

**Notions :** Génération et solvabilité. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Vérifier niveaux résolubles. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P136 — Mini-jeu accessible
Niveau 2 · 6–10 h · Prédécesseur indicatif : P135.

**Notions :** UX et contrôles. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester clavier, manette et options visuelles. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P137 — Moteur de collisions 2D
Niveau 2 · 6–10 h · Prédécesseur indicatif : P136.

**Notions :** AABB et détection. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester contacts, chevauchements et tunneling. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P138 — IA de navigation
Niveau 2 · 6–10 h · Prédécesseur indicatif : P137.

**Notions :** Graphes et états. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Atteindre cibles sans traverser obstacles. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P139 — Rasteriseur logiciel
Niveau 3 · 12–20 h · Prédécesseur indicatif : P138.

**Notions :** Projection et profondeur. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer images de scènes de référence. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P140 — Shader de matériaux
Niveau 3 · 12–20 h · Prédécesseur indicatif : P139.

**Notions :** Lumière et textures. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Comparer résultats et coût GPU. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P141 — Simulation physique à pas fixe
Niveau 3 · 12–20 h · Prédécesseur indicatif : P140.

**Notions :** Intégrateurs et stabilité. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Mesurer divergence selon pas et FPS. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P142 — Jeu multijoueur de test
Niveau 4 · 25–40 h · Prédécesseur indicatif : P141.

**Notions :** Synchronisation et prédiction. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Tester latence et pertes simulées. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P143 — Moteur de scènes miniature
Niveau 4 · 25–40 h · Prédécesseur indicatif : P142.

**Notions :** ECS et ressources. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Profilage sur nombre d'entités croissant. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.

### P144 — Jeu original complet
Niveau 4 · 25–40 h · Prédécesseur indicatif : P143.

**Notions :** Conception, optimisation et QA. **Livrable :** prototype ou simulation documenté, tests et justification. **Validation spécifique :** Version jouable, tests, profils de performance et postmortem. **Challenge de transfert :** le mentor choisit une contrainte inédite après réalisation, puis demande une adaptation autonome et un test de non-régression.
