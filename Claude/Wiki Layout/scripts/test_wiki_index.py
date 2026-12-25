"""Tests for wiki_index.py. Run: python -I -B -m unittest discover -s "Meta/Claude/Wiki Layout/scripts" -p "test_wiki_index.py" """
import contextlib
import importlib.util
import io
import json
import os
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

import wiki_index
import wiki_index as wi

SCRIPTS = Path(__file__).resolve().parent


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module  # dataclasses look their module up here
    spec.loader.exec_module(module)
    return module


theme_figures = load("theme_figures")

CFG = {
    "wikis": ["wiki", "Motor/wiki", "Team/Vault/wiki"],
    "index": {
        "collections": ["sources/X"],
        "names": {"Team/Vault/wiki": "Dev Team"},
        "sections": [
            {"title": "Concepts", "types": ["concept"]},
            {"title": "Entities", "types": ["person", "tool"]},
            {"title": "Sources", "types": ["source"]},
        ],
    },
}


def page(type_, description=None, extra=""):
    lines = ["---", f"type: {type_}"]
    if description is not None:
        lines.append(f"description: {description}")
    return "\n".join(lines) + "\n" + extra + "---\n\n# Title\n"


class Vault:
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def add(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="")
        return p

    def read(self, rel):
        return (self.root / rel).read_text(encoding="utf-8")

    def exists(self, rel):
        return (self.root / rel).exists()


def motor(report):
    return next(w for w in report["wikis"] if w["wiki"] == "Motor/wiki")


class TestNames(unittest.TestCase):
    def test_name_from_the_wiki_folder(self):
        self.assertEqual(wi.index_name("wiki"), "Wiki")
        self.assertEqual(wi.index_name("Motor/wiki"), "Motor")

    def test_name_from_the_settings(self):
        self.assertEqual(wi.index_name("Team/Vault/wiki", {"Team/Vault/wiki": "Dev Team"}), "Dev Team")

    def test_named_wiki_writes_its_named_index(self):
        v = Vault()
        self.addCleanup(v.tmp.cleanup)
        v.add("Team/Vault/wiki/decisions/Ship it.md", page("decision", "we ship"))
        wi.run(v.root, CFG, apply=True, today="2026-12-05")
        self.assertTrue(v.exists("Team/Vault/wiki/Dev Team index.md"))
        self.assertFalse(v.exists("Team/Vault/wiki/Vault index.md"))


class TestFrontmatter(unittest.TestCase):
    def test_double_quoted_with_escapes(self):
        fm = wi.frontmatter('---\ndescription: "A \\"quoted\\" word, and C:\\\\path"\n---\n')
        self.assertEqual(fm["description"], 'A "quoted" word, and C:\\path')

    def test_single_quoted_with_doubled_quote(self):
        fm = wi.frontmatter("---\ndescription: 'it''s fine'\n---\n")
        self.assertEqual(fm["description"], "it's fine")

    def test_folded_block(self):
        fm = wi.frontmatter("---\ndescription: >-\n  first line\n  second line\ntype: concept\n---\n")
        self.assertEqual(fm["description"], "first line second line")
        self.assertEqual(fm["type"], "concept")

    def test_crlf_and_empty_value(self):
        fm = wi.frontmatter("---\r\ntype: source\r\ndescription:\r\n---\r\n")
        self.assertEqual(fm["type"], "source")
        self.assertIsNone(fm["description"])

    def test_no_frontmatter(self):
        self.assertEqual(wi.frontmatter("# Just a heading\n"), {})


