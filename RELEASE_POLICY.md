# Morphe Patcher - Release & Directory Policies

This document outlines the mandatory architectural policies and release workflows for the Morphe Patcher repository (`zenox1312/morphe-patcher-cli`).

## 1. GitHub Release & Asset Policy

When creating a new release or version bump (e.g., `v1.5.5-dev.6`), adhere strictly to the following standards:
- **API Automation**: Create GitHub Releases programmatically via the GitHub REST API (`https://api.github.com/repos/zenox1312/morphe-patcher-cli/releases`).
- **Release Notes Structure**: Must feature an exact `## Release Notes` header, followed by flat, descriptive bullet points summarizing features, improvements, and bug fixes (matching historical release formatting). Release names must match the tag name directly (e.g., `v1.5.5-dev.6`).
- **Mandatory Asset Attachment**: The core executable script `patcher.py` must **always** be attached as a binary/source release asset to the GitHub release.
- **Pre-release Flag**: Set `prerelease: true` for any development version (`-dev` suffix).

## 2. Directory Structure & Artifact Segregation

- **`patched/` Directory**: Must contain **ONLY** successfully patched APK files and the `backup/` subfolder. No report files, JSON summaries, or Markdown logs are permitted here.
- **`.morphe/reports/` Directory**: Dedicated exclusively to patch execution reports (`report_{app}.json` and `report_{app}.md`). Reports overwrite previous runs per app to prevent clutter.
