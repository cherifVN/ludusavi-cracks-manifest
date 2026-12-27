# ludusavi-cracks-manifest

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Update Manifest](https://github.com/cherifVN/ludusavi-cracks-manifest/actions/workflows/update.yml/badge.svg)](https://github.com/cherifVN/ludusavi-cracks-manifest/actions/workflows/update.yml)

Automated **per-game** save manifest generator for [Ludusavi](https://github.com/mtkennerly/ludusavi) — maps alternative/unlocked game save paths across PC platforms directly to official game titles for seamless backup, individual restoration, and launcher integration.

Un générateur automatisé de manifeste de sauvegardes **jeu par jeu** pour [Ludusavi](https://github.com/mtkennerly/ludusavi) — associe directement les chemins de sauvegarde des jeux débloqués sur PC à leurs titres officiels pour une sauvegarde, une restauration individuelle et une intégration aux lanceurs sans accroc.

---

## Quick Setup / Installation rapide (Ludusavi)

1. Open **Ludusavi** → **Other** (*Autre*) → **Manifest** (*Manifeste*).
2. Click **`+`**, select **URL**, and paste the manifest link:
   ```text
   https://raw.githubusercontent.com/cherifVN/ludusavi-cracks-manifest/refs/heads/data/cracks-manifest.yaml
   ```
3. Click **Refresh** (*Actualiser*).

If this project saves you time or helps with your launcher setup, consider giving the repository a **Star** on GitHub. / Si ce projet vous fait gagner du temps, pensez à mettre une **Star** sur GitHub.

*(Click on your language below for full details / Cliquez sur votre langue ci-dessous pour plus de détails)*

---

<details>
<summary>🇬🇧 <b>English</b> <i>(Click to expand)</i></summary>

### Why This Project?

Existing community manifests (such as `ludusavi-piracy-manifest`) group all saves under generic emulator entries (e.g., `Rune (Emulator)`, `Goldberg (Emulator)`). While this works for blind bulk backups, it creates major limitations:

- **No search by game title** inside Ludusavi.
- **No individual game restoration** without risking overwriting saves from other games sharing the same emulator folder.
- **Broken launcher integrations:** Frontends like **Heronite**, **Irori**, **Playnite**, **Heroic**, **Lutris**, and **LaunchBox** query Ludusavi using the **exact official game title** — returning *no saves found* with emulator-grouped manifests.

This project solves the issue by cross-referencing the official Ludusavi database with alternative DRM/emulator save paths across PC platforms so every game is recognized **under its real official title**.

---

### Supported Platforms & Save Paths

#### 1. Steam Emulators (`<id>` = Steam AppID)

| Emulator / Release Group | Mapped Save Path |
| :--- | :--- |
| **RUNE** | `<winPublic>/Documents/Steam/RUNE/<id>` |
| **GSE Saves** | `<winAppData>/GSE Saves/<id>` |
| **Goldberg SteamEmu** | `<winAppData>/Goldberg SteamEmu Saves/<id>` |
| **CODEX** | `<winPublic>/Documents/Steam/CODEX/<id>` & `<winAppData>/Steam/CODEX/<id>` |
| **OnlineFix** | `<winPublic>/Documents/OnlineFix/<id>` |
| **EMPRESS** | `<winAppData>/EMPRESS/<id>` & `<winPublic>/EMPRESS/<id>` |
| **SmartSteamEmu** | `<winAppData>/SmartSteamEmu/<id>` |
| **SKIDROW** | `<winDocuments>/SkidRow/<id>` & `<winLocalAppData>/SKIDROW/<id>` |
| **Razor1911** | `<winAppData>/.1911/<id>` & `<winProgramData>/Steam/Razor1911/<id>` |
| **FLT (FairLight)** | `<winAppData>/FLT/<id>` |
| **RELOADED (RLD!)** | `<winProgramData>/Steam/RLD!/<id>` |

#### 2. Other PC Platforms

| Platform | Emulator / Group | Mapped Save Path |
| :--- | :--- | :--- |
| **Ubisoft / Uplay** | Goldberg / R1 / CODEX / RUNE | `<winAppData>/Goldberg UplayEmu Saves/<id>`, `<winAppData>/R1 UplayEmu Saves/<id>`, `<winPublic>/Documents/uPlay/CODEX/Saves/<id>`, `<winPublic>/Documents/uPlay/RUNE/Saves/<id>` |
| **Epic Games** | Nemirtingas Epic Emu | `<winAppData>/NemirtingasEpicEmu/<Game Name>` |
| **Rockstar Games** | Goldberg / RUNE / RLD! | `<winAppData>/Goldberg SocialClub Emu Saves/<Game Name>`, `<winPublic>/Documents/Social Club/RUNE/<Game Name>`, `<winProgramData>/Socialclub/RLD!/<Game Name>` |
| **EA App / Origin** | Anadius / LSX Emu | `<winLocalAppData>/anadius/LSX emu/<Game Name>` |
| **GOG Galaxy** | UniverseLAN | `<winLocalAppData>/UniverseLAN/<id>` |

*(Performance tip: On modest laptops or handhelds, prefer per-game backups via your launcher or Ludusavi's search bar rather than full-library scans).*

---

### How It Works

#### 1. The Generator (`generate_manifest.py`)
The Python script fetches the latest upstream [ludusavi-manifest](https://github.com/mtkennerly/ludusavi-manifest) and builds `cracks-manifest.yaml` through a strict filtering pipeline:
- **Skips aliases & empty entries:** Ignores redirect aliases and unreleased/placeholder entries lacking `files`, `installDir`, or `launch` metadata.
- **Filters non-game content:** Excludes soundtracks (`OST`), artbooks, dedicated servers, playtests, SDKs, benchmarks, and demos.
- **Windows-only targeting:** Inspects `launch` OS conditions so Mac/Linux-only titles are excluded.
- **Per-title mapping:** Links each valid game's store metadata (Steam, Uplay, GOG, Epic, Rockstar, EA/Origin) to its corresponding emulator save paths (`tags: [save]`, `when: [{os: windows}]`).

#### 2. Repository Architecture & Automation
- **`main` branch:** Contains the generator script (`generate_manifest.py`), GitHub Actions workflow (`.github/workflows/update.yml`), and documentation.
- **`data` branch:** Orphan branch hosting only the generated `cracks-manifest.yaml`.
- **Automated Sync:** GitHub Actions runs twice daily (`00:47` & `12:47 UTC`, shortly after upstream updates) and squashes same-day changes into a single dated commit (`chore(data): update YYYY-MM-DD`).

---

### Roadmap

- **v1.2.0:** Local CLI mode & custom manifests (`python3 generate_manifest.py <url_or_local_path>`), plus optional secondary community manifests (`extra-cracks-manifest.yaml`).
- **v1.3.0+:** Smart filtering by release era (`releaseDate`) to trim incompatible emulators, and an optional local save-folder scanner (Lite mode) for custom mini-manifests.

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
- **Intégration aux lanceurs cassée :** Les lanceurs comme **Heronite**, **Irori**, **Playnite**, **Heroic**, **Lutris** et **LaunchBox** interrogent Ludusavi avec le **titre officiel exact du jeu** — renvoyant *aucune sauvegarde trouvée* avec les manifestes classés par émulateur.

Ce projet résout le problème en croisant la base officielle de Ludusavi avec les chemins de sauvegarde des émulateurs DRM sur l'ensemble des plateformes PC afin que chaque jeu soit reconnu **sous son vrai titre officiel**.

---

### Plateformes et chemins pris en charge

#### 1. Émulateurs Steam (`<id>` = Steam AppID)

| Émulateur / Groupe | Chemin de sauvegarde associé |
| :--- | :--- |
| **RUNE** | `<winPublic>/Documents/Steam/RUNE/<id>` |
| **GSE Saves** | `<winAppData>/GSE Saves/<id>` |
| **Goldberg SteamEmu** | `<winAppData>/Goldberg SteamEmu Saves/<id>` |
| **CODEX** | `<winPublic>/Documents/Steam/CODEX/<id>` & `<winAppData>/Steam/CODEX/<id>` |
| **OnlineFix** | `<winPublic>/Documents/OnlineFix/<id>` |
| **EMPRESS** | `<winAppData>/EMPRESS/<id>` & `<winPublic>/EMPRESS/<id>` |
| **SmartSteamEmu** | `<winAppData>/SmartSteamEmu/<id>` |
| **SKIDROW** | `<winDocuments>/SkidRow/<id>` & `<winLocalAppData>/SKIDROW/<id>` |
| **Razor1911** | `<winAppData>/.1911/<id>` & `<winProgramData>/Steam/Razor1911/<id>` |
| **FLT (FairLight)** | `<winAppData>/FLT/<id>` |
| **RELOADED (RLD!)** | `<winProgramData>/Steam/RLD!/<id>` |

#### 2. Autres plateformes PC

| Plateforme | Émulateur / Groupe | Chemin de sauvegarde associé |
| :--- | :--- | :--- |
| **Ubisoft / Uplay** | Goldberg / R1 / CODEX / RUNE | `<winAppData>/Goldberg UplayEmu Saves/<id>`, `<winAppData>/R1 UplayEmu Saves/<id>`, `<winPublic>/Documents/uPlay/CODEX/Saves/<id>`, `<winPublic>/Documents/uPlay/RUNE/Saves/<id>` |
| **Epic Games** | Nemirtingas Epic Emu | `<winAppData>/NemirtingasEpicEmu/<Nom du Jeu>` |
| **Rockstar Games** | Goldberg / RUNE / RLD! | `<winAppData>/Goldberg SocialClub Emu Saves/<Nom du Jeu>`, `<winPublic>/Documents/Social Club/RUNE/<Nom du Jeu>`, `<winProgramData>/Socialclub/RLD!/<Nom du Jeu>` |
| **EA App / Origin** | Anadius / LSX Emu | `<winLocalAppData>/anadius/LSX emu/<Nom du Jeu>` |
| **GOG Galaxy** | UniverseLAN | `<winLocalAppData>/UniverseLAN/<id>` |

*(Conseil de performance : Sur les PC portables modestes ou consoles portables, privilégiez la sauvegarde ciblée par jeu via votre lanceur ou la barre de recherche de Ludusavi plutôt qu'un scan complet de bibliothèque).*

---

### Fonctionnement technique

#### 1. Le générateur (`generate_manifest.py`)
Le script Python récupère les dernières versions de [ludusavi-manifest](https://github.com/mtkennerly/ludusavi-manifest) et génère `cracks-manifest.yaml` via un filtrage strict :
- **Ignore les alias et fiches vides :** Écarte les redirections et les fiches non sorties sans métadonnées `files`, `installDir` ou `launch`.
- **Filtre les contenus hors-jeu :** Exclut les bandes-sons (`OST`), artbooks, serveurs dédiés, playtests, SDK, benchmarks et démos.
- **Ciblage Windows uniquement :** Analyse les conditions OS de `launch` pour exclure les jeux exclusifs Mac/Linux.
- **Association par titre :** Relie l'identifiant boutique de chaque jeu valide (Steam, Uplay, GOG, Epic, Rockstar, EA/Origin) aux chemins de sauvegarde pris en charge (`tags: [save]`, `when: [{os: windows}]`).

#### 2. Architecture du dépôt et automatisation
- **Branche `main` :** Contient le script générateur (`generate_manifest.py`), le workflow GitHub Actions (`.github/workflows/update.yml`) et la documentation.
- **Branche `data` :** Branche orpheline hébergeant uniquement le fichier généré `cracks-manifest.yaml`.
- **Synchronisation automatisée :** GitHub Actions s'exécute deux fois par jour (`00:47` et `12:47 UTC`, peu après les mises à jour amont) et fusionne les changements du même jour en un seul commit daté (`chore(data): update YYYY-MM-DD`).

---

### Feuille de route

- **v1.2.0 :** Mode CLI local et manifestes personnalisés (`python3 generate_manifest.py <url_ou_chemin_local>`), avec support optionnel de manifestes communautaires complémentaires (`extra-cracks-manifest.yaml`).
- **v1.3.0+ :** Filtrage intelligent par époque de sortie (`releaseDate`) pour alléger les émulateurs obsolètes, et scanner local optionnel (mode Lite) pour générer un mini-manifeste sur mesure.

---

### Crédits et remerciements

- [Ludusavi](https://github.com/mtkennerly/ludusavi) et [ludusavi-manifest](https://github.com/mtkennerly/ludusavi-manifest) par **mtkennerly** pour le moteur de sauvegarde et la base de métadonnées officielle des jeux.

---

### Licence

Distribué sous licence **MIT**. Voir le fichier [LICENSE](LICENSE) pour plus d'informations.

</details>