import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

spec = importlib.util.spec_from_file_location("build_pack", Path(__file__).resolve().parents[1] / ".github/scripts/build_pack.py")
pack = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pack)


class BuildPackTest(unittest.TestCase):
    def test_backpack_manifest(self):
        path = "assets/gregtech/iis/pack-mods.txt"
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as archive:
            archive.writestr(path, b"forestry")
            archive.writestr("assets/gregtech/iis/original-machine-names.txt", b"existing")
            archive.writestr("other", b"unchanged")
        result = pack.include_backpacks(buf.getvalue())
        self.assertEqual(result, pack.include_backpacks(result))
        with zipfile.ZipFile(io.BytesIO(result)) as archive:
            self.assertEqual(archive.read(path).splitlines(), [b"forestry", b"adventurebackpack", b"backpack", b"vendingmachine"])
            self.assertEqual(archive.read("assets/gregtech/iis/original-machine-names.txt").splitlines(),
                             [b"existing", b"multimachine.vendingmachine", b"hatch.vendinguplink.me"])
            self.assertEqual(archive.read("other"), b"unchanged")

    def test_mod_overlay_inventory(self):
        release = pack.ROOT / "release"
        overlay = json.loads((release / "runtime-293.json").read_bytes())
        lock = json.loads((release / "runtime.lock.json").read_bytes())
        files = {row["path"]: row for row in lock["files"]}
        # 1.4.26 calls GTProxy.getRunnableUpdateManager(), absent from IIS GregTech iis.42.
        renderers = [path for path in files if path.startswith("mods/blockrenderer6343-")]
        self.assertEqual(renderers, ["mods/blockrenderer6343-1.4.25.jar"])
        self.assertEqual(files[renderers[0]]["side"], "both")
        for entry in overlay["overrides"]:
            previous = entry.pop("previous")
            self.assertEqual(files[entry["path"]], entry)
            if previous:
                self.assertNotIn(previous, files)
        for path in overlay["server_only"]:
            self.assertEqual(files[path]["side"], "server")
        for side in ("client", "server"):
            selected = [name for name, row in files.items() if row["side"] in ("both", side)]
            self.assertEqual(sum(name.startswith("mods/NotEnoughItems-") for name in selected), 1)
            self.assertEqual(sum(name.startswith("mods/coretweaks-") for name in selected), int(side == "client"))
            self.assertEqual(sum(name.startswith("mods/NEICustomDiagram-") for name in selected), int(side == "client"))

    def test_shared_core_checks_hash_and_both_archives(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "release").mkdir()
            name = "IdealIndustrialCoreMod-0.1.0.jar"
            jar = root / "raw/shared/mods" / name
            jar.parent.mkdir(parents=True)
            with zipfile.ZipFile(jar, "w") as z:
                z.writestr("mcmod.info", '[{"modid":"idealindustrialcore","version":"0.1.0"}]')
            data = jar.read_bytes()
            (root / "release/ideal-core.json").write_text(json.dumps({"file": name, "sha256": pack.digest(data)}))
            core = pack.shared_core(root)
            client, server = {}, {}
            pack.install_core(core, client, server)
            self.assertEqual(client[".minecraft/mods/" + name], server["mods/" + name])
            with self.assertRaises(ValueError):
                pack.install_core(core, client, server)
            with self.assertRaises(ValueError):
                pack.install_core(core, {".minecraft/mods/iis-orbit-1.0.jar": b""}, {})
            jar.write_bytes(data + b"x")
            with self.assertRaises(ValueError):
                pack.shared_core(root)

    def test_client_selection_matches_pinned_gtnh_reference(self):
        reference = json.loads((pack.ROOT / "release/gtnh-sides.json").read_text())
        for mod in reference["matched_files"]:
            with self.subTest(mod=mod["project"]):
                is_client = mod["file"].lower().startswith(pack.CLIENT_ONLY)
                self.assertEqual(is_client, mod["gtnh_side"] == "CLIENT")

    def test_archive_paths_cannot_escape(self):
        for path in ["../saves/world", "/etc/passwd", "C:/temp", "mods\\evil.jar", "mods/../../evil"]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                pack.safe_path(path)

    def test_versions_cannot_inject_commands_or_paths(self):
        for version in ["../v1", "v1;echo bad", "-rc1", "v1\nmalicious"]:
            with self.subTest(version=version), self.assertRaises(ValueError):
                pack.version_name(version)
        self.assertEqual(pack.version_name("v1.0.0-rc.1"), "v1.0.0-rc.1")

    def test_personal_state_cannot_be_runtime_content(self):
        lock = {"schema": 1, "sha256": "a" * 64, "files": [
            {"path": "saves/world/level.dat", "side": "both", "sha256": "b" * 64, "size": 1}]}
        with self.assertRaises(ValueError):
            pack.validate_lock(lock)

    def test_duplicate_case_insensitive_dependencies_are_rejected(self):
        lock = {"schema": 1, "sha256": "a" * 64, "files": [
            {"path": path, "side": "both", "sha256": "b" * 64, "size": 1}
            for path in ["mods/Mod.jar", "mods/mod.jar"]]}
        with self.assertRaises(ValueError):
            pack.validate_lock(lock)

    def test_archives_are_reproducible_and_scripts_executable(self):
        with tempfile.TemporaryDirectory() as tmp:
            first, second = Path(tmp) / "first.zip", Path(tmp) / "second.zip"
            pack.write_zip(first, {"start.sh": b"#!/bin/sh\n", "config/pack.cfg": b"enabled=true\n"})
            pack.write_zip(second, {"config/pack.cfg": b"enabled=true\n", "start.sh": b"#!/bin/sh\n"})
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with zipfile.ZipFile(first) as archive:
                self.assertEqual((archive.getinfo("start.sh").external_attr >> 16) & 0o777, 0o755)

    def test_iia_overlay_pack_ships_iis_machine_paths(self):
        overlay = pack.ROOT / "resourcepacks/IIA.zip"
        self.assertTrue(overlay.is_file(), "resourcepacks/IIA.zip must be committed")
        with zipfile.ZipFile(overlay) as archive:
            names = {name.replace("\\", "/") for name in archive.namelist()}
            self.assertIn("pack.mcmeta", names)
            for required in [
                "assets/gregtech/textures/blocks/iis/filter/OVERLAY_FRONT.png",
                "assets/gregtech/textures/blocks/iis/organic_replicator/OVERLAY_FRONT.png",
                "assets/gregtech/textures/blocks/iis/well/OVERLAY_FRONT.png",
                "assets/gregtech/textures/blocks/iis/primitive_digger/OVERLAY_FRONT.png",
                "assets/gregtech/textures/blocks/iis/primitive_miner/OVERLAY_FRONT.png",
                "assets/gregtech/textures/blocks/iconsets/MACHINE_CASING_PUMP_FILTER_LV.png",
                "assets/gregtech/textures/blocks/iconsets/OVERLAY_FRONT_PROCESSING_ARRAY.png",
            ]:
                self.assertIn(required, names)
            self.assertTrue(any("/materialicons/" in name and "toolHead" in name for name in names))

    def test_only_declared_resource_packs_ship(self):
        self.assertFalse(any(name.startswith("resourcepacks/") for name in pack.tracked_sources()))

    def test_resourcepack_overrides_replace_legacy_iia(self):
        overrides = json.loads((pack.ROOT / "release/resourcepack-overrides.json").read_text())
        self.assertIn("resourcepacks/IIA.Official.v1.19.1.zip", overrides["remove"])
        self.assertIn("resourcepacks/IIA.zip", overrides["from_repo"])
        pack.check()


if __name__ == "__main__":
    unittest.main()
