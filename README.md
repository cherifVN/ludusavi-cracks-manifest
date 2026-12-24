# Copyright (c) 2026 cherifVN
# SPDX-License-Identifier: MIT
# Repository: https://github.com

# ludusavi-cracks-manifest

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Update Manifest](https://github.com/cherifVN/ludusavi-cracks-manifest/actions/workflows/update.yml/badge.svg)](https://github.com/cherifVN/ludusavi-cracks-manifest/actions/workflows/update.yml)

Automated **per-game** save manifest generator for [Ludusavi](https://github.com/mtkennerly/ludusavi) — maps alternative/unlocked game save paths directly to official game titles for seamless backup, individual restoration, and launcher integration.

Un générateur automatisé de manifeste de sauvegardes **jeu par jeu** pour [Ludusavi](https://github.com/mtkennerly/ludusavi) — associe directement les chemins de sauvegarde des jeux débloqués à leurs titres officiels pour une sauvegarde, une restauration individuelle et une intégration aux lanceurs sans accroc.

*(Click on your language below to expand / Cliquez sur votre langue ci-dessous pour dérouler)*

---

<details>
<summary>🇬🇧 <b>English</b> <i>(Click to expand)</i></summary>

### Why This Project?

Existing community manifests (such as `ludusavi-piracy-manifest`) group all saves under generic emulator entries (e.g., `Rune (Emulator)`, `Goldberg (Emulator)`). While this works for blind bulk backups, it creates major limitations:

- **No search by game title** inside Ludusavi.
- **No individual game restoration** without risking overwriting saves from other games sharing the same emulator folder.
- **Broken launcher integrations:** Frontends like **Heronite**, **Playnite**, **Heroic**, **Lutris**, and **LaunchBox** query Ludusavi using the **exact official game title** — returning *no saves found* with emulator-grouped manifests.

This project solves the issue by cross-referencing the official Ludusavi database with alternative DRM/emulator save paths across PC platforms so every game is recognized **under its real official title**.

---

### Supported Platforms & Save Paths

#### Currently Supported: Steam Emulators
For each Windows game with a valid Steam AppID (`<id>`), the manifest maps the following save directories:

| Emulator / Release Group | Mapped Save Path |
| :--- | :--- |
| **RUNE** | `<winPublic>/Documents/Steam/RUNE/<id>` |
| **GSE Saves** | `<winAppData>/GSE Saves/<id>` |
| **Goldberg SteamEmu** | `<winAppData>/Goldberg SteamEmu Saves/<id>` |
| **CODEX** | `<winPublic>/Documents/Steam/CODEX/<id>` & `<winAppData>/Steam/CODEX/<id>` |
| **OnlineFix** | `<winPublic>/Documents/OnlineFix/<id>` |

#### Upcoming Platforms (Planned)
- **Epic Games** emulators (Nemirtingas, EOSSDK, etc.)
- **Ubisoft / Uplay** emulators (CODEX, RUNE, Empress, etc.)
- **Rockstar Games** emulators (Goldberg SocialClub, Razor1911, etc.)
- **Community extra manifests** (indie & unlisted games)

---

### How to Use in Ludusavi

1. Open **Ludusavi** → go to **Other** → **Manifest**.
2. Click **`+`**, select **URL**, and paste the manifest link:
   ```text
   https://raw.githubusercontent.com/cherifVN/ludusavi-cracks-manifest/refs/heads/data/cracks-manifest.yaml
   ```
3. Click **Refresh** (the circular arrow icon) to load the manifest.

*(Performance note: Because this manifest maps ~44,000+ individual titles, the initial manifest refresh and a full library scan take longer than the default manifest depending on your hardware, whereas single-game lookups triggered by launchers like Heronite or Playnite remain nearly instantaneous).*

---

### How It Works

#### 1. The Generator (`generate_manifest.py`)
The Python script fetches the latest upstream [ludusavi-manifest](https://github.com/mtkennerly/ludusavi-manifest) and builds `cracks-manifest.yaml` through a strict filtering pipeline:
- **Skips aliases & empty entries:** Ignores redirect aliases and unreleased/placeholder entries lacking `files`, `installDir`, or `launch` metadata.
- **Filters non-game content:** Excludes soundtracks (`OST`), artbooks, dedicated servers, playtests, SDKs, benchmarks, and demos.
- **Windows-only targeting:** Inspects `launch` OS conditions so Mac/Linux-only titles are excluded.
- **Per-title mapping:** Links each valid game's store ID to its corresponding emulator save paths (`tags: [save]`, `when: [{os: windows}]`).

#### 2. Repository Architecture & Automation
- **`main` branch:** Contains the generator script (`generate_manifest.py`), GitHub Actions workflow (`.github/workflows/update.yml`), and documentation.
- **`data` branch:** Orphan branch hosting only the generated `cracks-manifest.yaml`.
- **Daily Sync:** GitHub Actions runs automatically every day at `22:45 UTC` (shortly after the upstream manifest updates) and squashes same-day changes into a single dated commit (`chore(data): update YYYY-MM-DD`).

---

### Credits & Acknowledgments

- [Ludusavi](https://github.com/mtkennerly/ludusavi) and [ludusavi-manifest](https://github.com/mtkennerly/ludusavi-manifest) by **mtkennerly** for the backup engine and the upstream game metadata database.

---

### License

Distributed under the **MIT License**. See [LICENSE](LICENSE) for more information.

</details>

---

<details>
<summary>🇫🇷 <b>Français</b> <i>(Cliquez pour dérouler)</i></summary>

### Pourquoi ce projet ?

Les manifestes communautaires existants (comme `ludusavi-piracy-manifest`) regroupent toutes les sauvegardes sous des entrées génériques d'émulateurs (ex. `Rune (Emulator)`, `Goldberg (Emulator)`). Bien que cela fonctionne pour des sauvegardes globales en vrac, cela pose plusieurs problèmes majeurs :

- **Impossible de rechercher un jeu par son nom** dans Ludusavi.
- **Impossible de restaurer un seul jeu** sans risquer d'écraser les sauvegardes d'autres jeux partageant le même dossier d'émulateur.
- **Intégration aux lanceurs cassée :** Les lanceurs comme **Heronite**, **Playnite**, **Heroic**, **Lutris** et **LaunchBox** interrogent Ludusavi avec le **titre officiel exact du jeu** — renvoyant *aucune sauvegarde trouvée* avec les manifestes classés par émulateur.

Ce projet résout le problème en croisant la base officielle de Ludusavi avec les chemins de sauvegarde des émulateurs DRM sur l'ensemble des plateformes PC afin que chaque jeu soit reconnu **sous son vrai titre officiel**.

---

### Plateformes et chemins pris en charge

#### Actuellement pris en charge : Émulateurs Steam
Pour chaque jeu Windows disposant d'un Steam AppID valide (`<id>`), le manifeste associe les répertoires suivants :

| Émulateur / Groupe | Chemin de sauvegarde associé |
| :--- | :--- |
| **RUNE** | `<winPublic>/Documents/Steam/RUNE/<id>` |
| **GSE Saves** | `<winAppData>/GSE Saves/<id>` |
| **Goldberg SteamEmu** | `<winAppData>/Goldberg SteamEmu Saves/<id>` |
| **CODEX** | `<winPublic>/Documents/Steam/CODEX/<id>` & `<winAppData>/Steam/CODEX/<id>` |
| **OnlineFix** | `<winPublic>/Documents/OnlineFix/<id>` |

#### Plateformes à venir (Feuille de route)
- Émulateurs **Epic Games** (Nemirtingas, EOSSDK, etc.)
- Émulateurs **Ubisoft / Uplay** (CODEX, RUNE, Empress, etc.)
- Émulateurs **Rockstar Games** (Goldberg SocialClub, Razor1911, etc.)
- **Manifestes communautaires complémentaires** (jeux indés et non répertoriés)

---

### Comment l'utiliser dans Ludusavi

1. Ouvrez **Ludusavi** → allez dans **Autre** (*Other*) → **Manifeste** (*Manifest*).
2. Cliquez sur **`+`**, sélectionnez **URL**, et collez le lien du manifeste :
   ```text
   https://raw.githubusercontent.com/cherifVN/ludusavi-cracks-manifest/refs/heads/data/cracks-manifest.yaml
   ```
3. Cliquez sur **Actualiser** (*Refresh*, l'icône flèche circulaire) pour charger le manifeste.

*(Note de performance : Ce manifeste référençant plus de 44 000 titres individuels, l'actualisation initiale du manifeste et un scan complet de bibliothèque prennent plus de temps qu'avec le manifeste par défaut selon votre matériel, tandis que les requêtes ciblées par jeu déclenchées par des lanceurs comme Heronite ou Playnite restent quasi instantanées).*

---

### Fonctionnement technique

#### 1. Le générateur (`generate_manifest.py`)
Le script Python récupère la dernière version du [ludusavi-manifest](https://github.com/mtkennerly/ludusavi-manifest) officiel et génère `cracks-manifest.yaml` via un filtrage strict :
- **Ignore les alias et fiches vides :** Écarte les redirections et les fiches non sorties sans métadonnées `files`, `installDir` ou `launch`.
- **Filtre les contenus hors-jeu :** Exclut les bandes-sons (`OST`), artbooks, serveurs dédiés, playtests, SDK, benchmarks et démos.
- **Ciblage Windows uniquement :** Analyse les conditions OS de `launch` pour exclure les jeux exclusifs Mac/Linux.
- **Association par titre :** Relie l'identifiant boutique de chaque jeu valide aux chemins de sauvegarde pris en charge (`tags: [save]`, `when: [{os: windows}]`).

#### 2. Architecture du dépôt et automatisation
- **Branche `main` :** Contient le script générateur (`generate_manifest.py`), le workflow GitHub Actions (`.github/workflows/update.yml`) et la documentation.
- **Branche `data` :** Branche orpheline hébergeant uniquement le fichier généré `cracks-manifest.yaml`.
- **Synchronisation quotidienne :** GitHub Actions s'exécute automatiquement chaque jour à `22:45 UTC` (juste après la mise à jour du dépôt officiel) et fusionne les modifications du même jour en un seul commit daté (`chore(data): update YYYY-MM-DD`).

---

### Crédits et remerciements

- [Ludusavi](https://github.com/mtkennerly/ludusavi) et [ludusavi-manifest](https://github.com/mtkennerly/ludusavi-manifest) par **mtkennerly** pour le moteur de sauvegarde et la base de métadonnées officielle des jeux.

---

### Licence

Distribué sous licence **MIT**. Voir le fichier [LICENSE](LICENSE) for more information.

</details>
