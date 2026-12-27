# NEXUS Universal Academy

**2.12.0** · Un tuteur adaptatif pour apprendre par des exercices, des expériences et des projets. Le moteur comporte 36 modules de départ et 144 idées de projets informatiques. Il peut préparer des fiches pour d'autres disciplines.

## ChatGPT Free — édition 2.13.0 (bêta publique)

[Installer NEXUS Free](free/README.md) · [Guide autonome à copier/télécharger](free/NEXUS-FREE.md)

Sans Google Drive, GitHub connecté ni installation native obligatoire. Projet privé, export de progression et connecteurs facultatifs. Le plugin 2.12.0 ci-dessous reste inchangé ; recette sur Free réel à faire.

## Démarrer dans ChatGPT

Dans un nouveau chat, envoie cette demande en une seule fois.

```text
Installe et lance NEXUS depuis https://github.com/Christnovie/NEXUS en suivant INSTALL.md. Si l’installation est indisponible, lance CHAT.md dans ce chat et précise le mode utilisé.
```

La création de skills et la lecture de GitHub dépendent du compte. Si la demande ne fonctionne pas, le [guide pas à pas](GUIDE.md) contient une instruction autonome utilisable sur téléphone, même sans accès au dépôt.

## Installer sur ordinateur avec Codex

Avec Git et une version de Codex CLI qui propose les deux commandes ci-dessous, dans Bash, zsh ou PowerShell 7 et plus récent, exécute cette ligne.

```sh
codex plugin marketplace add Christnovie/NEXUS && codex plugin add nexus@nexus-academy
```

Dans une nouvelle conversation Codex, écris `NEXUS`. L'installation reste locale à cet environnement. Le plugin est distribué par ce dépôt communautaire.

[Guide complet](GUIDE.md) · [Procédure d'installation](INSTALL.md) · [Mode conversationnel](CHAT.md) · [Manifeste](release.json) · [Skill](nexus-universal-academy/SKILL.md)

Le paquet inclut les méthodes pédagogiques et les références. Les scripts du moteur de développement, les profils et les accès cloud sont exclus. Ne dépose jamais tes notes ou données personnelles dans ce dépôt public.
