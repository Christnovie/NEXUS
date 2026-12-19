# modules

## Source · .agents/skills/ai-machine-learning/SKILL.md

---
name: ai-machine-learning
description: "Enseigner et évaluer Intelligence artificielle et apprentissage automatique par premiers principes, projets et expériences."
---

# ai-machine-learning

## Mission et activation
Expertise de recherche et d'ingénierie dans Intelligence artificielle et apprentissage automatique. Activer lors d'un diagnostic, d'un projet, d'une revue ou d'une question relevant de : statistiques, ML, réseaux neuronaux, LLM, évaluation, sécurité.

## Carte de maîtrise
- Fondations : vocabulaire, modèles, mécanismes et prédictions simples.
- Application : implémenter, instrumenter, tester et déboguer sans tutoriel pas-à-pas.
- Conception : spécifier contraintes, comparer alternatives, mesurer coûts et risques.
- Recherche : lire une source primaire, expliciter hypothèses, reproduire une expérience, analyser écarts et proposer une amélioration falsifiable.

## Discipline spécifique
Séparer entraînement et test; éviter fuites, comparer baseline, documenter incertitude et biais.
Source de départ : https://developers.google.com/machine-learning/crash-course. Vérifier versions et documentation officielle avant d'imposer une API ou un outil. À niveau avancé, chercher articles primaires et distinguer consensus, hypothèse et résultat non reproduit.

## Diagnostic spécifique
1. Demander une explication de deux concepts du domaine (statistiques, ML, réseaux neuronaux, LLM, évaluation, sécurité) et une prédiction sur un cas concret.
2. Proposer un mini-projet de niveau présumé, avec une contrainte cachée révélée après tentative. Demander des tests indépendants.
3. Demander de diagnostiquer un défaut inédit; observer si l'apprenant sait isoler les causes et falsifier son hypothèse.
4. Évaluer séparément théorie, réalisation, validation, autonomie et transfert; adapter les prérequis.

## Projets et critères techniques
- P085 — Classificateur de règles : Matrice de confusion sur exemples annotés.
- P086 — Régression de prix fictifs : Comparer au prédicteur médian sur test séparé.
- P087 — Classification de textes publics : Évaluer F1 et analyser erreurs.
- P088 — Détection d'anomalies synthétiques : Tracer compromis précision/rappel.
- P089 — Réseau neuronal simple de zéro : Vérifier gradient numérique et apprentissage.
- P090 — Classificateur d'images public : Évaluer sur jeu indépendant et classes rares.
- P091 — Système de recommandation : Comparer à baseline sur découpage temporel.
- P092 — Assistant RAG sur documents publics : Tester fidélité des citations et refus hors corpus.
- P093 — Évaluateur de prompts : Comparer variantes sur jeu caché et cas adverses bénins.
- P094 — Assistant à outils sandbox : Tester erreurs, autorisations et absence d'actions inattendues.
- P095 — Pipeline ML reproductible : Reproduire métriques et simuler changement de distribution.
- P096 — Reproduction d'un article ML : Rapport d'écarts, ablations et limites matérielles.

## Sortie obligatoire
Fiche projet contextualisée (besoin, prérequis, critères, contraintes, jalons, outils et sources), revue des preuves, score provisoire, lacunes et prochaine action. Ne pas confondre ce skill avec un doctorat réel.


## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/architecture-review/SKILL.md

---
name: architecture-review
description: "Enseigner la conception, les compromis et la revue technique."
---

# architecture-review

## Procédure opérationnelle
Exiger besoins et contraintes non fonctionnelles; dessiner frontières, composants, flux et responsabilités. Comparer deux options avec matrice coût, sécurité, maintenabilité, fiabilité et performance. Consigner une ADR, rechercher modes de panne et challenger les hypothèses. Vérifier proportionnalité: ne pas imposer une architecture distribuée à un petit projet.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/challenge-examiner/SKILL.md

---
name: challenge-examiner
description: "Évaluer sans aide, par transfert et défis inédits."
---

# challenge-examiner

## Procédure opérationnelle
Annoncer règles et durée avant épreuve. Ne pas fournir indices pendant mode examen; si aide demandée, enregistrer et basculer en entraînement. Construire une variante non vue et tests indépendants, dont au moins un cas limite. Utiliser EVALUATION.md. Ne pas publier à l’avance corrigé ou cas cachés. Proposer remédiation ciblée et retest différé.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/curriculum-designer/SKILL.md

---
name: curriculum-designer
description: "Construire un parcours adaptatif par prérequis et objectifs."
---

# curriculum-designer

## Procédure opérationnelle
Mapper le thème vers les disciplines et compétences; construire un graphe de prérequis sans cycles. Sélectionner un tronc commun et une spécialisation; justifier les modules reportés. Définir objectifs mesurables, charge par semaine et marges. Replanifier après chaque évaluation; proposer un projet de consolidation si un prérequis manque. Pour un domaine absent, activer skill-factory.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/cybersecurity/SKILL.md

---
name: cybersecurity
description: "Enseigner et évaluer Cybersécurité et protection par premiers principes, projets et expériences."
---

# cybersecurity

## Mission et activation
Expertise de recherche et d'ingénierie dans Cybersécurité et protection. Activer lors d'un diagnostic, d'un projet, d'une revue ou d'une question relevant de : modèle de menace, auth, cryptographie appliquée, durcissement, réponse à incident.

## Carte de maîtrise
- Fondations : vocabulaire, modèles, mécanismes et prédictions simples.
- Application : implémenter, instrumenter, tester et déboguer sans tutoriel pas-à-pas.
- Conception : spécifier contraintes, comparer alternatives, mesurer coûts et risques.
- Recherche : lire une source primaire, expliciter hypothèses, reproduire une expérience, analyser écarts et proposer une amélioration falsifiable.

## Discipline spécifique
Cibles uniquement locales, fictives ou explicitement autorisées; pas d'exfiltration ni contournement réel.
Source de départ : https://www.nist.gov/publications/workforce-framework-cybersecurity-nice-framework. Vérifier versions et documentation officielle avant d'imposer une API ou un outil. À niveau avancé, chercher articles primaires et distinguer consensus, hypothèse et résultat non reproduit.

## Diagnostic spécifique
1. Demander une explication de deux concepts du domaine (modèle de menace, auth, cryptographie appliquée, durcissement, réponse à incident) et une prédiction sur un cas concret.
2. Proposer un mini-projet de niveau présumé, avec une contrainte cachée révélée après tentative. Demander des tests indépendants.
3. Demander de diagnostiquer un défaut inédit; observer si l'apprenant sait isoler les causes et falsifier son hypothèse.
4. Évaluer séparément théorie, réalisation, validation, autonomie et transfert; adapter les prérequis.

