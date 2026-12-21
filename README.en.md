![Karen · Project Scout](assets/banner.svg)

[Deutsch](README.md) · English

# Karen for Codex

Which calendar library fits your app? Is there a design kit for your platform? Karen looks at each feature, finds skills, repositories, components and examples, and compares them with what you already use.

## Install

You need Codex, Git and Python 3.9 or later. Use an unused destination.

```sh
git clone --branch v1.0.0 --depth 1 https://github.com/jahartmann/karen.git "${CODEX_HOME:-$HOME/.codex}/skills/karen"
```

Restart Codex, open a project and try this request.

> $karen Review this app and find tools for its calendar view and accessibility.

Karen highlights up to five recommendations with sources and trade-offs. Choose which skills to install. Changes to the app require separate approval.

## How it works

The offline scanner collects clues from filenames and source text. Run it separately from the cloned directory if you wish.

```sh
python3 -I -B scripts/scan.py /path/to/project
python3 -B tests/check.py
```

The scanner never runs project code. Output can contain local paths and finding titles. Hidden directories, many build folders and unknown file types are skipped. It reads up to 512 KiB per file. Examples can produce false positives.

Codex checks those clues, explores available test environments and searches the web with generic terms. The instructions exclude private project details from queries. Karen reports gaps when web or runtime access is missing.

[Peter](https://github.com/jahartmann/peter) is optional. Karen can read open findings and completed cuts from an existing `.peter/report.json`.

[Both skills at Noventra](https://noventra-apps.de/skills/) · [MIT license](LICENSE)
