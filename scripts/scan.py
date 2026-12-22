"""Read-only, offline starting points for Karen. No project imports or commands."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
import os
from pathlib import Path
import re
import stat
from urllib.parse import urlparse

SKIP = set("node_modules vendor Pods DerivedData Carthage dist build target venv __pycache__ Library Temp obj bin coverage".split())
MANIFESTS = set(
    "Package.swift Package.resolved project.pbxproj Podfile package.json components.json "
    "composer.json pyproject.toml requirements.txt Cargo.toml go.mod build.gradle build.gradle.kts "
    "project.godot pubspec.yaml manifest.json AndroidManifest.xml CMakeLists.txt Gemfile".split()
)
SOURCE = set(
    "swift m mm h kt java cs cpp gd rs py php go dart js jsx ts tsx vue svelte astro html css "
    "rb lua ex erl fs scala c zig unity tscn uproject csproj".split()
)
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
    "UI & Motion": "TailwindCSS RadixUI BaseUI ReactAria FramerMotion Lottie Rive GSAP ThreeJS Storybook LucideIcons PhosphorIcons",
    "KI": "OpenAI Anthropic FoundationModels AssistantUI OpenUI CopilotKit",
}
LOOKUP = {term.lower(): (group, term) for group, terms in SIGNALS.items() for term in terms.split()}
MATCH = re.compile(r"\b(?:" + "|".join(sorted(LOOKUP, key=len, reverse=True)) + r")\b", re.I | re.ASCII)

MAX_DEPS_PER_ECOSYSTEM = 120
MAX_SURFACES = 40
SENSITIVE_NAME = re.compile(r"secret|credential|privatekey|password|service.account", re.I)

INSTRUCTION_FILES = (
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    ".cursorrules",
    ".github/copilot-instructions.md",
)
SKILL_ROOTS = (
    ".agents/skills",
    ".codex/skills",
    ".claude/skills",
)
MCP_FILES = (
    ".mcp.json",
    "mcp.json",
    ".cursor/mcp.json",
)

SWIFT_TEST_IMPORT = re.compile(r"^\s*import\s+(XCTest|Testing)\b", re.M | re.ASCII)
SWIFT_PKG_URL = re.compile(r'\.package\s*\([^)]*?url\s*:\s*"([^"]+)"', re.S)
SWIFT_PLATFORM_VER = re.compile(
    r'\.(iOS|macOS|visionOS|watchOS|tvOS)\s*\(\s*(?:\.v([0-9]+(?:_[0-9]+)*)|"([0-9]+(?:\.[0-9]+)*)")\s*\)'
)
PBX_TARGET = re.compile(
    r'\b(IPHONEOS|MACOSX|XROS|WATCHOS|TVOS)_DEPLOYMENT_TARGET\s*=\s*"?([0-9]+(?:\.[0-9]+)*)"?\s*;'
)
PBX_MAP = {
    "IPHONEOS": "iOS",
    "MACOSX": "macOS",
    "XROS": "visionOS",
    "WATCHOS": "watchOS",
    "TVOS": "tvOS",
}
PEP508_NAME = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)")
TOML_SECTION = re.compile(r"^\s*\[([^\[\]]+)\]\s*$")
TOML_KEY = re.compile(r'^\s*"?([A-Za-z0-9][A-Za-z0-9._-]*)"?\s*=')
QUOTED_STR = re.compile(r'"([^"]+)"|\'([^\']+)\'')
GRADLE_DEP = re.compile(r'["\']([A-Za-z0-9._-]+:[A-Za-z0-9._-]+)(?::[^"\']*)?["\']')
GO_REQ_SINGLE = re.compile(r"^\s*require\s+([A-Za-z0-9./_-]+)\s+v?\S+")
GO_REQ_ENTRY = re.compile(r"^\s*([A-Za-z0-9./_-]+)\s+v?\S+")
PUBSPEC_KEY = re.compile(r"^  ([A-Za-z0-9_]+)\s*:")
WEB_SURFACE_EXT = {"tsx", "jsx", "ts", "js", "vue", "astro", "svelte"}


def _safe_regular(root: Path, rel: str) -> Path | None:
    """Resolve rel beneath root without traversing any symlink component."""
    cur = root
    parts = rel.split("/")
    for part in parts:
        if not part or part in (".", ".."):
            return None
        cur = cur / part
        try:
            if cur.is_symlink():
                return None
        except OSError:
            return None
    try:
        if not stat.S_ISREG(cur.stat().st_mode):
            return None
    except OSError:
        return None
    return cur


def _add_target(targets: dict, platform: str, version: str) -> None:
    ver = version.strip()
    if not ver:
        return
    targets.setdefault(platform, set()).add(ver)


def _swift_pkg_slug(raw_url: str) -> str:
    """Return a clean repo slug without credentials or query strings."""
    cleaned = raw_url.strip()
    if cleaned.startswith("git@") and ":" in cleaned:
        path = cleaned.split(":", 1)[1]
    else:
        parsed = urlparse(cleaned)
        path = parsed.path or ""
    path = path.strip("/")
    if path.endswith(".git"):
        path = path[:-4]
    parts = [p for p in path.split("/") if p]
    if len(parts) >= 2:
        return f"{parts[-2]}/{parts[-1]}"
    return parts[-1] if parts else ""


def _parse_package_json(content: str, deps: dict) -> None:
    try:
        data = json.loads(content)
    except ValueError:
        return
    if not isinstance(data, dict):
        return
    for section in ("dependencies", "devDependencies"):
        block = data.get(section)
        if isinstance(block, dict):
            for key in block.keys():
                if isinstance(key, str) and key.strip():
                    deps["npm"].add(key.strip()[:120])


def _parse_components_json(content: str) -> dict | None:
    try:
        data = json.loads(content)
    except ValueError:
        return None
    if not isinstance(data, dict):
        return None
    info = {}
    for key in ("style", "iconLibrary"):
        val = data.get(key)
        if isinstance(val, str) and val.strip():
            info[key] = val.strip()[:64]
    for key in ("rsc", "tsx"):
        val = data.get(key)
        if isinstance(val, bool):
            info[key] = val
    return info


def _parse_package_swift(content: str, deps: dict, targets: dict) -> None:
    for match in SWIFT_PKG_URL.finditer(content):
        slug = _swift_pkg_slug(match.group(1))
        if slug:
            deps["swift"].add(slug[:120])
    for match in SWIFT_PLATFORM_VER.finditer(content):
        platform = match.group(1)
        if match.group(2):
            parts = match.group(2).split("_")
            version = ".".join(parts) if len(parts) > 1 else f"{parts[0]}.0"
        else:
            version = match.group(3)
        _add_target(targets, platform, version)


def _parse_pbxproj(content: str, targets: dict) -> None:
    for match in PBX_TARGET.finditer(content):
        platform = PBX_MAP.get(match.group(1))
        if platform:
            _add_target(targets, platform, match.group(2))


def _extract_pep508(spec: str) -> str:
    spec = spec.strip()
    if not spec or spec.startswith(("-", "http://", "https://", "git+")):
        return ""
    match = PEP508_NAME.match(spec)
    return match.group(1) if match else ""


def _parse_pyproject_toml(content: str, deps: dict, targets: dict) -> None:
    section = ""
    in_array = False
    for raw_line in content.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line:
            continue
        sec_match = TOML_SECTION.match(line)
        if sec_match:
            section = sec_match.group(1).strip().lower()
            in_array = False
            continue
        if section == "project":
            req_py = re.match(r'^requires-python\s*=\s*["\']([^"\']+)["\']', line)
            if req_py:
                _add_target(targets, "python", req_py.group(1)[:32])
                continue
            if re.match(r"^dependencies\s*=\s*\[", line):
                in_array = "]" not in line
                for q in QUOTED_STR.finditer(line):
                    name = _extract_pep508(q.group(1) or q.group(2))
                    if name:
                        deps["python"].add(name[:100])
                continue
        if in_array:
            for q in QUOTED_STR.finditer(line):
                name = _extract_pep508(q.group(1) or q.group(2))
                if name:
                    deps["python"].add(name[:100])
            if "]" in line:
                in_array = False
            continue
        if section in ("project.optional-dependencies", "dependency-groups"):
            if "=" in line and "[" in line:
                in_array = "]" not in line
                rhs = line.split("=", 1)[1]
                for q in QUOTED_STR.finditer(rhs):
                    name = _extract_pep508(q.group(1) or q.group(2))
                    if name:
                        deps["python"].add(name[:100])
        elif section == "tool.poetry.dependencies" or (
            section.startswith("tool.poetry.group.") and section.endswith(".dependencies")
        ):
            key_match = TOML_KEY.match(line)
            if key_match:
                name = key_match.group(1)
                if name.lower() != "python":
                    deps["python"].add(name[:100])


def _parse_requirements_txt(content: str, deps: dict) -> None:
    for raw_line in content.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or line.startswith("-"):
            continue
        name = _extract_pep508(line)
        if name:
            deps["python"].add(name[:100])


def _parse_pubspec_yaml(content: str, deps: dict) -> None:
    in_section = False
    for raw_line in content.splitlines():
        stripped = raw_line.split("#", 1)[0].rstrip()
        if not stripped:
            continue
        if not raw_line[0].isspace():
            header = stripped.strip()
            in_section = header in ("dependencies:", "dev_dependencies:", "dependency_overrides:")
            continue
        if in_section:
            match = PUBSPEC_KEY.match(stripped)
            if match:
                pkg = match.group(1)
                if pkg not in ("flutter", "flutter_localizations", "sdk"):
                    deps["dart"].add(pkg[:100])


def _parse_cargo_toml(content: str, deps: dict) -> None:
    section = ""
    for raw_line in content.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line:
            continue
        sec_match = TOML_SECTION.match(line)
        if sec_match:
            section = sec_match.group(1).strip().lower()
            continue
        if section in ("dependencies", "dev-dependencies", "build-dependencies", "workspace.dependencies"):
            key_match = TOML_KEY.match(line)
            if key_match:
                deps["rust"].add(key_match.group(1)[:100])


def _parse_go_mod(content: str, deps: dict) -> None:
    in_block = False
    for raw_line in content.splitlines():
        line = raw_line.split("//", 1)[0].strip()
        if not line:
            continue
        if in_block:
            if line.startswith(")"):
                in_block = False
                continue
            match = GO_REQ_ENTRY.match(line)
            if match:
                deps["go"].add(match.group(1)[:120])
            continue
        if re.match(r"^require\s*\(", line):
            in_block = ")" not in line
            continue
        match = GO_REQ_SINGLE.match(line)
        if match:
            deps["go"].add(match.group(1)[:120])


def _parse_gradle(content: str, deps: dict) -> None:
    for line in content.splitlines():
        stripped = line.strip()
        if stripped.startswith("//") or stripped.startswith("*"):
            continue
        if not re.search(r"\b(implementation|api|compileOnly|runtimeOnly|testImplementation|androidTestImplementation|ksp|kapt)\b", stripped):
            continue
        for match in GRADLE_DEP.finditer(stripped):
            deps["gradle"].add(match.group(1)[:120])


def _is_surface(rel: str, name: str, ext: str) -> bool:
    stem = Path(name).stem
    lower_rel = rel.lower()
    if ext == "swift" and stem.endswith(("View", "Screen", "Sheet", "Scene")):
        return True
    if ext == "kt" and stem.endswith(("Screen", "Activity")):
        return True
    if ext == "dart" and (stem.endswith("_screen") or stem.endswith("_page")):
        return True
    if ext == "tscn":
        return True
    if ext in ("tsx", "jsx", "ts", "js") and stem == "page":
        return True
    if ext == "svelte" and stem == "+page":
        return True
    if ext in WEB_SURFACE_EXT:
        parts = lower_rel.split("/")
        if "pages" in parts and ext in ("tsx", "jsx", "vue", "astro"):
            return True
        if len(parts) >= 3 and "src" in parts:
            idx = parts.index("src")
            if idx + 1 < len(parts) and parts[idx + 1] == "routes" and ext in ("tsx", "jsx", "vue", "svelte"):
                return True
    return False


def _scan_agent_setup(root: Path, read_fn) -> dict:
    instruction_files = []
    for rel in INSTRUCTION_FILES:
        if _safe_regular(root, rel) is not None:
            instruction_files.append(rel)

    installed_skills = []
    for skill_root in SKILL_ROOTS:
        parts = skill_root.split("/")
        cur = root
        valid = True
        for part in parts:
            cur = cur / part
            try:
                if cur.is_symlink() or not cur.is_dir():
                    valid = False
                    break
            except OSError:
                valid = False
                break
        if not valid:
            continue
        try:
            entries = sorted(cur.iterdir(), key=lambda p: p.name)
        except OSError:
            continue
        for entry in entries:
            try:
                if entry.is_symlink() or not entry.is_dir():
                    continue
                skill_md = entry / "SKILL.md"
                if skill_md.is_symlink() or not stat.S_ISREG(skill_md.stat().st_mode):
                    continue
            except OSError:
                continue
            installed_skills.append(f"{skill_root}/{entry.name}")

    mcp_servers = set()
    for rel in MCP_FILES:
        path = _safe_regular(root, rel)
        if path is None:
            continue
        raw = read_fn(path)
        if not raw:
            continue
        try:
            data = json.loads(raw)
        except ValueError:
            continue
        if not isinstance(data, dict):
            continue
        for container_key in ("mcpServers", "servers"):
            container = data.get(container_key)
            if isinstance(container, dict):
                for server_name in container.keys():
                    if isinstance(server_name, str) and server_name.strip():
                        mcp_servers.add(server_name.strip()[:80])

    return {
        "instruction_files": sorted(instruction_files),
        "installed_skills": sorted(installed_skills),
        "mcp_servers": sorted(mcp_servers),
    }


def _build_stack_profile(
    manifests: list,
    deps: dict,
    targets: dict,
    signals: dict,
    shadcn_config: dict | None,
    swift_tests: set,
) -> dict:
    platforms = set()
    design_system = set()
    ai_stack = set()
    testing = set()

    for plat in ("iOS", "macOS", "visionOS", "watchOS", "tvOS"):
        if plat in targets:
            vers = sorted(targets[plat])
            platforms.add(f"{plat} ({vers[0]}+)")
    if not any(p.startswith(("iOS", "macOS", "visionOS", "watchOS", "tvOS")) for p in platforms):
        if any(k.startswith("Apple/") for k in signals):
            platforms.add("Apple")

    manifest_names = {Path(m).name for m in manifests}
    if any(k.startswith("Web/") for k in signals):
        platforms.add("Web")
    if "Mobile/react-native" in signals:
        platforms.add("React Native")
    if "Mobile/Flutter" in signals or "pubspec.yaml" in manifest_names:
        platforms.add("Flutter")
    if "Mobile/Compose" in signals or "AndroidManifest.xml" in manifest_names or "build.gradle" in manifest_names or "build.gradle.kts" in manifest_names:
        platforms.add("Android")
    if "Game/Godot" in signals or "project.godot" in manifest_names:
        platforms.add("Godot")
    if "Game/UnityEngine" in signals:
        platforms.add("Unity")
    if "Game/UnrealEngine" in signals:
        platforms.add("Unreal")
    if "pyproject.toml" in manifest_names or "requirements.txt" in manifest_names:
        platforms.add("Python")
    if "Cargo.toml" in manifest_names:
        platforms.add("Rust")
    if "go.mod" in manifest_names:
        platforms.add("Go")

    if shadcn_config is not None:
        design_system.add("shadcn/ui")
        if shadcn_config.get("iconLibrary"):
            design_system.add(shadcn_config["iconLibrary"])

    npm_deps = deps.get("npm", [])
    for pkg in npm_deps:
        low = pkg.lower()
        if low == "tailwindcss" or low.startswith("@tailwindcss/"):
            design_system.add("tailwindcss")
        elif low.startswith("@radix-ui/"):
            design_system.add("@radix-ui")
        elif low.startswith("@base-ui/") or low.startswith("@base-ui-components/"):
            design_system.add("@base-ui")
        elif low in ("react-aria", "react-aria-components") or low.startswith("@react-aria/"):
            design_system.add("react-aria")
        elif low == "framer-motion":
            design_system.add("framer-motion")
        elif low == "motion":
            design_system.add("motion")
        elif low in ("lucide-react", "lucide-vue-next", "lucide-svelte", "lucide"):
            design_system.add(low)
        elif low.startswith("@phosphor-icons/") or low == "phosphor-react":
            design_system.add("phosphor")
        elif low.startswith("@mui/"):
            design_system.add("mui")
        elif low.startswith("@chakra-ui/"):
            design_system.add("chakra-ui")
        elif low in ("daisyui", "reka-ui", "bits-ui", "gsap", "three", "lottie-react", "lottie-web"):
            design_system.add(low)
        elif low.startswith("@melt-ui/") or low.startswith("@ark-ui/") or low.startswith("@rive-app/") or low.startswith("@storybook/"):
            design_system.add(low.split("/")[0])

        if low in ("openai", "ai", "langchain", "llamaindex", "transformers") or low.startswith(
            ("@anthropic-ai/", "@ai-sdk/", "@openuidev/", "@assistant-ui/", "@copilotkit/", "@langchain/", "@google/genai", "@google/generative-ai")
        ):
            ai_stack.add(pkg)

        if low in ("vitest", "jest", "playwright", "@playwright/test", "cypress", "mocha") or low.startswith("@testing-library/"):
            testing.add(pkg)

    for pkg in deps.get("python", []):
        low = pkg.lower()
        if low in ("openai", "anthropic", "langchain", "llama-index", "transformers", "google-genai"):
            ai_stack.add(pkg)
        if low in ("pytest", "pytest-asyncio", "hypothesis"):
            testing.add(pkg)

    for pkg in deps.get("dart", []):
        low = pkg.lower()
        if low in ("flutter_test", "integration_test"):
            testing.add(pkg)

    if "Apple/SwiftUI" in signals:
        design_system.add("SwiftUI")
    if "Apple/UIKit" in signals:
        design_system.add("UIKit")
    if "Mobile/Compose" in signals:
        design_system.add("Jetpack Compose")
    if "Mobile/Flutter" in signals:
        design_system.add("Flutter Material")
    for sig in ("CoreML", "FoundationModels", "OpenAI", "Anthropic", "AssistantUI", "OpenUI", "CopilotKit"):
        if f"KI/{sig}" in signals or f"Weitere APIs/{sig}" in signals:
            ai_stack.add(sig)
    testing.update(swift_tests)

    profile = {
        "platforms": sorted(platforms),
        "design_system": sorted(design_system),
        "ai_stack": sorted(ai_stack),
        "testing": sorted(testing),
    }
    if shadcn_config:
        profile["shadcn"] = shadcn_config
    return profile


def scan(root):
    counts, skipped = Counter(), Counter()
    evidence = defaultdict(list)
    manifests = []
    deps_raw = defaultdict(set)
    targets_raw = defaultdict(set)
    surfaces = []
    shadcn_config = None
    swift_tests = set()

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
            if SENSITIVE_NAME.search(name):
                skipped["sensitive_name"] += 1
                continue
            rel = path.relative_to(root).as_posix()
            content = read(path)
            if not content:
                continue
            if name in MANIFESTS:
                manifests.append(rel)
                if name == "package.json":
                    _parse_package_json(content, deps_raw)
                elif name == "components.json":
                    parsed = _parse_components_json(content)
                    if parsed is not None:
                        shadcn_config = parsed
                elif name == "Package.swift":
                    _parse_package_swift(content, deps_raw, targets_raw)
                elif name == "project.pbxproj":
                    _parse_pbxproj(content, targets_raw)
                elif name == "pyproject.toml":
                    _parse_pyproject_toml(content, deps_raw, targets_raw)
                elif name == "requirements.txt":
                    _parse_requirements_txt(content, deps_raw)
                elif name == "pubspec.yaml":
                    _parse_pubspec_yaml(content, deps_raw)
                elif name == "Cargo.toml":
                    _parse_cargo_toml(content, deps_raw)
                elif name == "go.mod":
                    _parse_go_mod(content, deps_raw)
                elif name in ("build.gradle", "build.gradle.kts"):
                    _parse_gradle(content, deps_raw)
            else:
                counts[ext] += 1
                if _is_surface(rel, name, ext) and len(surfaces) < MAX_SURFACES:
                    surfaces.append(rel)
                if ext == "swift":
                    for tm in SWIFT_TEST_IMPORT.finditer(content):
                        swift_tests.add(tm.group(1))
            seen = set()
            for number, line in enumerate(content.splitlines(), 1):
                for match in MATCH.finditer(line):
                    group, term = LOOKUP[match[0].lower()]
                    key = f"{group}/{term}"
                    if key not in seen and len(evidence[key]) < 3:
                        evidence[key].append(f"{rel}:{number}")
                    seen.add(key)

    dependencies = {
        eco: sorted(values)[:MAX_DEPS_PER_ECOSYSTEM]
        for eco, values in sorted(deps_raw.items())
        if values
    }
    deployment_targets = {
        plat: sorted(values)
        for plat, values in sorted(targets_raw.items())
        if values
    }
    stack_profile = _build_stack_profile(manifests, dependencies, deployment_targets, evidence, shadcn_config, swift_tests)
    agent_setup = _scan_agent_setup(root, read)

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
    return dict(
        sources=counts,
        manifests=manifests,
        dependencies=dependencies,
        deployment_targets=deployment_targets,
        stack_profile=stack_profile,
        surfaces=sorted(surfaces),
        agent_setup=agent_setup,
        signals=evidence,
        skipped=skipped,
        peter=state,
        open_hints=hints,
        completed_cuts=cuts,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error("Projektordner fehlt")
    print(json.dumps(scan(args.root.resolve()), ensure_ascii=False, indent=2))