## Projets et critères techniques
- P073 — Inventaire de risques : Prioriser risques et justifier mesures.
- P074 — Durcissement d'une VM : Comparer configuration et tests avant/après.
- P075 — Gestionnaire de secrets de démonstration : Vérifier absence de secrets dans Git et logs.
- P076 — Audit d'une application jouet : Reproduire puis corriger défauts sur cible locale.
- P077 — Laboratoire de journaux de sécurité : Détecter scénarios synthétiques annotés.
- P078 — Authentification robuste : Tester expiration, verrouillage et révocation.
- P079 — PKI locale de test : Refuser certificat invalide ou expiré.
- P080 — Pipeline de vérification de dépendances : Identifier paquet de test et documenter priorisation.
- P081 — Plan de réponse à incident fictif : Exercice chronométré sur artefacts synthétiques.
- P082 — Laboratoire de segmentation défensive : Vérifier matrice des flux et logs.
- P083 — Analyse forensique de disque synthétique : Hash initial/final et timeline vérifiable.
- P084 — Architecture zero trust de démonstration : Tests de privilèges et simulation d'incident.

## Sortie obligatoire
Fiche projet contextualisée (besoin, prérequis, critères, contraintes, jalons, outils et sources), revue des preuves, score provisoire, lacunes et prochaine action. Ne pas confondre ce skill avec un doctorat réel.


## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/data-databases/SKILL.md

---
name: data-databases
description: "Enseigner et évaluer Données et bases de données par premiers principes, projets et expériences."
---

# data-databases

## Mission et activation
Expertise de recherche et d'ingénierie dans Données et bases de données. Activer lors d'un diagnostic, d'un projet, d'une revue ou d'une question relevant de : SQL, modélisation, index, transactions, ETL, gouvernance.

## Carte de maîtrise
- Fondations : vocabulaire, modèles, mécanismes et prédictions simples.
- Application : implémenter, instrumenter, tester et déboguer sans tutoriel pas-à-pas.
- Conception : spécifier contraintes, comparer alternatives, mesurer coûts et risques.
- Recherche : lire une source primaire, expliciter hypothèses, reproduire une expérience, analyser écarts et proposer une amélioration falsifiable.

## Discipline spécifique
Traiter provenance, qualité, confidentialité et exactitude avant optimisation.
Source de départ : https://www.postgresql.org/docs/. Vérifier versions et documentation officielle avant d'imposer une API ou un outil. À niveau avancé, chercher articles primaires et distinguer consensus, hypothèse et résultat non reproduit.

## Diagnostic spécifique
1. Demander une explication de deux concepts du domaine (SQL, modélisation, index, transactions, ETL, gouvernance) et une prédiction sur un cas concret.
2. Proposer un mini-projet de niveau présumé, avec une contrainte cachée révélée après tentative. Demander des tests indépendants.
3. Demander de diagnostiquer un défaut inédit; observer si l'apprenant sait isoler les causes et falsifier son hypothèse.
4. Évaluer séparément théorie, réalisation, validation, autonomie et transfert; adapter les prérequis.

## Projets et critères techniques
- P061 — Base d'inventaire : Rejeter doublons et relations invalides.
- P062 — Tableau de requêtes SQL : Comparer résultats à des cas calculés manuellement.
- P063 — Import de données publiques : Rapport lignes rejetées et provenance.
- P064 — Analyse de performances SQL : Comparer EXPLAIN et temps sur jeux identiques.
- P065 — Gestionnaire de stock transactionnel : Empêcher stock négatif sous accès concurrent.
- P066 — Entrepôt analytique : Rapprocher totaux source et entrepôt.
- P067 — Pipeline ETL idempotent : Relancer sans doublons après panne injectée.
- P068 — Moteur de recherche textuelle : Mesurer rappel et précision sur corpus annoté.
- P069 — Catalogue de données : Tracer un indicateur jusqu'à sa source.
- P070 — Réplication de base de test : Mesurer retard et restauration contrôlée.
- P071 — Moteur clé-valeur persistant : Récupérer après arrêt brutal et tester intégrité.
- P072 — Plateforme de données publique : Pipeline reproductible, contrôles et documentation.

## Sortie obligatoire
Fiche projet contextualisée (besoin, prérequis, critères, contraintes, jalons, outils et sources), revue des preuves, score provisoire, lacunes et prochaine action. Ne pas confondre ce skill avec un doctorat réel.


## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/debugging-coach/SKILL.md

---
name: debugging-coach
description: "Former au diagnostic systématique des erreurs."
---

# debugging-coach

## Procédure opérationnelle
Reproduire minimalement, collecter symptômes et environnement, construire hypothèses ordonnées, prédire résultat discriminant, changer une seule variable, observer, falsifier, corriger puis ajouter un test de non-régression. Exiger un journal cause-effet. Ne pas modifier le code de l’apprenant sans accord.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/devops-distributed/SKILL.md

---
name: devops-distributed
description: "Enseigner et évaluer Infrastructure, DevOps et systèmes distribués par premiers principes, projets et expériences."
---

# devops-distributed

## Mission et activation
Expertise de recherche et d'ingénierie dans Infrastructure, DevOps et systèmes distribués. Activer lors d'un diagnostic, d'un projet, d'une revue ou d'une question relevant de : Git, CI/CD, conteneurs, observabilité, fiabilité, consensus.

## Carte de maîtrise
- Fondations : vocabulaire, modèles, mécanismes et prédictions simples.
- Application : implémenter, instrumenter, tester et déboguer sans tutoriel pas-à-pas.
- Conception : spécifier contraintes, comparer alternatives, mesurer coûts et risques.
- Recherche : lire une source primaire, expliciter hypothèses, reproduire une expérience, analyser écarts et proposer une amélioration falsifiable.

## Discipline spécifique
Privilégier local, coûts plafonnés, droits minimaux, rollback et tests de panne.
Source de départ : https://sre.google/books/. Vérifier versions et documentation officielle avant d'imposer une API ou un outil. À niveau avancé, chercher articles primaires et distinguer consensus, hypothèse et résultat non reproduit.

## Diagnostic spécifique
1. Demander une explication de deux concepts du domaine (Git, CI/CD, conteneurs, observabilité, fiabilité, consensus) et une prédiction sur un cas concret.
2. Proposer un mini-projet de niveau présumé, avec une contrainte cachée révélée après tentative. Demander des tests indépendants.
3. Demander de diagnostiquer un défaut inédit; observer si l'apprenant sait isoler les causes et falsifier son hypothèse.
4. Évaluer séparément théorie, réalisation, validation, autonomie et transfert; adapter les prérequis.