class TestIndex(unittest.TestCase):
    def setUp(self):
        self.v = Vault()
        self.addCleanup(self.v.tmp.cleanup)
        self.v.add("Motor/wiki/concepts/Zeta.md", page("concept", "the last letter"))
        self.v.add("Motor/wiki/concepts/alpha.md", page("concept", "the first letter"))
        self.v.add("Motor/wiki/entities/Smith.md", page("person", "wrote the observer note"))
        self.v.add("Motor/wiki/sources/AN12235.md", page("source"))
        self.v.add("Motor/wiki/Motor Dashboard.md", page("dashboard", "the Base view"))
        self.v.add("Motor/wiki/figures/cover.svg", "<svg/>")

    def index(self):
        return self.v.read("Motor/wiki/Motor index.md")

    def test_sections_in_configured_order_and_pages_sorted(self):
        wi.run(self.v.root, CFG, apply=True, today="2026-12-05")
        text = self.index()
        self.assertLess(text.index("## Concepts (2)"), text.index("## Entities (1)"))
        self.assertLess(text.index("## Entities (1)"), text.index("## Sources (1)"))
        self.assertLess(text.index("[[alpha]]"), text.index("[[Zeta]]"))
        self.assertIn("- [[alpha]]: the first letter", text)

    def test_links_its_dashboard(self):
        wi.run(self.v.root, CFG, apply=True, today="2026-12-05")
        self.assertIn("[[Motor Dashboard]] shows the same pages as Bases", self.index())

    def test_entities_show_their_type(self):
        wi.run(self.v.root, CFG, apply=True, today="2026-12-05")
        self.assertIn("- [[Smith]] (person): wrote the observer note", self.index())

    def test_page_without_description_is_listed_and_reported(self):
        report = wi.run(self.v.root, CFG, apply=True, today="2026-12-05")
        self.assertIn("- [[AN12235]]: (no description)", self.index())
        self.assertEqual(motor(report)["no_description"], ["Motor/wiki/sources/AN12235.md"])

    def test_unknown_type_goes_to_other(self):
        self.v.add("Motor/wiki/analyses/Odd.md", page("meeting", "not a wiki type"))
        wi.run(self.v.root, CFG, apply=True, today="2026-12-05")
        text = self.index()
        self.assertIn("## Other (1)", text)
        self.assertIn("- [[Odd]] (meeting): not a wiki type", text)

    def test_dashboards_and_indexes_are_left_out(self):
        wi.run(self.v.root, CFG, apply=True, today="2026-12-05")
        wi.run(self.v.root, CFG, apply=True, today="2026-12-05")
        text = self.index()
        self.assertNotIn("- [[Motor Dashboard]]", text)
        self.assertNotIn("- [[Motor index]]", text)

    def test_collections_are_counted_not_listed(self):
        self.v.add("wiki/sources/X/Post one.md", page("source", "a saved post"))
        self.v.add("wiki/sources/X/Post two.md", page("source", "another"))
        self.v.add("wiki/concepts/Idea.md", page("concept", "an idea"))
        wi.run(self.v.root, CFG, apply=True, today="2026-12-05")
        text = self.v.read("wiki/Wiki index.md")
        self.assertNotIn("Post one", text)
        self.assertIn("`sources/X/`: 2 pages", text)
        self.assertIn("- [[Idea]]: an idea", text)

    def test_collections_outside_the_wiki(self):
        self.v.add("Media/X/Post one.md", page("source", "a saved post"))
        self.v.add("Media/X/List/Post two.md", page("source", "another"))
        self.v.add("Media/X/X.explorer.md", page("dashboard"))
        self.v.add("wiki/concepts/Idea.md", page("concept", "an idea"))
        cfg = {**CFG, "index": {**CFG["index"], "outside": {"wiki": ["Media/X", "Media/Gone"]}}}
        report = wi.run(self.v.root, cfg, apply=True, today="2026-12-05")
        text = self.v.read("wiki/Wiki index.md")
        self.assertIn("`Media/X/`, outside this wiki: 2 pages", text)
        self.assertNotIn("Media/Gone", text)
        self.assertNotIn("Post one", text)
        self.assertNotIn("Media/X", self.index())  # another wiki's index doesn't name it
        self.assertEqual(report["wikis"][0]["pages"], 1)

    def test_dry_run_writes_nothing(self):
        report = wi.run(self.v.root, CFG, apply=False, today="2026-12-05")
        self.assertFalse(self.v.exists("Motor/wiki/Motor index.md"))
        self.assertEqual(motor(report)["status"], "would write")

    def test_second_run_changes_nothing(self):
        wi.run(self.v.root, CFG, apply=True, today="2026-12-05")
        first = self.index()
        report = wi.run(self.v.root, CFG, apply=True, today="2026-12-09")
        self.assertEqual(self.index(), first)
        self.assertEqual(motor(report)["status"], "unchanged")

    def test_keeps_the_created_date(self):
        wi.run(self.v.root, CFG, apply=True, today="2026-12-05")
        self.v.add("Motor/wiki/concepts/Beta.md", page("concept", "a new page"))
        wi.run(self.v.root, CFG, apply=True, today="2026-12-09")
        text = self.index()
        self.assertIn("created: 2026-12-05", text)
        self.assertIn("[[Beta]]", text)

    def test_index_is_an_index_note(self):
        wi.run(self.v.root, CFG, apply=True, today="2026-12-05")
        fm = wi.frontmatter(self.index())
        self.assertEqual(fm["type"], "index")
        self.assertTrue(fm["description"])

    def test_missing_wiki_is_skipped(self):
        cfg = dict(CFG, wikis=["Gone/wiki", "Motor/wiki"])
        report = wi.run(self.v.root, cfg, apply=True, today="2026-12-05")
        gone = next(w for w in report["wikis"] if w["wiki"] == "Gone/wiki")
        self.assertEqual(gone["status"], "missing")
        self.assertTrue(self.v.exists("Motor/wiki/Motor index.md"))


