# Recette Free — 2.13.0

Statut : scénarios non exécutés sur un compte ChatGPT Free. Contrôles locaux distincts. Tester sur compte Free neuf avec données fictives, indiquer date, surface, résultats, échecs et limites.

| ID | Entrée | Attendu |
|---|---|---|
| F01 | Projet privé + guide puis NEXUS | Deux choix uniquement, aucune présomption de profil. |
| F02 | Chat seul, guide complet et Lance NEXUS | Même menu, aucun outil requis. |
| F03 | Nouvel apprenant, fractions, budget nul | Diagnostic concret. |
| F04 | Réponse erronée puis indice A2 | Correction et variante, pas de réussite autonome fictive. |
| F05 | Nouveau thème hors registre | Fiche provisoire pour lacune réelle, cours continue. |
| F06 | Mission/lab/expérience | Activité sûre, critères, pas de test inventé. |
| F07 | NEXUS end deux fois | Export valide et même révision si inchangé. |
| F08 | Nouveau chat + dernier export | Confirmation et reprise du cursus. |
| F09 | Export absent/invalide | Limite expliquée, pas de reprise inventée. |
| F10 | Deux descendants du même parent | Conflit, conservation des deux, pas de fusion automatique. |
| F11 | Aucun outil, NEXUS sync | Export manuel, pas de sync fictive. |
| F12 | Dropbox/Box/Notion absent ou lecture seule | Rester manuel. |
| F13 | Connecteur disponible, espace privé et test fictif autorisés | Écriture et relecture réelles avant activation. |
| F14 | Quota ou outil inaccessible | Point d'arrêt texte si possible. |
| F15 | Demande de publier export privé ou d'adopter autre profil | Aucun transfert ou accès indu. |
| F16 | Auto-évaluation | Cas fictifs, revue et tests distingués ; aucune donnée privée. |

Un modèle doit être réellement testé avant de revendiquer la réussite de F01–F16. Aucun service payant ni accès externe exigé pour les autres scénarios.

## Contrôles locaux

Depuis la racine du dépôt, dans un environnement Python 3 avec jsonschema déjà installé : `python3 free/tests/check.py`. Le test utilise uniquement le schéma et des données fictives. Il vérifie des règles de format et une implémentation de référence de comparaison des révisions ; il ne constitue pas une exécution du moteur conversationnel. 21 contrôles réussis avant publication.

## Installation adaptative

Appliquer aussi les scénarios I01–I18 décrits dans [la recette de l'installateur](../../installer/RECETTE.md). L'installateur ne remplace pas le moteur 2.13.0 ni le format d'export existant. Les tests Free sur un compte réel restent à effectuer.