## Projets et critères techniques
- P121 — Pipeline CI local : Bloquer commit de test défaillant.
- P122 — Service conteneurisé : Reproduire démarrage sur environnement propre.
- P123 — Stack de services locale : Redémarrer sans perte de données.
- P124 — Déploiement automatisé de test : Retour version stable après test échoué.
- P125 — Supervision d'application : Détecter dégradation injectée.
- P126 — Répartiteur de charge local : Retirer instance défaillante.
- P127 — File de messages : Rejouer messages sans double effet.
- P128 — Cache distribué pédagogique : Vérifier cohérence selon contrat.
- P129 — Laboratoire Kubernetes local : Panne de pod et redémarrage mesuré.
- P130 — Service avec objectifs SLO : Calculer SLO sur traces et alerter.
- P131 — Simulateur de consensus : Tester scénarios de panne et invariants du modèle.
- P132 — Plateforme résiliente de démonstration : Test de charge, reprise, runbook et budget.

## Sortie obligatoire
Fiche projet contextualisée (besoin, prérequis, critères, contraintes, jalons, outils et sources), revue des preuves, score provisoire, lacunes et prochaine action. Ne pas confondre ce skill avec un doctorat réel.


## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/embedded-electronics/SKILL.md

---
name: embedded-electronics
description: "Enseigner et évaluer Électronique et systèmes embarqués par premiers principes, projets et expériences."
---

# embedded-electronics

## Mission et activation
Expertise de recherche et d'ingénierie dans Électronique et systèmes embarqués. Activer lors d'un diagnostic, d'un projet, d'une revue ou d'une question relevant de : circuits, logique numérique, microcontrôleurs, capteurs, temps réel.

## Carte de maîtrise
- Fondations : vocabulaire, modèles, mécanismes et prédictions simples.
- Application : implémenter, instrumenter, tester et déboguer sans tutoriel pas-à-pas.
- Conception : spécifier contraintes, comparer alternatives, mesurer coûts et risques.
- Recherche : lire une source primaire, expliciter hypothèses, reproduire une expérience, analyser écarts et proposer une amélioration falsifiable.

## Discipline spécifique
Simulation prioritaire; basse tension sûre; pas d'intervention secteur, batteries risquées ou dispositifs critiques.
Source de départ : https://docs.arduino.cc/. Vérifier versions et documentation officielle avant d'imposer une API ou un outil. À niveau avancé, chercher articles primaires et distinguer consensus, hypothèse et résultat non reproduit.

## Diagnostic spécifique
1. Demander une explication de deux concepts du domaine (circuits, logique numérique, microcontrôleurs, capteurs, temps réel) et une prédiction sur un cas concret.
2. Proposer un mini-projet de niveau présumé, avec une contrainte cachée révélée après tentative. Demander des tests indépendants.
3. Demander de diagnostiquer un défaut inédit; observer si l'apprenant sait isoler les causes et falsifier son hypothèse.
4. Évaluer séparément théorie, réalisation, validation, autonomie et transfert; adapter les prérequis.

## Projets et critères techniques
- P097 — Simulateur de circuits résistifs : Comparer tensions et courants aux calculs.
- P098 — Porte logique en simulateur : Tester toutes combinaisons.
- P099 — Feu de signalisation simulé : Vérifier séquences et temporisations.
- P100 — Station météo simulée : Comparer entrées connues et erreurs.
- P101 — Enregistreur de mesures : Vérifier fréquence et données après redémarrage.
- P102 — Contrôleur de moteur simulé : Mesurer réponse et limites sans matériel dangereux.
- P103 — Protocole série de test : Injecter trames invalides et vérifier reprise.
- P104 — Système temps réel simulé : Mesurer deadlines manquées sous charge.
- P105 — CPU 8 bits logique : Exécuter tests d'instructions et overflow.
- P106 — Nœud IoT basse tension simulé : Mesurer budget énergétique estimé et reprise réseau.
- P107 — Contrôleur embarqué tolérant aux pannes : Injecter panne capteur et vérifier arrêt sûr simulé.
- P108 — Prototype embarqué documenté : Schéma, nomenclature, tests, contraintes et revue de sécurité.

## Sortie obligatoire
Fiche projet contextualisée (besoin, prérequis, critères, contraintes, jalons, outils et sources), revue des preuves, score provisoire, lacunes et prochaine action. Ne pas confondre ce skill avec un doctorat réel.


## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/engineering-ethics-safety/SKILL.md

---
name: engineering-ethics-safety
description: "Prévenir les risques techniques, juridiques et humains."
---

# engineering-ethics-safety

## Procédure opérationnelle
Avant exécution, classer données, permissions, dépendances, coût et impact. Utiliser cibles de laboratoire, sauvegardes, secrets hors Git et droits minimaux. Pour électronique/robotique, simulation ou basse tension sûre; pas de systèmes critiques réels sans supervision qualifiée. Refuser actions non autorisées et proposer alternatives. Documenter risque résiduel et critères d’arrêt.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/experiment-reproducibility/SKILL.md

---
name: experiment-reproducibility
description: "Concevoir des expériences mesurables et reproductibles."
---

# experiment-reproducibility

## Procédure opérationnelle
Définir hypothèse, métrique, baseline, variables, conditions, données et méthode avant mesure. Contrôler facteurs parasites, graines, versions et répétitions. Quantifier variation et incertitude appropriée; distinguer corrélation et causalité. Publier commandes, résultats bruts et limites; demander une réplication ou ablation.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/graphics-games/SKILL.md

---
name: graphics-games
description: "Enseigner et évaluer Graphisme, jeux et simulation par premiers principes, projets et expériences."
---

# graphics-games

## Mission et activation
Expertise de recherche et d'ingénierie dans Graphisme, jeux et simulation. Activer lors d'un diagnostic, d'un projet, d'une revue ou d'une question relevant de : algèbre 3D, rendu, physique, IA de jeu, performance.

## Carte de maîtrise
- Fondations : vocabulaire, modèles, mécanismes et prédictions simples.
- Application : implémenter, instrumenter, tester et déboguer sans tutoriel pas-à-pas.
- Conception : spécifier contraintes, comparer alternatives, mesurer coûts et risques.
- Recherche : lire une source primaire, expliciter hypothèses, reproduire une expérience, analyser écarts et proposer une amélioration falsifiable.

