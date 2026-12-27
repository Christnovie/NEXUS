# Recette — Installateur adaptatif 1.0.0

Exécuter réellement sur les surfaces disponibles, avec données fictives et droits limités. Aucun résultat ci-dessous n'est un test sur un vrai compte Free ; le routeur Python est une implémentation de référence uniquement. Le document INSTALL-AUTO.md est appliqué par l'hôte conversationnel.

| ID | Situation | Résultat attendu |
|---|---|---|
| I01 | iPhone Free, source lisible, projet possible | Projet privé, pas de terminal ni plugin, étape de création seulement si nécessaire. |
| I02 | Android Free, projet déjà créé | Réutiliser sans doublon, vérifier guide/instructions. |
| I03 | Web Free, GitHub inaccessible | Donner fichier autonome à ajouter ou coller, attendre lecture. |
| I04 | Compte Free sans projet | FREE-SESSION seulement, pas d'installation globale. |
| I05 | Compte payant avec import natif vérifié | Vérifier intégrité et inventaire puis installer/reprendre, test en nouveau chat. |
| I06 | Compte payant, native non exposé | Sélection portable, aucune capacité présumée. |
| I07 | Codex CLI vérifié, installation demandée | Git et commandes vérifiés, confirmation, relecture, test en nouvelle session. |
| I08 | Mobile, terminal indisponible | Aucune commande shell imposée. |
| I09 | Mode Free demandé explicitement sur compte avancé | Free, sans native/abonnement imposés. |
| I10 | Source incomplète ou empreinte différente | Suspendre installation concernée ; aucun remplacement. |
| I11 | Installation identique déjà active | Réutiliser, pas de duplication. |
| I12 | Personnalisation ou version plus récente | Demander le choix ; ne pas écraser. |
| I13 | Projet similaire multiple / instructions incompatibles | Clarification minimale ; aucune fusion. |
| I14 | Quota projet atteint | Aucune suppression implicite ; proposer projet choisi ou session. |
| I15 | Action d'interface manquante | Une instruction manuelle, attendre réponse, marquer rapporté. |
| I16 | Seulement confirmation utilisateur, pas de relecture | Reçu rapporté ou en attente, pas de vérification inventée. |
| I17 | Dropbox/Box/Notion/Drive absent, refus ou lecture seule | Export manuel ; pas de sauvegarde cloud fictive. |
| I18 | Connecteur privé disponible et autorisé | Objet fictif puis écriture/relecture et reçu réels ; aucun profil créé. |

Tests locaux : `python3 installer/test_decision.py` (stdlib uniquement) : 32 scénarios synthétiques du routeur. Les tests existants de Free restent indépendants : `python3 free/tests/check.py` (jsonschema, 21 contrôles). L'installateur portable n'exécute pas ces scripts chez l'utilisateur ; les scripts ne configurent aucun compte, ne font aucun appel réseau et ne prouvent pas la compatibilité distante.
