# 🚀 Morphe Patcher Suite v1.5.5-dev.8

An advanced, high-performance interactive CLI orchestration tool and REPL shell designed to streamline patching Android applications using **Morphe CLI** with robust optimizations (dataclasses, thread pools, conditional ETag requests, single-keypress navigation, smart app recognition/alias resolution, multi-word app name support, and intelligent mtime/size/jar module caching).

![Morphe Patcher](https://img.shields.io/badge/version-1.5.5--dev.8-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-green.svg)
![License](https://img.shields.io/badge/license-MIT-yellow.svg)
![Language](https://img.shields.io/badge/lang-en-orange.svg)

---

## ✨ Key Features

- **Interactive REPL Shell (`morphe`):** A dedicated, persistent terminal environment with built-in command auto-completion, colorized output, and rich interactive menus.
- **Absolute Folder Flexibility (`MORPHE_ROOT`):** Full support for the `MORPHE_ROOT` environment variable, enabling installation and execution across arbitrary external directories with automatic local fallback.
- **Categorized Help Menu (`help`):** Cleanly organized command reference grouped into logical sections (Patching & Core Operations, Status & Discovery, Updates & Maintenance, Configuration & Utilities) with icons and bilingual support.
- **Refined Status Color Scheme (`status`):** Polished ANSI color palette (bright cyan boxes, bright green updates and official support, warm amber warnings) for superior status readability.
- **Single-Keypress Navigation:** Instant keyboard response in interactive menus (`interactive`, `settings`, candidate selection, and confirmations) via raw terminal mode (`get_single_key`) without requiring Enter.
- **Built-in Update & Output Controls:** GitHub release updates check (`check-updates`) and configurable custom output directories (`output-dir`).
- **Pure Python Universal Split APK Merging:** Automatically combines split APK bundles (`.apkm`, `.xapk`, `.apks`) and architecture splits (`arm64-v8a`, etc.) into a truly universal multi-architecture APK without external dependencies like APKEditor.
- **Robust Java-Free Handling & Portability:** Graceful detection for environments lacking Java, cross-platform trash management, and bulletproof root path resolution.

---

## 📂 Directory Structure

```text
patcher/
├── patcher.py              # Core orchestrator script & REPL shell (v1.5.5)
├── .morphe/
│   ├── configs/
│   │   └── settings.json   # Persistent configuration & language preferences
│   ├── history/            # Command and patch execution history (JSONL)
│   └── reports/            # Patch reports (.json and .md, overwriting per app)
├── morphe/
│   └── morphe-desktop-*.jar # Morphe CLI engine
│   └── morphe-data/
│       ├── morphe.keystore # App signing keystore (ignored by git)
│       └── patched-apps.json
└── patched/                # Output directory for patched APKs & backups
```

---

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/zenox1312/morphe-patcher-cli.git
   cd morphe-patcher-cli
   ```

2. **Run the wrapper installer:**
   ```bash
   python3 patcher.py install-wrappers
   ```
   *This automatically sets up `~/.morphe_suite.zsh` and hooks it into your shell profiles (`.zshrc`, `.bashrc`, `.profile`).*

3. **Reload your shell configuration:**
   ```bash
   source ~/.zshrc  # or source ~/.bashrc
   ```

---

## 🎯 Usage & REPL Shell

Simply invoke the global `morphe` command from anywhere in your terminal to enter the interactive REPL shell:

```bash
morphe
```

### 📋 Complete REPL Command Reference

| Command | Description |
| :--- | :--- |
| `patch <app>` | Extract, patch, sign, backup and register target APKs (YouTube, Duolingo, etc.). |
| `update` | Fetch and update underlying Morphe patches (`.mpp`) and Morphe CLI. |
| `status` | Check for new stable app versions against indexed `.mpp` modules. |
| `check-updates` | Check for Morphe Patcher suite updates directly on GitHub. |
| `output-dir` | View or set custom output directory for patched APKs (`output-dir <path>` or `reset`). |
| `settings` | View or change UI language (`en` / `it`) via interactive single-keypress menu. |
| `verify <app>` | Verify signature and archive integrity of a patched APK (`apksigner` integration). |
| `reqs <app\|apk>` | Analyze APK requirements: min/target Android, CPU architecture, density verdict. |
| `mpp-health` | Run health check and verify integrity of `.mpp` modules and GitHub repos. |
| `history <app>` | Inspect past patch execution runs and flags. |
| `config` | Save, load, list, or delete custom patch configurations per app. |
| `search <name>` | Search package names and verify local `.mpp` module compatibility. |
| `list <name>` | List individual patches, options, and descriptions for an app. |
| `rollback <app>` | Roll back current patched APK with its backup version. |
| `download <app>` | Open APKMirror on the compatible target version. |
| `send [app...]` | Open PairDrop and select patched APKs in Finder/File Manager. |
| `clean` | Clean up temporary build caches or remove app artifacts and backups. |
| `interactive` | Launch guided interactive single-keypress menu for patching & configuration. |
| `help` | Display interactive command help and usage descriptions. |
| `exit` / `quit` | Exit the Morphe REPL shell. |

---

## 🔒 Security, Git & Policies

Sensitive files such as `morphe.keystore`, build caches (`.etag_cache.json`, `.mpp_cache.json`), logs, and output APKs are strictly excluded via `.gitignore` to ensure clean commits. For contribution guidelines, release workflows, and directory standards, see [RELEASE_POLICY.md](RELEASE_POLICY.md).

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