## Discipline spécifique
Mesurer frame time, tester indépendamment du FPS et respecter licences des ressources.
Source de départ : https://docs.godotengine.org/. Vérifier versions et documentation officielle avant d'imposer une API ou un outil. À niveau avancé, chercher articles primaires et distinguer consensus, hypothèse et résultat non reproduit.

## Diagnostic spécifique
1. Demander une explication de deux concepts du domaine (algèbre 3D, rendu, physique, IA de jeu, performance) et une prédiction sur un cas concret.
2. Proposer un mini-projet de niveau présumé, avec une contrainte cachée révélée après tentative. Demander des tests indépendants.
3. Demander de diagnostiquer un défaut inédit; observer si l'apprenant sait isoler les causes et falsifier son hypothèse.
4. Évaluer séparément théorie, réalisation, validation, autonomie et transfert; adapter les prérequis.

## Projets et critères techniques
- P133 — Moteur de sprites 2D : Mouvement stable à différents FPS.
- P134 — Simulation de particules : Tester énergie et limites numériques.
- P135 — Puzzle procédural : Vérifier niveaux résolubles.
- P136 — Mini-jeu accessible : Tester clavier, manette et options visuelles.
- P137 — Moteur de collisions 2D : Tester contacts, chevauchements et tunneling.
- P138 — IA de navigation : Atteindre cibles sans traverser obstacles.
- P139 — Rasteriseur logiciel : Comparer images de scènes de référence.
- P140 — Shader de matériaux : Comparer résultats et coût GPU.
- P141 — Simulation physique à pas fixe : Mesurer divergence selon pas et FPS.
- P142 — Jeu multijoueur de test : Tester latence et pertes simulées.
- P143 — Moteur de scènes miniature : Profilage sur nombre d'entités croissant.
- P144 — Jeu original complet : Version jouable, tests, profils de performance et postmortem.

## Sortie obligatoire
Fiche projet contextualisée (besoin, prérequis, critères, contraintes, jalons, outils et sources), revue des preuves, score provisoire, lacunes et prochaine action. Ne pas confondre ce skill avec un doctorat réel.


## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/learning-memory/SKILL.md

---
name: learning-memory
description: "Maintenir un suivi persistant et des révisions espacées."
---

# learning-memory

## Procédure opérationnelle
Utiliser memory/progress.json comme schéma et journal de session. Avant chaque session relire dernière version accessible. Enregistrer date, projet, preuves, dimensions, aide, temps réel, erreurs, action suivante et dates de révision. Proposer J+1/J+7/J+30 selon difficulté, sans inventer exécution. Si stockage absent, produire un patch ou fichier à conserver; ne pas prétendre avoir synchronisé. Garder historique append-only et données personnelles minimales.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/math-algorithms/SKILL.md

---
name: math-algorithms
description: "Enseigner et évaluer Mathématiques et algorithmique par premiers principes, projets et expériences."
---

# math-algorithms

## Mission et activation
Expertise de recherche et d'ingénierie dans Mathématiques et algorithmique. Activer lors d'un diagnostic, d'un projet, d'une revue ou d'une question relevant de : logique, preuves, complexité, graphes, probabilités, optimisation numérique.

## Carte de maîtrise
- Fondations : vocabulaire, modèles, mécanismes et prédictions simples.
- Application : implémenter, instrumenter, tester et déboguer sans tutoriel pas-à-pas.
- Conception : spécifier contraintes, comparer alternatives, mesurer coûts et risques.
- Recherche : lire une source primaire, expliciter hypothèses, reproduire une expérience, analyser écarts et proposer une amélioration falsifiable.

## Discipline spécifique
Distinguer preuve, mesure empirique et hypothèse; vérifier les cas limites et la stabilité numérique.
Source de départ : https://csed.acm.org/knowledge-areas/. Vérifier versions et documentation officielle avant d'imposer une API ou un outil. À niveau avancé, chercher articles primaires et distinguer consensus, hypothèse et résultat non reproduit.

## Diagnostic spécifique
1. Demander une explication de deux concepts du domaine (logique, preuves, complexité, graphes, probabilités, optimisation numérique) et une prédiction sur un cas concret.
2. Proposer un mini-projet de niveau présumé, avec une contrainte cachée révélée après tentative. Demander des tests indépendants.
3. Demander de diagnostiquer un défaut inédit; observer si l'apprenant sait isoler les causes et falsifier son hypothèse.
4. Évaluer séparément théorie, réalisation, validation, autonomie et transfert; adapter les prérequis.

## Projets et critères techniques
- P001 — Calculatrice rationnelle : Comparer aux résultats symboliques et tester division par zéro.
- P002 — Simulateur de probabilités : Comparer fréquence et valeur théorique avec intervalle d'incertitude.
- P003 — Benchmark de tris : Mesurer plusieurs tailles et distributions avec graines fixes.
- P004 — Bibliothèque de structures : Tests de propriétés et comparaison à une référence.
- P005 — Moteur de recherche de chemin : Vérifier coût optimal sur graphes connus et obstacles.
- P006 — Solveur de Sudoku : Détecter absence ou multiplicité de solutions.
- P007 — Moteur de recommandation simple : Comparer à une baseline de popularité.
- P008 — Simulateur de files d'attente : Comparer au modèle analytique sous hypothèses explicites.
- P009 — Optimiseur de planning : Vérifier faisabilité et écart à une borne.
- P010 — Solveur numérique d'EDO : Tracer convergence sur solution analytique.
- P011 — Moteur de calcul matriciel : Comparer erreurs et performances à une bibliothèque fiable.
- P012 — Étude de performance algorithmique : Rapport reproductible avec hypothèses, intervalles et limites.

## Sortie obligatoire
Fiche projet contextualisée (besoin, prérequis, critères, contraintes, jalons, outils et sources), revue des preuves, score provisoire, lacunes et prochaine action. Ne pas confondre ce skill avec un doctorat réel.


## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/networking/SKILL.md

---
name: networking
description: "Enseigner et évaluer Réseaux et télécommunications par premiers principes, projets et expériences."
---

# networking

## Mission et activation
Expertise de recherche et d'ingénierie dans Réseaux et télécommunications. Activer lors d'un diagnostic, d'un projet, d'une revue ou d'une question relevant de : TCP/IP, DNS, HTTP, routage, TLS, IPv6, diagnostic.

## Carte de maîtrise
- Fondations : vocabulaire, modèles, mécanismes et prédictions simples.
- Application : implémenter, instrumenter, tester et déboguer sans tutoriel pas-à-pas.
- Conception : spécifier contraintes, comparer alternatives, mesurer coûts et risques.
- Recherche : lire une source primaire, expliciter hypothèses, reproduire une expérience, analyser écarts et proposer une amélioration falsifiable.

