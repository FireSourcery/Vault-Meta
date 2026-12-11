"""Tests for scripts/default_vault.py. Run: python -I -m unittest discover -s tests"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "default_vault.py"
MARKERS = ("CLAUDE.md", "CLAUDE.local.md", ".claude/CLAUDE.md", ".git", "Meta/CLAUDE.md")


def mapped_above(path: Path) -> bool:
    """The same markers the hook looks for, checked here so the guard doesn't rely on the code under test."""
    return any((d / m).exists() for d in (path, *path.parents) for m in MARKERS)


class DefaultVault(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name).resolve()
        if mapped_above(self.tmp):
            self.skipTest(f"the temp folder {self.tmp} already sits under a guide, repository or vault")
        self.home = self.tmp / "home"
        self.project = self.tmp / "loose" / "nas"
        self.project.mkdir(parents=True)
        self.default = self.tmp / "vault" / "Personal"
        self.default.mkdir(parents=True)

    def tearDown(self):
        self._tmp.cleanup()

    def touch(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x\n", encoding="utf-8")

    def run_hook(self, cwd: Path, default=None, stdin=None, process_cwd=None, filing=None):
        env = {k: v for k, v in os.environ.items()
               if k not in ("VAULT_DEFAULT_DIR", "VAULT_DEFAULT_FILING", "CLAUDE_CONFIG_DIR")}
        env["CLAUDE_CONFIG_DIR"] = str(self.home / ".claude")
        if default is not None:
            env["VAULT_DEFAULT_DIR"] = str(default)
        if filing is not None:
            env["VAULT_DEFAULT_FILING"] = filing
        if stdin is None:
            stdin = json.dumps({"cwd": str(cwd), "hook_event_name": "SessionStart", "source": "startup"})
        return subprocess.run([sys.executable, "-I", str(SCRIPT)], input=stdin, capture_output=True,
                              text=True, env=env, cwd=process_cwd)

    def context(self, result) -> str:
        self.assertEqual(result.returncode, 0, result.stderr)
        out = json.loads(result.stdout)["hookSpecificOutput"]
        self.assertEqual(out["hookEventName"], "SessionStart")
        return out["additionalContext"]

    def assertSilent(self, result) -> None:
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")

    # ---------------------------------------------------------------- prints nothing

    def test_unset_prints_nothing(self):
        self.assertSilent(self.run_hook(self.project))

    def test_empty_prints_nothing(self):
        self.assertSilent(self.run_hook(self.project, default=""))

    def test_guide_in_folder_prints_nothing(self):
        for name in ("CLAUDE.md", "CLAUDE.local.md", ".claude/CLAUDE.md"):
            with self.subTest(name=name):
                folder = self.tmp / "guided" / name.replace("/", "_")
                self.touch(folder / name)
                self.assertSilent(self.run_hook(folder, default=self.default))

    def test_guide_in_parent_prints_nothing(self):
        self.touch(self.tmp / "loose" / "CLAUDE.md")
        self.assertSilent(self.run_hook(self.project, default=self.default))

    def test_git_folder_above_prints_nothing(self):
        (self.tmp / "loose" / ".git").mkdir()
        self.assertSilent(self.run_hook(self.project, default=self.default))

    def test_git_file_prints_nothing(self):
        self.touch(self.project / ".git")
        self.assertSilent(self.run_hook(self.project, default=self.default))

    def test_inside_vault_prints_nothing(self):
        self.touch(self.tmp / "loose" / "Meta" / "CLAUDE.md")
        self.assertSilent(self.run_hook(self.project, default=self.default))

    def test_missing_default_prints_nothing(self):
        self.assertSilent(self.run_hook(self.project, default=self.tmp / "nowhere"))

    def test_default_that_is_a_file_prints_nothing(self):
        afile = self.tmp / "afile.md"
        self.touch(afile)
        self.assertSilent(self.run_hook(self.project, default=afile))

    def test_invalid_cwd_exits_quietly(self):
        self.assertSilent(self.run_hook(self.project, default=self.default, stdin=json.dumps({"cwd": "\u0000bad"})))

    # ---------------------------------------------------------------- prints the context

    def test_unmapped_files_by_the_defaults_guide(self):
        text = self.context(self.run_hook(self.project, default=self.default))
        self.assertIn(str(self.default / "CLAUDE.md"), text)
        self.assertIn("as a session in that vault would", text)
        self.assertNotIn("Inbox", text)
        self.assertNotIn("Meta", text)

    def test_inbox_filing_queues_captures_in_the_inbox(self):
        text = self.context(self.run_hook(self.project, default=self.default, filing="inbox"))
        self.assertIn(str(self.default / "Inbox"), text)
        self.assertIn(str(self.default / "CLAUDE.md"), text)
        self.assertIn("A vault session files captures later", text)

    def test_filing_value_ignores_case_and_spaces(self):
        text = self.context(self.run_hook(self.project, default=self.default, filing=" Inbox "))
        self.assertIn(str(self.default / "Inbox"), text)

    def test_unknown_or_guide_filing_files_by_the_guide(self):
        for value in ("guide", "", "queue"):
            with self.subTest(value=value):
                text = self.context(self.run_hook(self.project, default=self.default, filing=value))
                self.assertNotIn("Inbox", text)
                self.assertIn(str(self.default / "CLAUDE.md"), text)

    def test_user_memory_does_not_count(self):
        self.touch(self.home / ".claude" / "CLAUDE.md")
        proj = self.home / "proj"
        proj.mkdir(parents=True)
        self.assertIn(str(self.default), self.context(self.run_hook(proj, default=self.default)))

    def test_meta_beside_default_is_named_for_its_shared_rules(self):
        meta = self.tmp / "vault" / "Meta" / "CLAUDE.md"
        self.touch(meta)
        text = self.context(self.run_hook(self.project, default=self.default))
        self.assertIn(f"the shared rules in `{meta}`", text)

    def test_meta_beside_default_is_named_for_its_inboxes_rules_when_queueing(self):
        meta = self.tmp / "vault" / "Meta" / "CLAUDE.md"
        self.touch(meta)
        text = self.context(self.run_hook(self.project, default=self.default, filing="inbox"))
        self.assertIn(f"the Inboxes rules in `{meta}`", text)

    # ---------------------------------------------------------------- finds Meta for a module vault

    def marker(self, content, folder=None, encoding="utf-8") -> None:
        """Write the default's .claude/settings.local.json with the given text (or JSON value)."""
        s = (folder or self.default) / ".claude" / "settings.local.json"
        s.parent.mkdir(parents=True, exist_ok=True)
        s.write_text(content if isinstance(content, str) else json.dumps(content), encoding=encoding)

    def test_meta_mapped_into_the_default_is_named(self):
        meta = self.tmp / "shared" / "Meta"; meta.mkdir(parents=True); (meta / "CLAUDE.md").write_text("#", encoding="utf-8")
        s = self.default / ".claude" / "settings.local.json"; s.parent.mkdir(parents=True, exist_ok=True)
        s.write_text(json.dumps({"env": {"VAULT_META_DIR": str(meta)}}), encoding="utf-8")
        self.assertIn(str(meta / "CLAUDE.md"), self.context(self.run_hook(self.project, default=self.default)))

    def test_meta_two_levels_up_is_named(self):
        # default = <root>/FireSourcery/Personal, with <root>/Meta/CLAUDE.md
        root = self.tmp / "root"
        deep = root / "FireSourcery" / "Personal"
        deep.mkdir(parents=True)
        self.touch(root / "Meta" / "CLAUDE.md")
        self.assertIn(str(root / "Meta" / "CLAUDE.md"), self.context(self.run_hook(self.project, default=deep)))

    def test_meta_in_the_default_itself_is_named(self):
        self.touch(self.default / "Meta" / "CLAUDE.md")
        text = self.context(self.run_hook(self.project, default=self.default))
        self.assertIn(f"the shared rules in `{self.default / 'Meta' / 'CLAUDE.md'}`", text)

    def test_the_nearest_meta_above_the_default_wins(self):
        outer = self.tmp / "outer"
        deep = outer / "mid" / "FireSourcery" / "Personal"
        deep.mkdir(parents=True)
        farther, nearer = outer / "Meta" / "CLAUDE.md", outer / "mid" / "Meta" / "CLAUDE.md"
        self.touch(farther)
        self.touch(nearer)
        text = self.context(self.run_hook(self.project, default=deep))
        self.assertIn(f"the shared rules in `{nearer}`", text)
        self.assertNotIn(str(farther), text)

    def test_mapped_meta_wins_over_meta_beside_the_default(self):
        beside = self.tmp / "vault" / "Meta" / "CLAUDE.md"
        self.touch(beside)
        mapped = self.tmp / "shared" / "Meta" / "CLAUDE.md"
        self.touch(mapped)
        self.marker({"env": {"VAULT_META_DIR": str(mapped.parent)}})
        text = self.context(self.run_hook(self.project, default=self.default))
        self.assertIn(f"the shared rules in `{mapped}`", text)
        self.assertNotIn(str(beside), text)

    def test_mapped_meta_is_named_for_inboxes_rules_when_queueing(self):
        mapped = self.tmp / "shared" / "Meta" / "CLAUDE.md"
        self.touch(mapped)
        self.marker({"env": {"VAULT_META_DIR": str(mapped.parent)}})
        text = self.context(self.run_hook(self.project, default=self.default, filing="inbox"))
        self.assertIn(f"the Inboxes rules in `{mapped}`", text)

    def test_marker_written_with_a_byte_order_mark_is_read(self):
        mapped = self.tmp / "shared" / "Meta" / "CLAUDE.md"
        self.touch(mapped)
        self.marker({"env": {"VAULT_META_DIR": str(mapped.parent)}}, encoding="utf-8-sig")
        self.assertIn(str(mapped), self.context(self.run_hook(self.project, default=self.default)))

    def test_an_unusable_marker_falls_back_to_meta_beside_the_default(self):
        beside = self.tmp / "vault" / "Meta" / "CLAUDE.md"
        self.touch(beside)
        cases = {
            "malformed": "{not json",
            "empty": "",
            "not an object": "[1, 2]",
            "no env": {"other": 1},
            "env not an object": {"env": "x"},
            "no value": {"env": {}},
            "blank value": {"env": {"VAULT_META_DIR": "  "}},
            "value not a string": {"env": {"VAULT_META_DIR": 7}},
            "nul in value": {"env": {"VAULT_META_DIR": "bad\u0000path"}},
            "folder without a guide": {"env": {"VAULT_META_DIR": str(self.tmp / "nowhere" / "Meta")}},
            "deeply nested": "[" * 100000,
        }
        for label, content in cases.items():
            with self.subTest(label=label):
                self.marker(content)
                self.assertIn(f"the shared rules in `{beside}`",
                              self.context(self.run_hook(self.project, default=self.default)))

    def test_a_marker_that_is_a_folder_is_ignored(self):
        beside = self.tmp / "vault" / "Meta" / "CLAUDE.md"
        self.touch(beside)
        (self.default / ".claude" / "settings.local.json").mkdir(parents=True)
        self.assertIn(f"the shared rules in `{beside}`",
                      self.context(self.run_hook(self.project, default=self.default)))

    def test_no_meta_anywhere_names_no_shared_rules(self):
        text = self.context(self.run_hook(self.project, default=self.default))
        self.assertNotIn("shared rules", text)

    def test_path_forms_name_the_same_folder(self):
        forms = [str(self.default), self.default.as_posix(), str(self.default) + os.sep]
        texts = {self.context(self.run_hook(self.project, default=f)) for f in forms}
        self.assertEqual(len(texts), 1, texts)

    def test_non_ascii_default_is_ascii_safe_json(self):
        default = self.tmp / "Persönlich"
        default.mkdir()
        result = self.run_hook(self.project, default=default)
        self.assertTrue(result.stdout.isascii(), result.stdout)
        self.assertIn("Persönlich", self.context(result))

    def test_non_ascii_session_folder_in_raw_utf8_gets_the_default(self):
        folder = self.tmp / "Jörg" / "nas"
        folder.mkdir(parents=True)
        env = {k: v for k, v in os.environ.items() if k not in ("VAULT_DEFAULT_DIR", "CLAUDE_CONFIG_DIR", "PYTHONUTF8")}
        env.update(CLAUDE_CONFIG_DIR=str(self.home / ".claude"), VAULT_DEFAULT_DIR=str(self.default))
        raw = json.dumps({"cwd": str(folder), "hook_event_name": "SessionStart"}, ensure_ascii=False).encode("utf-8")
        result = subprocess.run([sys.executable, "-I", str(SCRIPT)], input=raw, capture_output=True, env=env)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(str(self.default), json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"])

    def test_bad_stdin_falls_back_to_process_folder(self):
        result = self.run_hook(self.project, default=self.default, stdin="not json", process_cwd=self.project)
        self.assertIn(str(self.default), self.context(result))


if __name__ == "__main__":
    unittest.main()
