# Copyright (c) 2026 cherifVN
# SPDX-License-Identifier: MIT
# Repository: https://github.com/cherifVN/ludusavi-cracks-manifest

import urllib.request
import yaml

MANIFEST_URL = f"https://raw.githubusercontent.com/mtkennerly/ludusavi-manifest/refs/heads/data/data/manifest.yaml"

STEAM_ID_TEMPLATES = [
    "<winPublic>/Documents/Steam/RUNE/{id}",
    "<winAppData>/GSE Saves/{id}",
    "<winAppData>/Goldberg SteamEmu Saves/{id}",
    "<winPublic>/Documents/Steam/CODEX/{id}",
    "<winAppData>/Steam/CODEX/{id}",
    "<winPublic>/Documents/OnlineFix/{id}",
]

EXCLUDED_KEYWORDS = (
    "soundtrack",
    " ost",
    "artbook",
    "dedicated server",
    "playtest",
    " sdk",
    "benchmark",
    " demo",
)


def supports_windows(data: dict) -> bool:
    launch = data.get("launch")
    if not isinstance(launch, dict) or not launch:
        return True
    oses = set()
    for rules in launch.values():
        if isinstance(rules, list):
            for rule in rules:
                for cond in rule.get("when", []):
                    if "os" in cond:
                        oses.add(cond["os"])
    return not oses or "windows" in oses


print("Téléchargement du manifeste officiel...")
with urllib.request.urlopen(MANIFEST_URL) as resp:
    official = yaml.safe_load(resp.read().decode("utf-8"))

output = {}

print("Génération automatique de cracks-manifest.yaml...")
for game_name, data in official.items():
    if not isinstance(data, dict) or "alias" in data:
        continue

    lower_name = game_name.lower()
    if any(kw in lower_name for kw in EXCLUDED_KEYWORDS):
        continue

    if not supports_windows(data):
        continue

    has_files = isinstance(data.get("files"), dict) and len(data["files"]) > 0
    has_install_dir = isinstance(data.get("installDir"), dict) and len(data["installDir"]) > 0
    has_launch = isinstance(data.get("launch"), dict) and len(data["launch"]) > 0
    if not (has_files or has_install_dir or has_launch):
        continue

    steam_info = data.get("steam")
    if isinstance(steam_info, dict) and steam_info.get("id"):
        app_id = str(steam_info["id"])
        output[game_name] = {
            "files": {
                tpl.replace("{id}", app_id): {"tags": ["save"], "when": [{"os": "windows"}]}
                for tpl in STEAM_ID_TEMPLATES
            }
        }

with open("cracks-manifest.yaml", "w", encoding="utf-8") as f:
    yaml.safe_dump(output, f, allow_unicode=True, sort_keys=True)

print(f"OK : {len(output)} jeux générés dans cracks-manifest.yaml")