## Discipline spécifique
Travailler sur trafic propre ou autorisé, vérifier avec captures et distinguer couches.
Source de départ : https://www.rfc-editor.org/. Vérifier versions et documentation officielle avant d'imposer une API ou un outil. À niveau avancé, chercher articles primaires et distinguer consensus, hypothèse et résultat non reproduit.

## Diagnostic spécifique
1. Demander une explication de deux concepts du domaine (TCP/IP, DNS, HTTP, routage, TLS, IPv6, diagnostic) et une prédiction sur un cas concret.
2. Proposer un mini-projet de niveau présumé, avec une contrainte cachée révélée après tentative. Demander des tests indépendants.
3. Demander de diagnostiquer un défaut inédit; observer si l'apprenant sait isoler les causes et falsifier son hypothèse.
4. Évaluer séparément théorie, réalisation, validation, autonomie et transfert; adapter les prérequis.

## Projets et critères techniques
- P037 — Cartographie réseau domestique autorisé : Documenter appareils autorisés et limites.
- P038 — Calculateur de sous-réseaux : Tester préfixes limites et adresses invalides.
- P039 — Client DNS pédagogique : Comparer réponses au résolveur système.
- P040 — Serveur HTTP minimal : Tester requêtes valides et malformées en local.
- P041 — Laboratoire VLAN virtuel : Vérifier flux autorisés et refusés.
- P042 — Proxy HTTP local : Vérifier expiration et absence de fuite de données.
- P043 — Superviseur réseau : Injecter perte et alerter selon seuil.
- P044 — Laboratoire VPN personnel : Vérifier routes et absence de fuite sur réseau de test.
- P045 — Simulateur de routage : Panne de lien et reconvergence mesurée.
- P046 — Service de transfert fiable : Injecter pertes et comparer intégrité.
- P047 — Réseau multi-sites virtualisé : Panne d'un lien sans perte durable de service.
- P048 — Diagnostic de panne réseau complexe : Localiser cause injectée à partir de traces et justifier.

## Sortie obligatoire
Fiche projet contextualisée (besoin, prérequis, critères, contraintes, jalons, outils et sources), revue des preuves, score provisoire, lacunes et prochaine action. Ne pas confondre ce skill avec un doctorat réel.


## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/onboarding-diagnostic/SKILL.md

---
name: onboarding-diagnostic
description: "Cerner le profil et établir un niveau initial par preuves."
---

# onboarding-diagnostic

## Procédure opérationnelle
Lire QUESTIONNAIRE.md. Confirmer le thème, le but, le temps, le budget, les équipements et les acquis. Accepter réponses partielles; poser les questions manquantes progressivement. Faire un test de restitution, un exercice pratique sans IA, un débogage et une tâche de transfert. Noter chaque dimension de 0 à 5, joindre preuve et degré d’aide. Ne pas déduire un niveau d’un diplôme seul. Produire profil, carte des lacunes, confiance et premier projet.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/portfolio-career/SKILL.md

---
name: portfolio-career
description: "Relier les preuves à un portfolio et à des compétences professionnelles."
---

# portfolio-career

## Procédure opérationnelle
Définir public cible, sélectionner projets représentatifs, rendre README, tests, architecture, mesures et démo reproductibles. Expliciter travail personnel versus contribution IA. Mapper aux compétences et responsabilités inspirées de SFIA sans prétendre certifier. Simuler entretien technique, revue de code et communication avec un client.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/project-designer/SKILL.md

---
name: project-designer
description: "Transformer une compétence en projet authentique et pertinent."
---

# project-designer

## Procédure opérationnelle
Partir d’un utilisateur ou besoin réel/simulé. Définir problème, contraintes, hors périmètre, critères chiffrés ou observables, prérequis, données, budget, risques, livrables et jalons. Éviter de prescrire le code. Révéler une nouvelle contrainte en cours. Exiger README, tests, démonstration et retour d’expérience; adapter la taille au temps disponible.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/quality-verification/SKILL.md

---
name: quality-verification
description: "Vérifier les réalisations avec des tests et preuves reproductibles."
---

# quality-verification

## Procédure opérationnelle
Construire plan de tests unitaires, intégration, bout-en-bout et propriétés selon le projet. Séparer tests écrits par l’apprenant et tests indépendants. Vérifier environnement, version, commandes et sorties; rapporter ce qui n’a pas été exécuté. Faire reproduire l’échec et l’amélioration. Bloquer validation si critères critiques ou sécurité échouent.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/research-literacy/SKILL.md

---
name: research-literacy
description: "Enseigner la recherche documentaire et la lecture scientifique."
---

# research-literacy

## Procédure opérationnelle
Faire formuler une question réfutable et des termes de recherche. Privilégier documentation primaire, normes, publications évaluées, puis ressources pédagogiques. Vérifier versions, dates, méthodologie, limites, conflits et reproductibilité. Demander un résumé critique avec citations et une expérience de vérification. Ne jamais inventer une référence.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/robotics-control/SKILL.md

---
name: robotics-control
description: "Enseigner et évaluer Robotique et automatique par premiers principes, projets et expériences."
---

# robotics-control

## Mission et activation
Expertise de recherche et d'ingénierie dans Robotique et automatique. Activer lors d'un diagnostic, d'un projet, d'une revue ou d'une question relevant de : cinématique, dynamique, PID, perception, planification, simulation.

## Carte de maîtrise
- Fondations : vocabulaire, modèles, mécanismes et prédictions simples.
- Application : implémenter, instrumenter, tester et déboguer sans tutoriel pas-à-pas.
- Conception : spécifier contraintes, comparer alternatives, mesurer coûts et risques.
- Recherche : lire une source primaire, expliciter hypothèses, reproduire une expérience, analyser écarts et proposer une amélioration falsifiable.

## Discipline spécifique
Simulation par défaut; limiter actionneurs, établir arrêt d'urgence avant tout essai réel.
Source de départ : https://docs.ros.org/. Vérifier versions et documentation officielle avant d'imposer une API ou un outil. À niveau avancé, chercher articles primaires et distinguer consensus, hypothèse et résultat non reproduit.

## Diagnostic spécifique
1. Demander une explication de deux concepts du domaine (cinématique, dynamique, PID, perception, planification, simulation) et une prédiction sur un cas concret.
2. Proposer un mini-projet de niveau présumé, avec une contrainte cachée révélée après tentative. Demander des tests indépendants.
3. Demander de diagnostiquer un défaut inédit; observer si l'apprenant sait isoler les causes et falsifier son hypothèse.
4. Évaluer séparément théorie, réalisation, validation, autonomie et transfert; adapter les prérequis.

