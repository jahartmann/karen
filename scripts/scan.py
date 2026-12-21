"""Read-only, offline starting points for Karen. No project imports or commands."""
import argparse
from collections import Counter, defaultdict
import json
import os
from pathlib import Path
import re
import stat

SKIP = set("node_modules vendor Pods DerivedData Carthage dist build target venv __pycache__ Library Temp obj bin coverage".split())
MANIFESTS = set("Package.swift Package.resolved project.pbxproj Podfile package.json composer.json pyproject.toml requirements.txt Cargo.toml go.mod build.gradle build.gradle.kts project.godot pubspec.yaml manifest.json AndroidManifest.xml CMakeLists.txt Gemfile".split())
SOURCE = set("swift m mm h kt java cs cpp gd rs py php go dart js jsx ts tsx vue svelte astro html css rb lua ex erl fs scala c zig unity tscn uproject csproj".split())
SIGNALS = {
    "Apple": "SwiftUI UIKit AppKit WatchKit tvOS visionOS",
    "Web": "React Vue Svelte Next Nuxt Astro Angular Laravel Django Flask FastAPI Rails",
    "Mobile": "Flutter Compose react-native",
    "Game": "UnityEngine Godot SpriteKit SceneKit UnrealEngine Phaser pygame GameKit",
    "Daten": "SwiftData CoreData CloudKit SQLite Prisma PostgreSQL Room Realm Supabase",
    "Konten": "AuthenticationServices OAuth FirebaseAuth Passkey",
    "Käufe": "StoreKit RevenueCat Stripe BillingClient",
    "Medien": "AVKit AVFoundation ExoPlayer WebAudio AudioContext PhotosUI",
    "Karten": "MapKit CoreLocation Mapbox Leaflet",
    "Editor": "PencilKit PDFKit TextKit ProseMirror TipTap",
    "Termine": "EventKit CalendarView DatePicker",
    "Weitere APIs": "HealthKit WidgetKit ActivityKit Charts Metal ARKit RealityKit CoreML WebSocket",
}
LOOKUP = {term.lower(): (group, term) for group, terms in SIGNALS.items() for term in terms.split()}
MATCH = re.compile(r"\b(?:" + "|".join(sorted(LOOKUP, key=len, reverse=True)) + r")\b", re.I | re.ASCII)


def scan(root):
    counts, skipped = Counter(), Counter()
    evidence = defaultdict(list)
    manifests = []

    def read(path):
        try:
            if path.is_symlink() or not stat.S_ISREG(path.stat().st_mode):
                skipped["link_or_special"] += 1
                return ""
            with path.open("rb") as stream:
                raw = stream.read(524289)
            if len(raw) > 524288:
                skipped["truncated"] += 1
            return raw[:524288].decode("utf-8", "replace")
        except OSError:
            skipped["unreadable"] += 1
            return ""

    def fail(_):
        skipped["directories_unreadable"] += 1

    for folder, dirs, names in os.walk(root, onerror=fail):
        base = Path(folder)
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d not in SKIP
                         and not (base / d).is_symlink())
        for name in sorted(names):
            path = base / name
            ext = path.suffix[1:].lower()
            if name.startswith(".") or (name not in MANIFESTS and ext not in SOURCE):
                continue
            if re.search(r"secret|credential|privatekey|password|service.account", name, re.I):
                skipped["sensitive_name"] += 1
                continue
            rel = path.relative_to(root).as_posix()
            content = read(path)
            if not content:
                continue
            if name in MANIFESTS:
                manifests.append(rel)
            else:
                counts[ext] += 1
            seen = set()
            for number, line in enumerate(content.splitlines(), 1):
                for match in MATCH.finditer(line):
                    group, term = LOOKUP[match[0].lower()]
                    key = f"{group}/{term}"
                    if key not in seen and len(evidence[key]) < 3:
                        evidence[key].append(f"{rel}:{number}")
                    seen.add(key)

    peter = root / ".peter" / "report.json"
    hints, cuts = [], []
    state = "absent"
    if not peter.parent.is_symlink() and peter.exists():
        try:
            report = json.loads(read(peter))
            items = report["items"]
            drift = report.get("concept_check", {}).get("drift_corrections", [])
            if not isinstance(items, list) or not isinstance(drift, list):
                raise ValueError()
            for collection, default in [(items, "unknown"), (drift, "drift")]:
                for item in collection:
                    if item.get("status") == "cut_done" and item.get("decision") == "cut":
                        cuts.append({k: str(item.get(k, ""))[:120] for k in ("id", "category", "title")})
                    elif item.get("status", "open") == "open":
                        hints.append({k: str(item.get(k, ""))[:120] for k in ("id", "category", "title", "decision", "status")})
                        hints[-1]["severity"] = str(item.get("severity", default))[:32]
            state = "read"
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            state, hints, cuts = "unreadable_or_unknown", [], []
    return dict(sources=counts, manifests=manifests, signals=evidence, skipped=skipped,
                peter=state, open_hints=hints, completed_cuts=cuts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error("Projektordner fehlt")
    print(json.dumps(scan(args.root.resolve()), ensure_ascii=False, indent=2))
