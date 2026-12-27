# Morphe Patcher Suite

An advanced, interactive CLI orchestration tool and interactive REPL shell designed to streamline patching Android applications using **Morphe CLI** and **APKEditor**.

![Morphe Patcher](https://img.shields.io/badge/version-1.5.2-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-green.svg)
![License](https://img.shields.io/badge/license-MIT-yellow.svg)

---

## Features

- **Interactive REPL Shell:** A dedicated, persistent terminal environment (`morphe`) with built-in command auto-completion, colorized output, and interactive menus.
- **Single-Keypress Navigation:** Instant keyboard response in interactive menus (`interactive`, `settings`, candidate selection, and confirmations) via raw terminal mode (`get_single_key`) without requiring Enter.
- **Strict REPL Enforcement:** Direct command execution outside the REPL shell is safely restricted, enforcing interactive REPL usage for robust session integrity.
- **Multilingual Support (i18n):** Fully localized interface supporting English (`en`) and Italian (`it`), switchable on the fly via the `settings` menu and persisted in JSON configuration.
- **Robust Java-Free Handling:** Graceful detection and warning mechanisms for environments lacking Java, avoiding raw tracebacks or error log spam.
- **Automated Multi-Shell Integration:** Seamlessly configures shell wrappers across `zsh`, `bash`, and `profile` environments.
- **Smart Path Resolution:** Bulletproof absolute path and workspace root resolution (`ROOT` and `_MORPHE_PY`), independent of author-specific absolute paths.
- **Portability & Multi-Locale Support:** Dynamic resolution of downloads directories across English (`Downloads`) and Italian (`Scaricati`) locales, plus cross-platform trash management.
- **Comprehensive Test Suite:** Includes automated simulation tests verifying REPL rules, i18n, single-keypress UI, and path handling.
- **Secure by Default:** Comprehensive `.gitignore` protecting sensitive keystores (`*.keystore`), build caches, and logs.

---

## Directory Structure

```text
patcher/
├── patcher.py              # Core orchestrator script & REPL shell (v1.5.2)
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

## Installation & Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/morphe-patcher.git
   cd morphe-patcher
   ```

2. Run the wrapper installer:
   ```bash
   python3 patcher.py install-wrappers
   ```
   *This automatically sets up `~/.morphe_suite.zsh` and hooks it into your shell profiles (`.zshrc`, `.bashrc`, `.profile`).*

3. Reload your shell configuration:
   ```bash
   source ~/.zshrc  # or source ~/.bashrc
   ```

---

## Usage

Simply invoke the global `morphe` command from anywhere in your terminal to enter the interactive REPL shell:

```bash
morphe
```

### Available REPL Commands

| Command | Description |
| :--- | :--- |
| `patch` | Interactively select and patch target APKs (YouTube, YouTube Music, Reddit, Duolingo, etc.). |
| `update` | Fetch and update underlying Morphe patches (.mpp) and CLI binaries. |
| `status` | View system status, registered apps, Java availability, and configuration paths. |
| `settings` | Configure global settings, toggle UI language (`en` / `it`) via interactive menu. |
| `history` | Inspect past patch runs and command execution logs. |
| `clean` | Clean up temporary build caches and intermediate artifacts. |
| `help` | Display interactive command help and usage descriptions. |
| `exit` / `quit` | Exit the Morphe REPL shell. |

---

## Language Configuration

You can switch the UI language at any time within the REPL:
```text
morphe> settings
```
Select your preferred language (`English` or `Italian`), which is instantly saved to `~/.morphe/configs/settings.json`.

---

## Security & Git

Sensitive files such as `morphe.keystore`, build caches (`.etag_cache.json`, `.mpp_cache.json`), logs, and output APKs are strictly excluded via `.gitignore` to ensure clean commits.

---

## License

Distributed under the MIT License. See `LICENSE` for more information.
