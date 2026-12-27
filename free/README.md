# NEXUS Universal Academy 2.13.0 — Free Edition

**Bêta publique ; recette sur un vrai compte Free à faire.** Moteur pédagogique autonome, sans abonnement, GitHub connecté ou Google Drive obligatoire. Distinct du plugin 2.12.0, inchangé.

## Démarrer sur ChatGPT Free — installation guidée

Envoie :

```text
Installe NEXUS Universal Academy Free depuis https://github.com/Christnovie/NEXUS en suivant INSTALL-AUTO.md. Détecte mon environnement et les capacités réellement disponibles, choisis le mode adapté sans dépense, puis guide-moi étape par étape jusqu'à la vérification et au lancement. Si GitHub est inaccessible, propose immédiatement le guide autonome. Ne prétends pas avoir installé ce que tu n'as pas vérifié.
```

L'[installateur adaptatif](../INSTALL-AUTO.md) vérifie les capacités réelles du compte et te propose le projet privé ou la séance autonome, étape par étape. Aucun stockage externe obligatoire. La procédure manuelle ci-dessous reste disponible sans lecture du dépôt par ChatGPT.

1. Crée un projet **privé** « NEXUS Free » si disponible.
2. Télécharge [NEXUS-FREE.md](NEXUS-FREE.md), ajoute-le comme source, puis place cette instruction dans les paramètres du projet :

> Utilise NEXUS-FREE.md comme guide de fonctionnement NEXUS. Lis-le avant le premier échange pédagogique. Pour NEXUS seul ou un thème sans choix confirmé, affiche immédiatement uniquement le titre NEXUS Universal Academy et les choix Nouvel apprenant / Apprenant existant. Attends le choix. Ne présume ni installation native ni stockage. Si le guide est inaccessible, demande-moi son contenu.

3. Ouvre un nouveau chat dans le projet, tape **NEXUS**, puis vérifie le menu et **NEXUS aide**.

Sans projet/accès GitHub connecté, ouvre le guide dans un navigateur et colle **son texte intégral** dans un nouveau chat avec « Lance NEXUS ». La portée est alors ce chat, pas une installation globale. Un seul fichier moteur est nécessaire ; Free limite actuellement les projets à cinq fichiers (https://help.openai.com/en/articles/10169521).

## Continuité sans Google Drive

Termine chaque séance avec **NEXUS end** et conserve le JSON de reprise dans tes fichiers ou notes privés. Si disponible, sauvegarde le dernier export comme source privée du projet. Conserve les anciens exports à part pour respecter les quotas. Dans un nouveau chat, choisis « Apprenant existant », fournis le dernier export et confirme le cursus. Ne partage jamais le projet de suivi, ni les exports, dans le dépôt public.

[Exemple fictif](examples/checkpoint-fictif.json) · [Spécification de l'export](checkpoint.schema.json).

## Stockages et plugins facultatifs

| Option | Intérêt | Limite |
|---|---|---|
| Projet privé + export local | Mode par défaut, aucun plugin | Conservation/reprise manuelle. |
| Bibliothèque ChatGPT | Fichier à conserver et relire | Vérifier quota et écriture. |
| Dropbox | Dossiers, lecture/upload, métadonnées ; Basic 2 Go gratuits | Accès plugin Free non garanti. |
| Box | Lecture/upload et fichiers privés ; Individual 10 Go gratuits | Accès plugin Free non garanti. |
| Notion | Création/modification de pages privées par révision | Vérifier plan, droits et disponibilité. |

Les trois solutions externes sont des candidats à tester, pas des dépendances installées. Un plugin visible dans le catalogue ne prouve pas son accès sur Free ; OpenAI indique notamment que les extensions de plugins ne sont pas disponibles sur Free/Go. Avant usage : confirmer le compte/dossier privé, l'absence de lien public, les quotas, puis autoriser un test fictif d'écriture et de relecture. Aucun service payant requis, aucun transfert privé non autorisé.

Sources consultées le 27 décembre 2026 :
- https://help.openai.com/en/articles/20001497-troubleshooting-plugins-and-apps-in-chatgpt
- https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq
- https://help.openai.com/en/articles/10169521
- https://help.dropbox.com/plans/dropbox-basic-faq
- https://www.box.com/pricing

## Contrôles et limites

Le guide inclut le moteur pédagogique, l'index des 36 modules et les règles de reprise. Les ressources techniques détaillées et exemples de projets restent accessibles dans le dépôt public lorsque le compte peut les lire ; leur chargement hors ligne intégral n'est pas inclus. Les contrôles locaux concernent le paquet et le format JSON ; ils ne certifient pas le comportement de ChatGPT Free ni la disponibilité des connecteurs.
[Manifeste](release.json) · [Recette sur compte Free](tests/RECETTE.md).
