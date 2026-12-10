"""Tests for wiki_index.py. Run: python -I -B -m unittest discover -s "Meta/Claude/Wiki Layout/scripts" -p "test_wiki_index.py" """
import tempfile
import unittest
from pathlib import Path

import wiki_index as wi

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


if __name__ == "__main__":
    unittest.main()
