# Installer et utiliser NEXUS — édition native 2.12.0 et Free 2.13.0

L'installateur choisit le parcours adapté à ton environnement. Commence par la commande du parcours 1, puis suis **une étape à la fois**. Le mode Free n'exige aucun plugin ; sur ordinateur avec Codex, le parcours 3 n'est choisi que si cette surface est réellement accessible. [Protocole adaptatif](INSTALL-AUTO.md).

## 1. ChatGPT sur iPhone, Android ou navigateur

1. Ouvre ChatGPT et démarre un nouveau chat.
2. Copie tout le texte de ce bloc dans un seul message et envoie-le.

```text
Installe NEXUS Universal Academy depuis https://github.com/Christnovie/NEXUS en suivant INSTALL-AUTO.md. Détecte mon environnement et les capacités réellement disponibles, choisis le mode adapté sans dépense, puis guide-moi étape par étape jusqu'à la vérification et au lancement. Si GitHub est inaccessible, propose immédiatement le guide autonome. Ne prétends pas avoir installé ce que tu n'as pas vérifié.
```

3. Suis uniquement l'étape proposée. Si le compte propose une installation native, vérifie « nexus-universal-academy » et la source « Christnovie/NEXUS » avant de confirmer. Pour Free, suis les étapes de projet privé ou de séance autonome du [guide Free](free/README.md). Ne fournis ni mot de passe ni jeton dans le chat. Si le dépôt n'est pas lisible, ouvre et fournis le [guide autonome intégral](free/NEXUS-FREE.md) ou recours minimal du parcours 2.
4. Au menu, réponds « Nouvel apprenant » pour commencer ou « Apprenant existant » pour reprendre. Tu peux préciser ton objectif dans le même message, par exemple « Nouvel apprenant. Je veux apprendre le langage C en construisant un petit jeu. »
5. Écris `NEXUS aide`. Pour une installation native, vérifie le skill actif et teste un nouveau chat ; pour Free-Projet, teste un nouveau chat **dans le projet privé** avec le guide source et ses instructions. Le menu seul ne prouve ni installation ni stockage.
6. Termine une séance avec `NEXUS end`. En mode conversationnel, conserve le résumé fourni et réutilise-le dans un autre chat si nécessaire. Il n'y a pas de synchronisation automatique.

## 2. Si GitHub ou les skills ne sont pas disponibles

**Essai immédiat.** Envoie le bloc suivant dans un chat. Il contient les règles de démarrage minimales. Il ne charge pas la bibliothèque complète.

```text
Lance NEXUS en mode conversationnel dans ce chat. Affiche d’abord seulement « Nouvel apprenant » et « Apprenant existant », puis attends mon choix. Demande le thème et l’objectif manquants ou reprends mon résumé. Évalue mon niveau avec un exercice court, donne des indices gradués, corrige et propose une variante. Crée une fiche provisoire pour chaque compétence manquante. NEXUS aide affiche les commandes, NEXUS mission propose un projet, NEXUS bilan résume mes acquis démontrés et NEXUS end produit un résumé de reprise. Ne prétends pas avoir installé un skill ou sauvegardé ma progression.
```

**Réutilisation dans plusieurs chats.** Si les projets sont disponibles, crée un projet privé nommé NEXUS. Ouvre ses paramètres, place le bloc précédent dans les instructions du projet et enregistre. Pour la version détaillée et structurée, utilise [le guide Free autonome](free/NEXUS-FREE.md) et les instructions décrites dans [free/README.md](free/README.md). Dans un nouveau chat de ce projet, écris `NEXUS`. Ne partage pas ton projet de suivi avec d'autres élèves.

## 3. Codex sur ordinateur

1. Installe [Codex CLI](https://developers.openai.com/codex/cli/) et [Git](https://git-scm.com/downloads) si nécessaire. Ouvre le terminal, lance `codex` et connecte-toi si nécessaire. Quitte la conversation Codex pour revenir au terminal.
2. Vérifie que `git --version`, `codex plugin marketplace add --help` et `codex plugin add --help` fonctionnent. Si une sous-commande manque, mets à jour Codex ou utilise le parcours 1.
3. Dans Bash, zsh, cmd.exe ou PowerShell 7+, exécute cette ligne.

```sh
codex plugin marketplace add Christnovie/NEXUS && codex plugin add nexus@nexus-academy
```

Avec Windows PowerShell 5.1, exécute la partie avant `&&`, puis la seconde uniquement si la première a réussi.

4. Vérifie l'état dans le terminal.

```sh
codex plugin list --marketplace nexus-academy --json
```

Cherche `nexus@nexus-academy`, avec `installed` et `enabled` à `true`. Ouvre une nouvelle session avec `codex`, écris `NEXUS`, puis `NEXUS aide`. Cette méthode concerne l'installation locale de Codex. Elle ne configure pas l'application ChatGPT de ton téléphone.

5. Pour actualiser un catalogue Git déjà configuré, utilise `codex plugin marketplace upgrade nexus-academy`, puis vérifie la version installée. Si le catalogue est plus récent, vérifie la nouvelle version avant de mettre à jour le plugin. Aucun profil ne doit être stocké dans le répertoire du plugin.

## 4. Import facultatif depuis ChatGPT sur le Web

Si ton compte propose **Plugins → Ajouter un fichier ZIP**, télécharge [NEXUS-Plugin-2.12.0.zip](https://github.com/Christnovie/NEXUS/raw/refs/heads/main/dist/NEXUS-Plugin-2.12.0.zip). Utilise cette archive dédiée sans la décompresser. L'archive « Download ZIP » de tout le dépôt a une autre structure. Dans ChatGPT sur le Web, ouvre Plugins, choisis l'ajout de ZIP, sélectionne le fichier puis suis les confirmations. Teste le plugin dans un nouveau chat. L'option et l'acceptation du paquet dépendent du compte. Une copie importée ne suit pas automatiquement les mises à jour GitHub.

## Portée des vérifications

Le plugin a été installé à partir du catalogue local avec Codex CLI 0.172.0-alpha.2 dans un environnement isolé. Les fichiers installés ont été comparés aux sources. Un deuxième passage a conservé une seule installation. La disponibilité sur un compte ChatGPT neuf et l'import ZIP sur iPhone ne sont pas garantis. Le plugin est distribué par son auteur sur GitHub, sans référencement revendiqué dans le catalogue public d'OpenAI.

[Documentation des plugins](https://developers.openai.com/plugins/build/plugins) · [Disponibilité et import](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Projets ChatGPT](https://help.openai.com/fr-fr/articles/10169521-projects-in-chatgpt)
