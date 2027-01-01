import sys
import unittest
from pathlib import Path

# Add root directory to path so we can import patcher
sys.path.insert(0, str(Path(__file__).parent.parent))

import patcher

class TestPatcherSimulations(unittest.TestCase):
    
    def test_parse_listing_simulation(self):
        # Simulation 1: Standard patch listing format with leading hyphens and descriptive text
        listing_data = """
Name: AdBlock Pro
Package name: com.example.adblock
Enabled: true
Compatible versions:
  - 1.0.0
  - 1.2.5 - stable
  - v2.0.1 (beta)

Name: DarkMode Enabler
Package name: com.example.darkmode
Enabled: true
Compatible packages: com.example.app1, com.example.app2
Compatible versions:
- 3.1.0
- 4.0.0 - latest
"""
        parsed = patcher.parse_listing(listing_data)
        
        self.assertIn("com.example.adblock", parsed)
        self.assertIn("com.example.app1", parsed)
        self.assertIn("com.example.app2", parsed)
        
        self.assertIn("1.0.0", parsed["com.example.adblock"]["versions"])
        self.assertIn("1.2.5", parsed["com.example.adblock"]["versions"])
        # Check that leading hyphen was correctly stripped
        for p, info in parsed.items():
            for v in info["versions"]:
                self.assertFalse(v.startswith("-"), f"Version string '{v}' starts with a hyphen!")

    def test_sort_versions_simulation(self):
        # Simulation 2: Version sorting with various formats
        versions = ["2.10.1", "1.9.0", "v2.2.0", "10.1.0", "1.2.3-beta"]
        sorted_vs = patcher.sort_versions(versions)
        self.assertTrue(len(sorted_vs) > 0)
        latest = patcher.latest_version(versions)
        self.assertIsNotNone(latest)

    def test_split_patch_args_simulation(self):
        # Simulation 3: Splitting patch arguments
        args = ["patchname", "--option", "val=1", "pkg.name:1.0.0"]
        entries, others = patcher.split_patch_args(args)
        self.assertIsInstance(entries, list)
        self.assertIsInstance(others, list)

    def test_android_and_abi_names_simulation(self):
        # Simulation 4: Android version & ABI formatting simulation
        self.assertEqual(patcher.android_name("30"), "Android 11")
        self.assertEqual(patcher.android_name("34"), "Android 14")
        self.assertEqual(patcher.abi_name("arm64-v8a"), "arm64-v8a (ARM 64-bit)")

    def test_asset_key_sorting(self):
        # Simulation 5: Asset key sorting (stable vs dev precedence)
        dev_asset = "morphe-patches-1.111.0-dev.7.mpp"
        stable_asset = "morphe-patches-1.111.0.mpp"
        self.assertLess(patcher.asset_key(dev_asset), patcher.asset_key(stable_asset))

    def test_app_aliases_and_fuzzy(self):
        # Simulation 6: APP_ALIASES and cache_fuzzy
        self.assertIn("yt", patcher.APP_ALIASES)
        self.assertIn("spotify", patcher.APP_ALIASES)
        self.assertEqual(patcher.APP_ALIASES["yt"][0], "com.google.android.youtube")
        
        # Test cache_fuzzy with mock cache or query
        fuzzy_res = patcher.cache_fuzzy("yt")
        self.assertIsInstance(fuzzy_res, list)

    def test_version_sorting_edge_cases(self):
        # Simulation 7: Version sorting edge cases
        versions = ["19.16.36", "19.20.33", "18.50.40", "19.16.36-beta", "19.16.36-rc.1"]
        sorted_v = patcher.sort_versions(versions)
        self.assertEqual(sorted_v[-1], "19.20.33")
        self.assertEqual(patcher.latest_version(versions), "19.20.33")

    def test_pick_pkg(self):
        # Simulation 8: Package picking
        pkgs = {"com.google.android.youtube", "com.spotify.music", "com.zhiliaoapp.musically"}
        self.assertEqual(patcher._pick_pkg(pkgs, "youtube"), "com.google.android.youtube")
        self.assertEqual(patcher._pick_pkg(pkgs, "com.spotify.music"), "com.spotify.music")
        self.assertIsNone(patcher._pick_pkg(pkgs, "nonexistent"))

    def test_merge_saved(self):
        # Simulation 9: Merge saved flags
        entries = [("-e", "Patch A")]
        others = ["--force"]
        saved = "-e \"Patch B\" --other-flag"
        merged_entries, merged_others = patcher.merge_saved(entries, others, saved)
        self.assertEqual(len(merged_entries), 2)
        self.assertIn("--force", merged_others)
        self.assertIn("--other-flag", merged_others)

    def test_config_and_registry_simulation(self, tmp_path=None):
        # Simulation 10: Config and registry simulation using temporary files
        import tempfile
        with tempfile.TemporaryDirectory() as tmpdir:
            tmppath = Path(tmpdir)
            orig_config_dir = patcher.CONFIG_DIR
            orig_reg = patcher.REG
            try:
                patcher.CONFIG_DIR = tmppath / "configs"
                patcher.REG = tmppath / "registro.txt"
                
                # Test config
                patcher.config_save("YouTube", ["-e", "Patch1"])
                loaded = patcher.config_load("YouTube")
                self.assertEqual(loaded, "-e Patch1")
                
                patcher.config_delete("YouTube")
                self.assertEqual(patcher.config_load("YouTube"), "")
                
                # Test registry
                row = {"app": "YouTube", "pkg": "com.google.android.youtube", "ver": "19.16.36", "mpp": "patches.mpp", "mode": "stabile", "flags": "-e Patch1"}
                patcher.reg_upsert(row)
                found = patcher.reg_find("YouTube")
                self.assertIsNotNone(found)
                self.assertEqual(found["ver"], "19.16.36")
                
                patcher.reg_remove("YouTube")
                self.assertIsNone(patcher.reg_find("YouTube"))
            finally:
                patcher.CONFIG_DIR = orig_config_dir
                patcher.REG = orig_reg

    def test_apk_parsing_on_copy(self):
        # Simulation 11: Safely copy all patched APKs and test metadata parsing (axml_info, apk_signer)
        apk_files = list(patcher.PATCHED.glob("*.apk"))
        if not apk_files:
            self.skipTest("No APKs found in patched directory")
        
        import tempfile, shutil
        for apk_path in apk_files:
            with tempfile.TemporaryDirectory() as tmpdir:
                copy_path = Path(tmpdir) / f"{apk_path.stem}_copy.apk"
                shutil.copyfile(apk_path, copy_path)
                
                orig_stat = apk_path.stat()
                
                try:
                    info = patcher.axml_info(copy_path)
                    self.assertIsInstance(info, dict)
                    print(f"Parsed {apk_path.name} info: package={info.get('package')}, version={info.get('versionName')}")
                except Exception as e:
                    self.fail(f"axml_info raised exception on {apk_path.name}: {e}")
                    
                signer = patcher.apk_signer(copy_path)
                self.assertIsInstance(signer, str)
                
                # Ensure original is pristine
                self.assertEqual(apk_path.stat().st_size, orig_stat.st_size)
                self.assertTrue(apk_path.is_file())

    def test_command_dispatching_variants(self):
        # Simulation 12: Test that direct command execution outside REPL is rejected (returns 1)
        rc_status = patcher.main(["status"])
        self.assertEqual(rc_status, 1)

        rc_invalid = patcher.main(["pcheck"])
        self.assertEqual(rc_invalid, 1)

        # Version and help flags still work outside REPL
        rc_ver = patcher.main(["--version"])
        self.assertEqual(rc_ver, 0)

    def test_report_generation_and_mpp_health(self):
        # Simulation 13: Test generate_patch_report and cmd_mpp_health
        import tempfile, json
        with tempfile.TemporaryDirectory() as tmpdir:
            tmppath = Path(tmpdir)
            orig_patched = patcher.PATCHED
            orig_mppdir = patcher.MPPDIR
            orig_reports_dir = patcher.REPORTS_DIR
            try:
                patcher.PATCHED = tmppath / "patched"
                patcher.MPPDIR = tmppath / "mpp"
                patcher.REPORTS_DIR = tmppath / "reports"
                patcher.MPPDIR.mkdir(parents=True, exist_ok=True)
                
                # Test report generation
                patcher.generate_patch_report("TestApp", "com.test.app", "1.0.0", "patches.mpp", "stabile", ["Patch 1"], True, None)
                json_rep = patcher.REPORTS_DIR / "report_TestApp.json"
                md_rep = patcher.REPORTS_DIR / "report_TestApp.md"
                self.assertTrue(json_rep.is_file())
                self.assertTrue(md_rep.is_file())
                
                content = json.loads(json_rep.read_text(encoding="utf-8"))
                self.assertEqual(content["app"], "TestApp")
                self.assertTrue(content["success"])
                
                # Test MPP health command
                rc = patcher.cmd_mpp_health([])
                self.assertIn(rc, (0, 1))
            finally:
                patcher.PATCHED = orig_patched
                patcher.MPPDIR = orig_mppdir
                patcher.REPORTS_DIR = orig_reports_dir

    def test_parse_app_and_args(self):
        # Simulation 14: Test multi-word app resolution
        app, rest = patcher.parse_app_and_args(["youtube", "music", "--force"])
        self.assertEqual(app, "Youtube Music")
        self.assertEqual(rest, ["--force"])

        app2, rest2 = patcher.parse_app_and_args(["google", "photos"])
        self.assertEqual(app2, "Google Photos")
        self.assertEqual(rest2, [])

        app3, rest3 = patcher.parse_app_and_args(["spotify", "-e", "patch1"])
        self.assertEqual(app3, "Spotify")
        self.assertEqual(rest3, ["-e", "patch1"])

if __name__ == "__main__":
    unittest.main()