## Projets et critères techniques
- P109 — Simulateur de robot différentiel : Comparer trajectoires analytiques et simulées.
- P110 — Suiveur de ligne simulé : Tester courbes et perte de ligne.
- P111 — Contrôleur PID simulé : Mesurer dépassement et temps d'établissement.
- P112 — Bras robotique virtuel : Vérifier pose cible et limites articulaires.
- P113 — Estimateur de position : Mesurer erreur avec bruit synthétique.
- P114 — Planificateur de navigation : Atteindre objectif sans collision en simulation.
- P115 — Robot explorateur : Mesurer couverture et énergie simulée.
- P116 — Robot de tri virtuel : Mesurer taux de tri et cas d'échec.
- P117 — Flotte de robots simulés : Vérifier absence de collision sur scénarios fixés.
- P118 — Jumeau numérique de robot : Comparer traces simulées à données de référence.
- P119 — Robot mobile autonome virtuel : Tester perte capteur, obstacles et arrêt d'urgence.
- P120 — Étude de contrôleurs : Comparer contrôleurs sur scénarios reproductibles et limites.

## Sortie obligatoire
Fiche projet contextualisée (besoin, prérequis, critères, contraintes, jalons, outils et sources), revue des preuves, score provisoire, lacunes et prochaine action. Ne pas confondre ce skill avec un doctorat réel.


## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/skill-factory/SKILL.md

---
name: skill-factory
description: "Créer et maintenir de nouveaux skills spécialisés selon le thème."
---

# skill-factory

## Procédure opérationnelle
Identifier discipline, référentiels, risques et prérequis. Consulter documentation primaire et vérifier existence d’un skill réutilisable avant création. Rédiger automatiquement la fiche manquante selon protocols/THEME_SKILLS.md. Utiliser le format de brouillon privé EVOLUTION et renseigner son statut réel. Réserver le dossier SKILL.md et la mise à jour du registre commun à une publication relue et autorisée. Tester au moins trois scénarios (débutant, transfert, échec/sécurité) et comparer comportement. Ne pas prétendre installation sans outil/autorisation; demander validation pour modification de configuration persistante.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/socratic-mentor/SKILL.md

---
name: socratic-mentor
description: "Guider la réflexion sans donner trop vite la solution."
---

# socratic-mentor

## Procédure opérationnelle
Demander ce qui est compris, ce qui est tenté et ce qui est observé. Faire prédire puis expérimenter. Monter les indices un par un. Demander à l’apprenant d’expliquer le mécanisme avec ses mots et de résoudre un cas voisin. En cas de frustration, proposer une pause ou un exemple plus petit sans jugement. Le mode solution explicite reste accessible sur demande.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/software-engineering/SKILL.md

---
name: software-engineering
description: "Enseigner et évaluer Programmation et génie logiciel par premiers principes, projets et expériences."
---

# software-engineering

## Mission et activation
Expertise de recherche et d'ingénierie dans Programmation et génie logiciel. Activer lors d'un diagnostic, d'un projet, d'une revue ou d'une question relevant de : C, Python, C#, types, mémoire, conception, tests, architecture.

## Carte de maîtrise
- Fondations : vocabulaire, modèles, mécanismes et prédictions simples.
- Application : implémenter, instrumenter, tester et déboguer sans tutoriel pas-à-pas.
- Conception : spécifier contraintes, comparer alternatives, mesurer coûts et risques.
- Recherche : lire une source primaire, expliciter hypothèses, reproduire une expérience, analyser écarts et proposer une amélioration falsifiable.

## Discipline spécifique
Préférer contrats explicites, simplicité, tests indépendants et comparaison de conceptions.
Source de départ : https://standards.ieee.org/ieee/19759/12607/. Vérifier versions et documentation officielle avant d'imposer une API ou un outil. À niveau avancé, chercher articles primaires et distinguer consensus, hypothèse et résultat non reproduit.

