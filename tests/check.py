import json
from pathlib import Path
import subprocess
import sys
import tempfile

script = Path(__file__).resolve().parents[1] / "scripts/scan.py"


def scan(files):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "Test Repo"
        root.mkdir()
        for name, data in files.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(data)
        (root / "link.ts").symlink_to(root / ".private/data.ts")
        return json.loads(subprocess.check_output([sys.executable, "-I", "-B", script, root]))


s = scan({"Main.swift": "import SwiftUI\nimport EventKit\nimport SwiftUI",
          "App.xcodeproj/project.pbxproj": "IPHONEOS_DEPLOYMENT_TARGET = 17.0;"})
assert s["signals"]["Apple/SwiftUI"] == ["Main.swift:1"]
assert "Termine/EventKit" in s["signals"]
assert s["manifests"] == ["App.xcodeproj/project.pbxproj"]

s = scan({"web/package.json": '{"dependencies":{"vue":"3"}}',
          "game/project.godot": "config_version=5", "game/player.gd": "extends Node"})
assert "Web/Vue" in s["signals"]
assert "game/project.godot" in s["manifests"]
assert s["sources"] == {"gd":1}
signals = scan({"App.tsx": "import { View } from 'react-native'\n// STRİPE"})["signals"]
assert set(signals) == {"Mobile/react-native"}

items = [dict(status="done"), dict(status="cut_done", decision="cut", id="C1"), dict(status="open", severity="later"),
         dict(status="open", severity="unrund", decision="cut"), dict(severity="blocker")]
report = scan({".peter/report.json":json.dumps(dict(items=items))})
assert [cut["id"] for cut in report["completed_cuts"]] == ["C1"]
hints = report["open_hints"]
assert len(hints) == 3 and hints[0]["severity"] == "later"
assert hints[1]["decision"] == "cut" and hints[2]["status"] == ""
assert scan({".peter/report.json":"{"})["peter"] == "unreadable_or_unknown"

files = dict.fromkeys(["node_modules/index.ts", ".env", "Secrets.swift", ".private/data.ts"], "import Stripe")
files["normal.py"] = "raise Exception('PRIVATE_MARKER')"
s = scan(files)
assert not s["signals"] and "PRIVATE_MARKER" not in str(s) and s["sources"] == {"py":1}
print("OK: SwiftUI, Vue/Godot, Peter, corrupted report, exclusions")