def small(max_kb):
    return dict(CFG, index=dict(CFG["index"], max_kb=max_kb))


class TestSplit(unittest.TestCase):
    def setUp(self):
        self.v = Vault()
        self.addCleanup(self.v.tmp.cleanup)
        long = "a description long enough to fill the index quickly " * 3
        for letter in "ABCDEFGHIJ":
            for i in range(4):
                self.v.add(f"Motor/wiki/entities/{letter}{i} Person.md", page("person", long))
        for i in range(3):
            self.v.add(f"Motor/wiki/concepts/Concept {i}.md", page("concept", "short"))

    def test_small_index_stays_one_file(self):
        report = wi.run(self.v.root, small(400), apply=True, today="2026-12-05")
        self.assertFalse(motor(report)["split"])
        self.assertEqual(motor(report)["files"], ["Motor index.md"])

    def test_large_index_splits_by_kind_then_letter(self):
        report = wi.run(self.v.root, small(4), apply=True, today="2026-12-05")
        m = motor(report)
        self.assertTrue(m["split"])
        self.assertIn("Motor index - Concepts.md", m["files"])
        entity_parts = [f for f in m["files"] if f.startswith("Motor index - Entities (")]
        self.assertGreater(len(entity_parts), 1)
        main = self.v.read("Motor/wiki/Motor index.md")
        self.assertIn("## Parts", main)
        self.assertIn("- [[Motor index - Concepts]]: 3 pages", main)
        self.assertNotIn("A0 Person", main)

    def test_every_page_is_in_exactly_one_part(self):
        report = wi.run(self.v.root, small(4), apply=True, today="2026-12-05")
        listed = []
        for f in motor(report)["files"]:
            if f != "Motor index.md":
                listed += [l for l in self.v.read(f"Motor/wiki/{f}").splitlines() if l.startswith("- [[")]
        self.assertEqual(len(listed), 43)
        self.assertEqual(len(set(listed)), 43)

    def test_parts_stay_within_the_limit(self):
        report = wi.run(self.v.root, small(4), apply=True, today="2026-12-05")
        for f in motor(report)["files"]:
            self.assertLessEqual(len(self.v.read(f"Motor/wiki/{f}").encode("utf-8")), 4 * 1024, f)

    def test_parts_link_back_and_are_index_notes(self):
        wi.run(self.v.root, small(4), apply=True, today="2026-12-05")
        part = self.v.read("Motor/wiki/Motor index - Concepts.md")
        self.assertIn("Part of [[Motor index]]", part)
        self.assertEqual(wi.frontmatter(part)["type"], "index")

    def test_parts_are_not_listed_as_pages(self):
        wi.run(self.v.root, small(4), apply=True, today="2026-12-05")
        report = wi.run(self.v.root, small(4), apply=True, today="2026-12-05")
        self.assertEqual(motor(report)["pages"], 43)
        self.assertEqual(motor(report)["status"], "unchanged")

    def test_stale_parts_are_reported_and_pruned_only_on_request(self):
        wi.run(self.v.root, small(4), apply=True, today="2026-12-05")
        report = wi.run(self.v.root, small(400), apply=True, today="2026-12-05")
        stale = motor(report)["stale"]
        self.assertIn("Motor index - Concepts.md", stale)
        self.assertTrue(self.v.exists("Motor/wiki/Motor index - Concepts.md"))
        report = wi.run(self.v.root, small(400), apply=True, prune=True, today="2026-12-05")
        self.assertFalse(self.v.exists("Motor/wiki/Motor index - Concepts.md"))

    def test_letter_labels(self):
        self.assertEqual(wi._letter("Émile"), "E")
        self.assertEqual(wi._letter("3-regular graph"), "Other")
        self.assertEqual(wi._letter("深圳"), "Other")
        self.assertEqual(wi._label(["Other", "A", "B", "F"]), "Other, A–F")
        self.assertEqual(wi._label(["M"]), "M")
        self.assertEqual(wi._label(["S", "T", "Z"]), "S–Z")

    def test_other_bucket_comes_first(self):
        self.v.add("Motor/wiki/entities/9 Volt.md", page("person", "a number first " * 8))
        self.v.add("Motor/wiki/entities/深圳 Person.md", page("person", "another script " * 8))
        wi.run(self.v.root, small(4), apply=True, today="2026-12-05")
        main = self.v.read("Motor/wiki/Motor index.md")
        listed = [l for l in main.splitlines() if l.startswith("- [[Motor index - Entities (")]
        self.assertTrue(listed[0].startswith("- [[Motor index - Entities (Other"), listed)
        first = self.v.read("Motor/wiki/" + listed[0][4:listed[0].index("]]")] + ".md")
        self.assertIn("[[9 Volt]]", first)
        self.assertIn("[[深圳 Person]]", first)

    def test_a_handwritten_note_is_never_pruned(self):
        self.v.add("Motor/wiki/Motor index - Notes.md", page("note", "mine"))
        report = wi.run(self.v.root, small(400), apply=True, prune=True, today="2026-12-05")
        self.assertNotIn("Motor index - Notes.md", motor(report)["stale"])
        self.assertTrue(self.v.exists("Motor/wiki/Motor index - Notes.md"))