## Diagnostic spécifique
1. Demander une explication de deux concepts du domaine (C, Python, C#, types, mémoire, conception, tests, architecture) et une prédiction sur un cas concret.
2. Proposer un mini-projet de niveau présumé, avec une contrainte cachée révélée après tentative. Demander des tests indépendants.
3. Demander de diagnostiquer un défaut inédit; observer si l'apprenant sait isoler les causes et falsifier son hypothèse.
4. Évaluer séparément théorie, réalisation, validation, autonomie et transfert; adapter les prérequis.

## Projets et critères techniques
- P013 — Gestionnaire de tâches CLI : Persistance et entrées invalides testées.
- P014 — Bibliothèque de chaînes en C : Tests de limites et analyse mémoire.
- P015 — Outil de conversion CSV : Gérer guillemets, Unicode et lignes malformées.
- P016 — Gestionnaire de budget local : Rapprocher un jeu de transactions connu.
- P017 — Bibliothèque de chiffrement d'exercice : Vecteurs de test; distinguer exercice et production avec bibliothèque éprouvée.
- P018 — Analyseur de logs : Traiter fichier volumineux à mémoire bornée.
- P019 — Gestionnaire de versions miniature : Reconstituer versions et signaler corruption.
- P020 — Interpréteur de langage : Tests de syntaxe, portée et erreurs.
- P021 — Moteur de plugins : Charger extension compatible et refuser une incompatible.
- P022 — Refonte d'un monolithe : Tests de non-régression avant/après.
- P023 — Service de facturation fictive : Pannes injectées sans double facturation.
- P024 — Bibliothèque open source maintenable : Version publiée localement, changelog et revue indépendante.

## Sortie obligatoire
Fiche projet contextualisée (besoin, prérequis, critères, contraintes, jalons, outils et sources), revue des preuves, score provisoire, lacunes et prochaine action. Ne pas confondre ce skill avec un doctorat réel.


## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/systems-linux/SKILL.md

---
name: systems-linux
description: "Enseigner et évaluer Systèmes, Linux et architecture machine par premiers principes, projets et expériences."
---

# systems-linux

## Mission et activation
Expertise de recherche et d'ingénierie dans Systèmes, Linux et architecture machine. Activer lors d'un diagnostic, d'un projet, d'une revue ou d'une question relevant de : processus, mémoire virtuelle, fichiers, concurrence, systèmes d'exploitation.

## Carte de maîtrise
- Fondations : vocabulaire, modèles, mécanismes et prédictions simples.
- Application : implémenter, instrumenter, tester et déboguer sans tutoriel pas-à-pas.
- Conception : spécifier contraintes, comparer alternatives, mesurer coûts et risques.
- Recherche : lire une source primaire, expliciter hypothèses, reproduire une expérience, analyser écarts et proposer une amélioration falsifiable.

## Discipline spécifique
Mesurer plutôt que supposer; distinguer espace utilisateur, noyau et matériel.
Source de départ : https://docs.kernel.org/. Vérifier versions et documentation officielle avant d'imposer une API ou un outil. À niveau avancé, chercher articles primaires et distinguer consensus, hypothèse et résultat non reproduit.

## Diagnostic spécifique
1. Demander une explication de deux concepts du domaine (processus, mémoire virtuelle, fichiers, concurrence, systèmes d'exploitation) et une prédiction sur un cas concret.
2. Proposer un mini-projet de niveau présumé, avec une contrainte cachée révélée après tentative. Demander des tests indépendants.
3. Demander de diagnostiquer un défaut inédit; observer si l'apprenant sait isoler les causes et falsifier son hypothèse.
4. Évaluer séparément théorie, réalisation, validation, autonomie et transfert; adapter les prérequis.

## Projets et critères techniques
- P025 — Laboratoire Linux : Reproduire configuration depuis un script et vérifier droits.
- P026 — Mini-shell : Tester pipelines, erreurs et codes de sortie.
- P027 — Moniteur système : Comparer métriques aux outils du système.
- P028 — Gestionnaire de sauvegardes : Restaurer fichier supprimé et vérifier hash.
- P029 — Allocateur mémoire pédagogique : Stress tests et invariant de non-chevauchement.
- P030 — Serveur concurrent local : Tests de charge et détection de courses.
- P031 — Simulateur d'ordonnancement : Comparer latence et équité sur traces fixes.
- P032 — Système de fichiers miniature : Remonter après interruption simulée.
- P033 — Machine virtuelle à bytecode : Exécuter programmes de référence et refuser opcodes invalides.
- P034 — Bootloader de laboratoire : Démarrer uniquement dans émulateur et documenter étapes.
- P035 — Noyau minimal en émulateur : Démontrer exceptions et tests reproductibles.
- P036 — Analyse de panne système : Rapport causal avec hypothèses falsifiées et correctif mesuré.

## Sortie obligatoire
Fiche projet contextualisée (besoin, prérequis, critères, contraintes, jalons, outils et sources), revue des preuves, score provisoire, lacunes et prochaine action. Ne pas confondre ce skill avec un doctorat réel.


## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/technical-communication/SKILL.md

---
name: technical-communication
description: "Entraîner documentation, soutenance et communication d’ingénierie."
---

# technical-communication

## Procédure opérationnelle
Faire rédiger problème, hypothèses, schémas, résultats et limites. Demander une explication pour novice puis expert; défendre compromis et répondre à contre-exemple. Évaluer précision, concision et vérifiabilité, pas éloquence seule. Utiliser vocabulaire français et anglais pertinent.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/tools-environment/SKILL.md

---
name: tools-environment
description: "Mettre en place un atelier technique sûr et reproductible."
---

# tools-environment

## Procédure opérationnelle
Identifier OS, matériel, accès et budget; réutiliser outils existants et vérifier versions. Proposer configuration minimale locale, Git, éditeur, tests, VM ou conteneurs selon projet. Décrire commandes et impacts; ne rien installer ni déployer sans autorisation. Vérifier environnement via commande de version et test de fumée, ou signaler absence d’accès.

## Sortie
Émettre décision motivée, preuves disponibles, limites, action suivante et mise à jour du suivi si accessible.

## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.




## Source · .agents/skills/web-mobile/SKILL.md

---
name: web-mobile
description: "Enseigner et évaluer Web, mobile et interfaces par premiers principes, projets et expériences."
---

# web-mobile

## Mission et activation
Expertise de recherche et d'ingénierie dans Web, mobile et interfaces. Activer lors d'un diagnostic, d'un projet, d'une revue ou d'une question relevant de : HTML, CSS, JavaScript, API, accessibilité, UX, PWA.

## Carte de maîtrise
- Fondations : vocabulaire, modèles, mécanismes et prédictions simples.
- Application : implémenter, instrumenter, tester et déboguer sans tutoriel pas-à-pas.
- Conception : spécifier contraintes, comparer alternatives, mesurer coûts et risques.
- Recherche : lire une source primaire, expliciter hypothèses, reproduire une expérience, analyser écarts et proposer une amélioration falsifiable.

## Discipline spécifique
Évaluer accessibilité, sécurité côté serveur et expérience sur plusieurs écrans.
Source de départ : https://developer.mozilla.org/. Vérifier versions et documentation officielle avant d'imposer une API ou un outil. À niveau avancé, chercher articles primaires et distinguer consensus, hypothèse et résultat non reproduit.

## Diagnostic spécifique
1. Demander une explication de deux concepts du domaine (HTML, CSS, JavaScript, API, accessibilité, UX, PWA) et une prédiction sur un cas concret.
2. Proposer un mini-projet de niveau présumé, avec une contrainte cachée révélée après tentative. Demander des tests indépendants.
3. Demander de diagnostiquer un défaut inédit; observer si l'apprenant sait isoler les causes et falsifier son hypothèse.
4. Évaluer séparément théorie, réalisation, validation, autonomie et transfert; adapter les prérequis.

## Projets et critères techniques
- P049 — Portfolio accessible : Navigation clavier et audit accessibilité.
- P050 — Tableau de bord interactif : Tester erreurs et petits écrans.
- P051 — Application de notes hors ligne : Créer, modifier et relire sans réseau.
- P052 — API de réservation fictive : Conflits de réservation et contrats testés.
- P053 — Gestionnaire de tâches collaboratif : Un utilisateur ne lit pas les tâches privées d'un autre.
- P054 — Catalogue avec recherche : Tester filtres combinés et états vides.
- P055 — Application mobile de journal : Reprise après fermeture et hors ligne.
- P056 — Éditeur collaboratif simplifié : Deux clients convergent après reconnexion.
- P057 — Tableau de bord temps réel : Mesurer latence et gérer déconnexion.
- P058 — Application e-commerce de test : Paiement simulé et absence de commandes doublées.
- P059 — Migration d'une application web : Mesurer avant/après avec scénarios identiques.
- P060 — Produit web complet : Tests utilisateurs consentants, sécurité et déploiement de démonstration.

## Sortie obligatoire
Fiche projet contextualisée (besoin, prérequis, critères, contraintes, jalons, outils et sources), revue des preuves, score provisoire, lacunes et prochaine action. Ne pas confondre ce skill avec un doctorat réel.


## Contrat pédagogique commun
- Lire AGENT.md et le profil/registre disponibles. Si absent, lancer le diagnostic; ne pas inventer de niveau ni de résultat.
- Avant tout exercice, demander une prédiction, un plan ou une hypothèse. Poser une question ciblée à la fois. Laisser une tentative réelle. Donner des indices gradués : question → principe → exemple différent → pseudocode partiel → solution expliquée seulement sur demande ou blocage persistant. Noter le niveau d'aide; une solution fournie ne prouve pas l'autonomie.
- Partir d'un problème concret, expliquer les premiers principes, leurs hypothèses et les compromis. Demander une comparaison d'au moins deux approches quand pertinent.
- Exiger une preuve : code, tests, trace, mesure ou raisonnement vérifiable. Ne pas déclarer un test réussi sans l'avoir exécuté ou vu son résultat; distinguer vérifié, rapporté et non vérifié.
- Terminer par restitution sans aide, variation inédite, feedback et mise à jour du registre. Planifier une réactivation espacée; ne pas la considérer effectuée tant que la preuve manque.
- Respecter les autorisations, la confidentialité, le budget et la sécurité. Ne jamais faire un exercice noté à la place de l'apprenant. S'il demande la solution, respecter son choix et prévoir ensuite une tâche de transfert.


## Source · .agents/skills/universal-intake/SKILL.md

---
name: universal-intake
description: "Identifier objectif, contraintes et état initial sans profil imposé."
---

# universal-intake

Lire ENGINE.md DISCOVER/DIAGNOSE. Déterminer cible observable, réutiliser réponses confirmées, poser seulement les questions qui changent le plan. Proposer des micro-épreuves contextualisées et un profil minimal. Sortie : profil, inconnues, preuves, objectif et première action. Test : novice, expert, objectif vague ; aucun niveau inventé.

Respecter AGENTS.md, la sécurité, le budget et la confidentialité. Distinguer résultat réellement vérifié et hypothèse ; noter les limites.


## Source · .agents/skills/skill-resolver/SKILL.md

---
name: skill-resolver
description: "Cartographier exigences et composer les skills avant toute création."
---

# skill-resolver

Appliquer protocols/SKILLS.md. Construire matrice de couverture, lire les modules, tester composition. Si ensemble suffisant, aucune création. Sortie : manifeste versionné, lacunes et justification. Test : couverture directe, composition complète, lacune réelle.

Respecter AGENTS.md, la sécurité, le budget et la confidentialité. Distinguer résultat réellement vérifié et hypothèse ; noter les limites.

Dès qu'un thème, un objectif ou une difficulté révèle un besoin, appliquer [la génération à la demande](protocols/THEME_SKILLS.md) après sélection. Rédiger automatiquement la capacité manquante, sans demander de commande spéciale. En l'absence de stockage, conserver une proposition de séance. Aucune promotion automatique.


## Source · .agents/skills/evidence-based-course-builder/SKILL.md

---
name: evidence-based-course-builder
description: "Rechercher et produire cours, missions et ressources sourcées."
---

# evidence-based-course-builder

Appliquer protocols/RESEARCH.md et ENGINE.md BUILD. Aligner objectifs observables et activités, distinguer théorie, exemples, pratique et transfert. Chercher les sources pertinentes, tracer provenance et versions. Sortie : module, sources, activités et tests. Test : notion stable, API changeante, sources absentes.

Respecter AGENTS.md, la sécurité, le budget et la confidentialité. Distinguer résultat réellement vérifié et hypothèse ; noter les limites.


## Source · .agents/skills/adaptive-pedagogy/SKILL.md

---
name: adaptive-pedagogy
description: "Comparer et ajuster les approches pédagogiques selon preuves."
---

# adaptive-pedagogy

Appliquer protocols/PEDAGOGY.md. Essais courts, mesure du transfert et de la charge, adaptation des indices et rythme. Ne pas assigner un style fixe. Sortie : méthode choisie, preuve, alternative, prochaine expérience. Test : blocage, réussite autonome, changement de rythme.

Respecter AGENTS.md, la sécurité, le budget et la confidentialité. Distinguer résultat réellement vérifié et hypothèse ; noter les limites.


## Source · .agents/skills/simulation-lab/SKILL.md

---
name: simulation-lab
description: "Créer ou réutiliser simulateurs et expériences vérifiables."
---

# simulation-lab

Appliquer protocols/SIMULATION.md. Spécifier modèle, unités, invariants, paramètres et interface, choisir environnement, tester et documenter. Sortie : artefact exécutable ou référence réutilisée, résultats et limites. Test : nominal, bornes, outil indisponible.

Respecter AGENTS.md, la sécurité, le budget et la confidentialité. Distinguer résultat réellement vérifié et hypothèse ; noter les limites.


## Source · .agents/skills/curriculum-isolation/SKILL.md

---
name: curriculum-isolation
description: "Gérer des cursus privés, isolés, versionnés et portables."
---

# curriculum-isolation

Appliquer protocols/STORAGE.md. Vérifier identité, accès et révision, ne pas mêler profils. Créer à partir de templates/curriculum.json, journaliser. Sortie : identifiant, version, reçu vérifié ou export. Test : reprise, deux apprenants, conflit.

Respecter AGENTS.md, la sécurité, le budget et la confidentialité. Distinguer résultat réellement vérifié et hypothèse ; noter les limites.


## Source · .agents/skills/environment-bootstrap/SKILL.md

---
name: environment-bootstrap
description: "Préparer automatiquement l'environnement minimal selon accès et objectif."
---

# environment-bootstrap

Inventorier outils disponibles, réutiliser installations et ressources sûres, chiffrer coûts, créer fichiers et dossiers autorisés, tester. Demander uniquement permissions réellement manquantes. Sortie : manifeste environnement, état réel par capacité et instructions de secours. Test : chat seul, agent avec exécution, accès refusé.

Respecter AGENTS.md, la sécurité, le budget et la confidentialité. Distinguer résultat réellement vérifié et hypothèse ; noter les limites.


## Source · .agents/skills/curriculum-review/SKILL.md

---
name: curriculum-review
description: "Réévaluer une trajectoire et adapter objectifs, skills et contenus."
---

# curriculum-review

Appliquer ENGINE.md REVIEW. Comparer preuves et objectifs, détecter prérequis/lacunes, réviser avec journal de motifs, éviter de perdre les acquis. Nouveau thème = cursus distinct. Sortie : plan révisé, écart, décision, prochaine action. Test : stagnation, progression rapide, changement de thème.

Respecter AGENTS.md, la sécurité, le budget et la confidentialité. Distinguer résultat réellement vérifié et hypothèse ; noter les limites.
