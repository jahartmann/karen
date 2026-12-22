import json
from pathlib import Path
import subprocess
import sys
import tempfile

script = Path(__file__).resolve().parents[1] / "scripts/scan.py"


def scan(files, symlinks=None):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "Test Repo"
        root.mkdir()
        for name, data in files.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(data)
        (root / "link.ts").symlink_to(root / ".private/data.ts")
        for link_rel, target_rel in (symlinks or {}).items():
            link_path = root / link_rel
            link_path.parent.mkdir(parents=True, exist_ok=True)
            link_path.symlink_to(root / target_rel)
        return json.loads(subprocess.check_output([sys.executable, "-I", "-B", script, root]))


# Existing checks (backward compatibility)
s = scan({"Main.swift": "import SwiftUI\nimport EventKit\nimport SwiftUI",
          "App.xcodeproj/project.pbxproj": "IPHONEOS_DEPLOYMENT_TARGET = 17.0;"})
assert s["signals"]["Apple/SwiftUI"] == ["Main.swift:1"]
assert "Termine/EventKit" in s["signals"]
assert s["manifests"] == ["App.xcodeproj/project.pbxproj"]

s = scan({"web/package.json": '{"dependencies":{"vue":"3"}}',
          "game/project.godot": "config_version=5", "game/player.gd": "extends Node"})
assert "Web/Vue" in s["signals"]
assert "game/project.godot" in s["manifests"]
assert s["sources"] == {"gd": 1}

signals = scan({"App.tsx": "import { View } from 'react-native'\n// STRİPE"})["signals"]
assert set(signals) == {"Mobile/react-native"}

items = [dict(status="done"), dict(status="cut_done", decision="cut", id="C1"), dict(status="open", severity="later"),
         dict(status="open", severity="unrund", decision="cut"), dict(severity="blocker")]
report = scan({".peter/report.json": json.dumps(dict(items=items))})
assert [cut["id"] for cut in report["completed_cuts"]] == ["C1"]
hints = report["open_hints"]
assert len(hints) == 3 and hints[0]["severity"] == "later"
assert hints[1]["decision"] == "cut" and hints[2]["status"] == ""
assert scan({".peter/report.json": "{"})["peter"] == "unreadable_or_unknown"

files = dict.fromkeys(["node_modules/index.ts", ".env", "Secrets.swift", ".private/data.ts"], "import Stripe")
files["normal.py"] = "raise Exception('PRIVATE_MARKER')"
s = scan(files)
assert not s["signals"] and "PRIVATE_MARKER" not in str(s) and s["sources"] == {"py": 1}

# New v2.0 checks: npm + shadcn/ui + AI stack + testing
s = scan({
    "package.json": json.dumps({
        "dependencies": {
            "next": "15.0.0",
            "react": "19.0.0",
            "@radix-ui/react-dialog": "^1.1.0",
            "lucide-react": "^0.450.0",
            "motion": "^12.0.0",
            "openai": "^4.0.0",
            "@openuidev/react-ui": "^0.2.0",
        },
        "devDependencies": {
            "tailwindcss": "^4.0.0",
            "vitest": "^2.1.0",
            "@playwright/test": "^1.48.0",
        },
    }),
    "components.json": json.dumps({"style": "new-york", "rsc": True, "tsx": True, "iconLibrary": "lucide"}),
})
assert "next" in s["dependencies"]["npm"]
assert "tailwindcss" in s["dependencies"]["npm"]
ds = s["stack_profile"]["design_system"]
for expected in ("tailwindcss", "shadcn/ui", "@radix-ui", "lucide-react", "motion"):
    assert expected in ds, f"Missing {expected} in {ds}"
assert "openai" in s["stack_profile"]["ai_stack"]
assert "@openuidev/react-ui" in s["stack_profile"]["ai_stack"]
assert "vitest" in s["stack_profile"]["testing"]
assert "@playwright/test" in s["stack_profile"]["testing"]
assert s["stack_profile"]["shadcn"]["style"] == "new-york"

# New v2.0 checks: Package.swift + project.pbxproj targets
s = scan({
    "Package.swift": """
    let package = Package(
        name: "Demo",
        platforms: [.iOS(.v17), .macOS(.v15)],
        dependencies: [
            .package(url: "https://github.com/pointfreeco/swift-composable-architecture.git", from: "1.10.0")
        ]
    )
    """,
    "App.xcodeproj/project.pbxproj": "IPHONEOS_DEPLOYMENT_TARGET = 17.0;\nMACOSX_DEPLOYMENT_TARGET = 15.0;",
    "Tests/AppTests.swift": "import XCTest\nimport Testing\n",
})
assert "pointfreeco/swift-composable-architecture" in s["dependencies"]["swift"]
assert s["deployment_targets"]["iOS"] == ["17.0"]
assert s["deployment_targets"]["macOS"] == ["15.0"]
assert "XCTest" in s["stack_profile"]["testing"]
assert "Testing" in s["stack_profile"]["testing"]

# New v2.0 checks: pyproject.toml, Cargo.toml, pubspec.yaml
s = scan({
    "pyproject.toml": """
[project]
requires-python = ">=3.11"
dependencies = [
    "fastapi>=0.115",
    "pydantic[email]>=2.0",
]
[project.optional-dependencies]
dev = ["pytest>=8.0"]
""",
    "Cargo.toml": """
[dependencies]
serde = { version = "1.0", features = ["derive"] }
tokio = "1"
[dev-dependencies]
criterion = "0.5"
""",
    "pubspec.yaml": """
dependencies:
  flutter:
    sdk: flutter
  riverpod: ^2.5.0
dev_dependencies:
  flutter_test:
    sdk: flutter
""",
})
assert s["dependencies"]["python"] == ["fastapi", "pydantic", "pytest"]
assert s["deployment_targets"]["python"] == [">=3.11"]
assert s["dependencies"]["rust"] == ["criterion", "serde", "tokio"]
assert s["dependencies"]["dart"] == ["flutter_test", "riverpod"]
assert "pytest" in s["stack_profile"]["testing"]
assert "flutter_test" in s["stack_profile"]["testing"]

# New v2.0 checks: surfaces detection
s = scan({
    "Views/HomeView.swift": "import SwiftUI",
    "app/dashboard/page.tsx": "export default function Page() { return null }",
    "src/routes/+page.svelte": "<main />",
    "src/utils/helper.ts": "export const x = 1",
})
assert s["surfaces"] == ["Views/HomeView.swift", "app/dashboard/page.tsx", "src/routes/+page.svelte"]

# New v2.0 checks: agent_setup (secret-safe + symlink-safe)
s = scan(
    {
        "AGENTS.md": "# Instructions",
        ".agents/skills/peter/SKILL.md": "---\nname: peter\n---",
        ".private/evil/SKILL.md": "---\nname: evil\n---",
        ".mcp.json": json.dumps({
            "mcpServers": {
                "github": {
                    "command": "npx",
                    "args": ["-y", "server"],
                    "env": {"TOKEN": "SUPER_SECRET_TOKEN_123"},
                }
            }
        }),
    },
    symlinks={".agents/skills/evil": ".private/evil"},
)
assert s["agent_setup"]["instruction_files"] == ["AGENTS.md"]
assert s["agent_setup"]["installed_skills"] == [".agents/skills/peter"]
assert s["agent_setup"]["mcp_servers"] == ["github"]
assert "SUPER_SECRET_TOKEN_123" not in json.dumps(s)
assert "evil" not in json.dumps(s["agent_setup"])

print("OK: SwiftUI, Vue/Godot, Peter, manifests, surfaces, agent_setup, secrets")