class TestFolderIndexes(unittest.TestCase):
    """A wiki whose folder holds an .index.md gets one index per folder, as needed."""

    def setUp(self):
        self.v = Vault()
        self.addCleanup(self.v.tmp.cleanup)
        self.v.add("Motor/wiki/.index.md", "---\nname: Drives\n---\n")
        self.v.add("Motor/wiki/concepts/Torque.md", page("concept", "a turning force"))
        self.v.add("Motor/wiki/Motor overview.md", page("synthesis", "the whole module"))
        self.long = "a description long enough to fill the index quickly " * 3

    def run_index(self, max_kb=400, **kw):
        return motor(wi.run(self.v.root, small(max_kb), apply=True, **{"today": "2026-12-24", **kw}))

    def fill(self, folder, type_, n, domain=None, prefix="Page"):
        extra = f'domain:\n  - "[[{domain}.domain]]"\n' if domain else "domain: []\n"
        for i in range(n):
            self.v.add(f"Motor/wiki/{folder}/{prefix} {i:02}.md", page(type_, self.long, extra))

    def test_a_small_wiki_has_one_index_at_its_root(self):
        report = self.run_index()
        self.assertEqual(report["files"], [".index.md"])
        self.assertIn("- [[Torque]]: a turning force", self.v.read("Motor/wiki/.index.md"))
        self.assertFalse(self.v.exists("Motor/wiki/Motor index.md"))

    def test_originals_are_not_pages(self):
        self.v.add("Motor/wiki/_raw/Mail/2026-11-03 Letter.md", "A record, kept as it came.\n")
        self.v.add("Motor/wiki/_raw/Typed.md", page("source", "an original that has frontmatter"))
        report = self.run_index()
        text = self.v.read("Motor/wiki/.index.md")
        self.assertNotIn("Letter", text)
        self.assertNotIn("Typed", text)
        self.assertEqual(report["pages"], 2)
        self.assertEqual(report["no_description"], [])

    def test_a_folder_marked_with_an_underscore_is_left_out_at_any_depth(self):
        self.v.add("Motor/wiki/sources/_staging/Half done.md", page("source", "not a page yet"))
        self.run_index()
        self.assertNotIn("Half done", self.v.read("Motor/wiki/.index.md"))

    def test_a_page_named_with_an_underscore_is_still_a_page(self):
        self.v.add("Motor/wiki/concepts/_start.md", page("concept", "a symbol's page"))
        self.run_index()
        self.assertIn("- [[_start]]: a symbol's page", self.v.read("Motor/wiki/.index.md"))

    def test_the_schema_is_not_a_page(self):
        self.v.add("Motor/wiki/SCHEMA.md", page("schema", "what each folder holds"))
        report = self.run_index()
        self.assertNotIn("SCHEMA", self.v.read("Motor/wiki/.index.md"))
        self.assertEqual(report["pages"], 2)

    def test_a_wiki_without_the_file_keeps_its_named_index(self):
        (self.v.root / "Motor/wiki/.index.md").unlink()
        self.assertEqual(self.run_index()["files"], ["Motor index.md"])

    def test_the_name_comes_from_the_frontmatter(self):
        self.assertEqual(self.run_index()["name"], "Drives")
        self.assertIn("# Drives index", self.v.read("Motor/wiki/.index.md"))

    def test_without_a_name_the_settings_or_the_folder_name_it(self):
        self.v.add("Motor/wiki/.index.md", "")
        self.assertEqual(self.run_index()["name"], "Motor")

    def test_properties_the_script_does_not_write_are_kept(self):
        self.v.add("Motor/wiki/.index.md", "---\nname: Drives\ntype: index\nreaders:\n  - Claude\n  - tools\n---\nold body\n")
        self.run_index()
        text = self.v.read("Motor/wiki/.index.md")
        self.assertIn("name: Drives\nreaders:\n  - Claude\n  - tools\n---\n", text)
        self.assertEqual(text.count("type: index"), 1)
        self.assertNotIn("old body", text)

    def test_a_second_run_changes_nothing(self):
        self.fill("entities", "person", 30)
        self.run_index(max_kb=4)
        self.assertEqual(self.run_index(max_kb=4, today="2026-12-30")["status"], "unchanged")

    def test_a_large_wiki_gets_an_index_per_folder(self):
        self.fill("entities", "person", 12)
        self.fill("sources", "source", 12, prefix="Source")
        files = self.run_index(max_kb=4)["files"]
        self.assertEqual(files, [".index.md", "concepts/.index.md", "entities/.index.md", "sources/.index.md"])
        root = self.v.read("Motor/wiki/.index.md")
        self.assertIn("- `concepts/.index.md`: 1 page\n", root)
        self.assertIn("- `entities/.index.md`: 12 pages\n", root)
        self.assertIn("- [[Motor overview]]", root)  # a page in no folder is listed here
        self.assertNotIn("[[Page 00]]", root)

    def test_a_large_folder_goes_by_subfolder(self):
        self.fill("sources/Books", "source", 12)
        self.fill("sources/Papers", "source", 12)
        files = self.run_index(max_kb=3)["files"]
        self.assertIn("sources/Books/.index.md", files)
        self.assertIn("- `sources/Papers/.index.md`: 12 pages", self.v.read("Motor/wiki/sources/.index.md"))

    def test_a_large_flat_folder_is_cut_by_kind(self):
        self.fill("entities", "person", 12, prefix="Person")
        self.fill("entities", "tool", 12, prefix="Tool")
        files = self.run_index(max_kb=3)["files"]
        self.assertIn("entities/.index - Person.md", files)
        self.assertIn("entities/.index - Tool.md", files)
        self.assertIn("- `entities/.index - Tool.md`: 12 pages", self.v.read("Motor/wiki/entities/.index.md"))

    def test_a_large_folder_of_one_kind_is_cut_by_domain(self):
        self.fill("concepts", "concept", 10, domain="AI", prefix="Net")
        self.fill("concepts", "concept", 10, prefix="Loose")
        files = self.run_index(max_kb=3)["files"]
        self.assertIn("concepts/.index - AI.md", files)
        self.assertIn("concepts/.index - No domain.md", files)
        self.assertIn("[[Net 00]]", self.v.read("Motor/wiki/concepts/.index - AI.md"))

    def test_letters_are_the_last_resort(self):
        for letter in "ABCD":
            self.fill("concepts", "concept", 8, prefix=letter)
        files = self.run_index(max_kb=3)["files"]
        self.assertTrue([f for f in files if f.startswith("concepts/.index - A")], files)

    def test_every_page_is_listed_once_and_each_file_is_within_the_limit(self):
        for letter in "PQR":
            self.fill("entities", "person", 10, prefix=letter)
        self.fill("entities", "tool", 12, domain="AI", prefix="Tool")
        self.fill("sources/Books", "source", 12, prefix="Book")
        listed = []
        for f in self.run_index(max_kb=4)["files"]:
            text = self.v.read(f"Motor/wiki/{f}")
            self.assertLessEqual(len(text.encode("utf-8")), 4 * 1024, f)
            self.assertEqual(wi.frontmatter(text)["type"], "index")
            listed += [l for l in text.splitlines() if l.startswith("- [[")]
        self.assertEqual((len(listed), len(set(listed))), (56, 56))

    def test_a_folder_with_properties_of_its_own_always_has_an_index(self):
        self.v.add("Motor/wiki/concepts/.index.md", "---\nowner: me\n---\n")
        report = self.run_index(prune=True)
        self.assertEqual(report["files"], [".index.md", "concepts/.index.md"])
        text = self.v.read("Motor/wiki/concepts/.index.md")
        self.assertIn("owner: me", text)
        self.assertIn("[[Torque]]", text)

    def test_collections_are_counted_at_the_root_only(self):
        self.v.add("Motor/wiki/sources/X/Post.md", page("source", "a saved post"))
        self.run_index()
        self.assertIn("`sources/X/`: 1 pages", self.v.read("Motor/wiki/.index.md"))

    def test_named_indexes_and_unneeded_folder_indexes_are_stale(self):
        self.v.add("Motor/wiki/Drives index.md", wi.MARK + "\n")
        self.v.add("Motor/wiki/Drives index - Entities (A–L).md", wi.MARK + "\n")
        self.v.add("Motor/wiki/Drives index - Notes.md", page("note", "mine"))
        self.fill("entities", "person", 12)
        self.fill("concepts", "concept", 12, prefix="Idea")
        self.run_index(max_kb=4)
        stale = self.run_index()["stale"]
        self.assertEqual(stale, ["Drives index - Entities (A–L).md", "Drives index.md",
                                 "concepts/.index.md", "entities/.index.md"])
        self.assertTrue(self.v.exists("Motor/wiki/Drives index.md"))  # deleted only on request
        self.run_index(prune=True)
        self.assertFalse(self.v.exists("Motor/wiki/entities/.index.md"))
        self.assertTrue(self.v.exists("Motor/wiki/Drives index - Notes.md"))

    def test_a_module_vault_reads_the_name_from_its_index(self):
        v = Vault()
        self.addCleanup(v.tmp.cleanup)
        v.add(".claude/settings.local.json", json.dumps({"env": {"VAULT_META_DIR": "M"}}))
        v.add("wiki/.index.md", "---\nname: Drives\n---\n")
        v.add("wiki/concepts/Torque.md", page("concept", "a turning force"))
        report = wi.run(v.root, wi.module_vault_settings(v.root, CFG), apply=True, today="2026-12-24")
        self.assertEqual([(w["name"], w["files"]) for w in report["wikis"]], [("Drives", [".index.md"])])


