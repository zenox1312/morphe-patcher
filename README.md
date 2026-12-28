# 🚀 Morphe Patcher Suite v1.5.3-dev.2

An advanced, high-performance interactive CLI orchestration tool and REPL shell designed to streamline patching Android applications using **Morphe CLI** and **APKEditor** with robust optimizations (dataclasses, thread pools, conditional ETag requests, and single-keypress navigation).

![Morphe Patcher](https://img.shields.io/badge/version-1.5.3--dev.2-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-green.svg)
![License](https://img.shields.io/badge/license-MIT-yellow.svg)
![Language](https://img.shields.io/badge/lang-en%20%7C%20it-orange.svg)

---

## ✨ Key Features

- **Interactive REPL Shell (`morphe`):** A dedicated, persistent terminal environment with built-in command auto-completion, colorized output, and rich interactive menus.
- **Single-Keypress Navigation:** Instant keyboard response in interactive menus (`interactive`, `settings`, candidate selection, and confirmations) via raw terminal mode (`get_single_key`) without requiring Enter.
- **Multilingual Support (i18n):** Fully localized interface supporting English (`en`) and Italian (`it`), switchable on the fly via the `settings` menu and persisted in JSON configuration.
- **New Update & Output Controls (`v1.5.3`):** Built-in GitHub release updates check (`check-updates`) and configurable custom output directories (`output-dir`).
- **Robust Java-Free Handling:** Graceful detection and warning mechanisms for environments lacking Java, avoiding raw tracebacks or error log spam.
- **Automated Multi-Shell Integration:** Seamlessly configures shell wrappers across `zsh`, `bash`, and `profile` environments.
- **Smart Path Resolution:** Bulletproof absolute path and workspace root resolution (`ROOT` and `_MORPHE_PY`), independent of author-specific absolute paths.
- **Portability & Multi-Locale Support:** Dynamic resolution of downloads directories across English (`Downloads`) and Italian (`Scaricati`) locales, plus cross-platform trash management.
- **Comprehensive Verification & Health:** Includes APK signature verification (`verify`), system requirements analysis (`reqs`), and module health checks (`mpp-health`).
- **Secure by Default:** Comprehensive `.gitignore` protecting sensitive keystores (`*.keystore`), build caches, and logs.

---

## 📂 Directory Structure

```text
patcher/
├── patcher.py              # Core orchestrator script & REPL shell (v1.5.3-dev.1)
├── .morphe/
│   ├── configs/
│   │   └── settings.json   # Persistent configuration & language preferences
│   └── history/            # Command and patch execution history (JSONL)
├── morphe/
│   ├── morphe-desktop-*.jar # Morphe CLI engine
│   ├── APKEditor-*.jar     # APKEditor utility
│   └── morphe-data/
│       ├── morphe.keystore # App signing keystore (ignored by git)
│       └── patched-apps.json
└── patched/                # Output directory for patched APKs & backups
```

---

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/zenox1312/morphe-patcher.git
   cd morphe-patcher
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
| `update` | Fetch and update underlying Morphe patches (`.mpp`), Morphe CLI, and APKEditor. |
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

## 🌐 Language Configuration (i18n)

You can switch the UI language (`en` / `it`) at any time within the REPL:
```text
morphe> settings
```
Select your preferred language via single-keypress navigation, which is instantly saved to `~/.morphe/configs/settings.json`.

---

## 🔒 Security & Git

Sensitive files such as `morphe.keystore`, build caches (`.etag_cache.json`, `.mpp_cache.json`), logs, and output APKs are strictly excluded via `.gitignore` to ensure clean commits.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
