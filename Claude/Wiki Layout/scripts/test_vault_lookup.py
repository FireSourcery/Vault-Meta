"""How wiki_index.py and theme_figures.py find their vault. Run: python -I -B -m unittest discover -s "Meta/Claude/Wiki Layout/scripts" -p "test_*.py" """
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module  # dataclasses look their module up here
    spec.loader.exec_module(module)
    return module


class LookupCases:
    """The lookup order: argument, the vault the current folder is in, VAULT_ROOT_DIR, the script's vault."""
    module = None

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name).resolve()
        self.outside = self.tmp / "loose"
        self.outside.mkdir()

    def tearDown(self):
        self._tmp.cleanup()

    def vault(self, name: str) -> Path:
        root = self.tmp / name
        (root / "Meta").mkdir(parents=True)
        (root / "Meta" / "CLAUDE.md").write_text("# Meta\n", encoding="utf-8")
        return root

    def resolve(self, arg=None, cwd=None, env=None, script_dir=None):
        return self.module.resolve_vault(arg, cwd or self.outside, env or {}, script_dir or self.outside)

    def test_argument_wins(self):
        b = self.vault("B")
        self.assertEqual(self.resolve(str(self.tmp / "A"), cwd=b, env={"VAULT_ROOT_DIR": str(self.tmp / "C")}),
                         self.tmp / "A")

    def test_enclosing_vault_beats_env(self):
        b = self.vault("B")
        cwd = b / "Personal" / "wiki"
        cwd.mkdir(parents=True)
        self.assertEqual(self.resolve(cwd=cwd, env={"VAULT_ROOT_DIR": str(self.tmp / "C")}), b)

    def test_env_when_not_in_a_vault(self):
        self.assertEqual(self.resolve(env={"VAULT_ROOT_DIR": str(self.tmp / "C")}), self.tmp / "C")

    def test_vault_dir_alone_is_not_read(self):
        self.assertIsNone(self.resolve(env={"VAULT_DIR": str(self.tmp / "C")}))

    def test_empty_env_is_unset(self):
        self.assertIsNone(self.resolve(env={"VAULT_ROOT_DIR": ""}))

    def test_script_vault_last(self):
        d = self.vault("D")
        scripts = d / "Meta" / "vault-plugin" / "scripts"
        scripts.mkdir(parents=True)
        self.assertEqual(self.resolve(script_dir=scripts), d)

    def module_vault(self, name, settings=None):
        root = self.tmp / name
        (root / "wiki").mkdir(parents=True)
        (root / "CLAUDE.md").write_text("# m\n", encoding="utf-8")
        (root / ".claude").mkdir()
        text = settings if settings is not None else json.dumps({"env": {"VAULT_META_DIR": str(self.tmp / "Meta")}})
        (root / ".claude" / "settings.local.json").write_text(text, encoding="utf-8")
        return root

    def test_module_vault_marker_beats_env(self):
        mv = self.module_vault("Coding")
        self.assertEqual(self.resolve(cwd=mv / "wiki", env={"VAULT_ROOT_DIR": str(self.tmp / "C")}), mv)

    def test_meta_marker_reads_the_path(self):
        self.assertEqual(self.module.meta_marker(self.module_vault("Coding")), self.tmp / "Meta")

    def test_env_block_without_meta_dir_is_no_marker(self):
        mv = self.module_vault("Coding", json.dumps({"env": {"VAULT_ROOT_DIR": "x"}}))
        self.assertEqual(self.resolve(cwd=mv, env={"VAULT_ROOT_DIR": str(self.tmp / "C")}), self.tmp / "C")

    def test_malformed_settings_are_no_marker(self):
        mv = self.module_vault("Coding", "{not json")
        self.assertEqual(self.resolve(cwd=mv, env={"VAULT_ROOT_DIR": str(self.tmp / "C")}), self.tmp / "C")

    def test_deeply_nested_settings_are_no_marker(self):
        mv = self.module_vault("Coding", "[" * 100000)
        self.assertIsNone(self.module.meta_marker(mv))
        self.assertEqual(self.resolve(cwd=mv, env={"VAULT_ROOT_DIR": str(self.tmp / "C")}), self.tmp / "C")

    def test_bom_settings_are_read(self):
        mv = self.module_vault("Coding", "\ufeff" + json.dumps({"env": {"VAULT_META_DIR": "M"}}))
        self.assertEqual(self.module.meta_marker(mv), Path("M"))


class WikiIndexLookup(LookupCases, unittest.TestCase):
    module = load("wiki_index")


class ThemeFiguresLookup(LookupCases, unittest.TestCase):
    module = load("theme_figures")


if __name__ == "__main__":
    unittest.main()