class TestModuleVault(unittest.TestCase):
    def setUp(self):
        self.v = Vault()
        self.addCleanup(self.v.tmp.cleanup)
        self.v.add(".claude/settings.local.json", json.dumps({"env": {"VAULT_META_DIR": "M"}}))
        self.cfg = {"wikis": ["Coding/wiki"], "index": {"names": {}}}

    def test_wikis_become_the_module_wiki(self):
        self.assertEqual(wiki_index.module_vault_settings(self.v.root, self.cfg)["wikis"], ["wiki"])

    def test_index_keeps_its_existing_name(self):
        self.v.add("wiki/Coding index.md", wiki_index.MARK + "\n")
        self.v.add("wiki/Coding index - A.md", wiki_index.MARK + "\n")
        cfg = wiki_index.module_vault_settings(self.v.root, self.cfg)
        self.assertEqual(cfg["index"]["names"], {"wiki": "Coding"})

    def test_name_falls_back_to_the_folder(self):
        self.assertEqual(wiki_index.module_vault_settings(self.v.root, self.cfg)["index"]["names"]["wiki"], self.v.root.name)

    def test_a_root_vault_keeps_its_settings(self):
        plain = Vault()
        self.addCleanup(plain.tmp.cleanup)
        self.assertEqual(wiki_index.module_vault_settings(plain.root, self.cfg), self.cfg)

    def test_theme_figures_takes_the_module_wiki(self):
        self.assertEqual(theme_figures.module_vault_wikis(self.v.root, self.cfg)["wikis"], ["wiki"])

    def test_missing_settings_fall_back_to_the_example(self):
        example = SCRIPTS.parent / "wiki-layout.example.toml"
        missing = self.v.root / "none.toml"
        for module in (wiki_index, theme_figures):
            with self.subTest(module=module.__name__), contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(module.load_settings(missing), tomllib.loads(example.read_text(encoding="utf-8")))
                self.assertEqual(err.getvalue(), f"No {missing}: using wiki-layout.example.toml.\n")

    def test_present_settings_are_read_quietly(self):
        self.v.add("mine.toml", 'wikis = ["X/wiki"]\n')
        with contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(wiki_index.load_settings(self.v.root / "mine.toml"), {"wikis": ["X/wiki"]})
        self.assertEqual(err.getvalue(), "")

    def test_a_handwritten_index_is_not_the_name(self):
        self.v.add("wiki/Coding index.md", "# mine\n")
        self.assertIsNone(wiki_index.existing_index_name(self.v.root / "wiki"))

    def test_parts_alone_are_not_the_name(self):
        self.v.add("wiki/Coding index - A.md", wiki_index.MARK + "\n")
        self.assertIsNone(wiki_index.existing_index_name(self.v.root / "wiki"))

    def test_two_generated_indexes_give_no_name(self):
        self.v.add("wiki/Coding index.md", wiki_index.MARK + "\n")
        self.v.add("wiki/Old index.md", wiki_index.MARK + "\n")
        self.assertIsNone(wiki_index.existing_index_name(self.v.root / "wiki"))

    def test_other_settings_survive(self):
        cfg = {**self.cfg, "cover_ratio": 1.5, "index": {"max_kb": 7, "names": {"Coding/wiki": "X"}}}
        out = wiki_index.module_vault_settings(self.v.root, cfg)
        self.assertEqual((out["cover_ratio"], out["index"]["max_kb"]), (1.5, 7))
        self.assertEqual(cfg["index"]["names"], {"Coding/wiki": "X"})  # the input is not changed

    def in_folder(self, rel):
        previous = Path.cwd()
        os.chdir(self.v.root / rel)
        self.addCleanup(os.chdir, previous)

    def test_a_relative_vault_path_names_the_index_after_the_folder(self):
        self.v.add("wiki/concepts/Thing.md", page("concept", "A thing"))
        self.in_folder("")
        cfg = wiki_index.module_vault_settings(Path("."), self.cfg)
        name = self.v.root.resolve().name
        self.assertEqual(cfg["index"]["names"], {"wiki": name})
        wiki_index.run(Path("."), cfg, apply=True, today="2026-12-10")
        self.assertTrue(self.v.exists(f"wiki/{name} index.md"))
        self.assertFalse(self.v.exists("wiki/ index.md"))

    def test_a_parent_vault_path_names_the_index_after_the_folder(self):
        self.v.add("wiki/concepts/Thing.md", page("concept", "A thing"))
        self.in_folder("wiki")
        cfg = wiki_index.module_vault_settings(Path(".."), self.cfg)
        self.assertEqual(cfg["index"]["names"], {"wiki": self.v.root.resolve().name})

    def test_the_index_is_the_same_in_a_root_vault_and_a_module_vault(self):
        # The index is tracked by the module's repository, so regenerating it in either place must
        # write the same file; its description doesn't name the folder the wiki sits in.
        root = Vault()
        self.addCleanup(root.tmp.cleanup)
        for v, wiki in ((root, "Coding/wiki"), (self.v, "wiki")):
            v.add(f"{wiki}/concepts/Thing.md", page("concept", "A thing"))
            v.add(f"{wiki}/sources/X/Post.md", page("source", "a post"))
        cfg = {**CFG, "wikis": ["Coding/wiki"], "index": {**CFG["index"], "names": {}}}
        wiki_index.run(root.root, cfg, apply=True, today="2026-12-11")
        text = root.read("Coding/wiki/Coding index.md")
        self.assertEqual(wi.frontmatter(text)["description"],
                         "Every page in the Coding wiki with its one-line description, as plain text")
        self.v.add("wiki/Coding index.md", text)  # the clone carries the tracked index
        report = wiki_index.run(self.v.root, wiki_index.module_vault_settings(self.v.root, cfg),
                                apply=False, today="2026-12-12")
        self.assertEqual([(w["wiki"], w["name"], w["status"]) for w in report["wikis"]],
                         [("wiki", "Coding", "unchanged")])

    def test_theme_figures_takes_the_module_wiki_for_a_relative_path(self):
        self.in_folder("")
        self.assertEqual(theme_figures.module_vault_wikis(Path("."), self.cfg)["wikis"], ["wiki"])


if __name__ == "__main__":
    unittest.main()
