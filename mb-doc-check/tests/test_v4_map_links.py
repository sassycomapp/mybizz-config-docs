import importlib.util, os, shutil, sys, tempfile, unittest

TOOL = "/mnt/c/mybizz/scripts/map-links.py"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("map_links", TOOL)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

REG = """| No. | Feature | Folder | mb-1-fda | mb-2-subs | mb-5-mgmt |
| --- | --- | --- | --- | --- | --- |
| f-001 | Sign-in | `shared-f-001` | ✔ | ✔ | A |
| f-002 ◆ | Vault | `shared-f-002` | | | |
| f-002.1 | Keys | `shared-f-002` | ✔ | | |
| f-002.2 | Copies | `shared-f-002` | ✔ | | |
| f-003 | Shop | `shared-f-003` | | ✔ | |
"""

class Fake(m.Library):
    """A library of a few documents in a temporary folder."""
    def __init__(self, folder, documents):
        self.pages = {}
        for n, (page, text) in enumerate(documents.items()):
            path = os.path.join(folder, f"{n}.md")
            with open(path, "w", encoding="utf-8") as f: f.write(text)
            self.pages[tuple(page.split(":"))] = path

RULE, SCOPE1, SCOPE2, SCOPE3 = ("default:specifications-global/spec-a", "default:shared-features/shared-f-001/scope",
                                "default:shared-features/shared-f-002/scope", "default:shared-features/shared-f-003/scope")
def governs(page): return f"# x\n\n## Links\n\n- **Governs:** [[[{page}]]](C:/x.md) (why).\n"

class Base(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.dir)
    def ask(self, page, register=REG, **documents):
        docs = {":".join(m.REGISTER): register, RULE: "# a\n", SCOPE1: "# 1\n", SCOPE2: "# 2\n", SCOPE3: "# 3\n"}
        docs.update({k: v for k, v in documents.pop("docs", {}).items()})
        self.library = Fake(self.dir, docs)
        return m.used_by(self.library, tuple(page.split(":")))

class UsedBy(Base):
    def test_feature_takes_its_projects_from_the_register(self):
        got = self.ask(SCOPE1)["projects"]
        self.assertEqual(sorted(got), ["mb-1-fda", "mb-2-subs", "mb-5-mgmt"])
        self.assertIn("adapts it", got["mb-5-mgmt"][0]); self.assertNotIn("adapts it", got["mb-1-fda"][0])
    def test_feature_in_parts_names_the_parts(self):
        got = self.ask(SCOPE2)["projects"]
        self.assertEqual(list(got), ["mb-1-fda"]); self.assertIn("parts f-002.1, f-002.2", got["mb-1-fda"][0])
    def test_rule_reaches_projects_through_the_feature_it_governs(self):
        got = self.ask(RULE, docs={SCOPE3: governs(RULE)})
        self.assertEqual(got["projects"], {"mb-2-subs": ["through f-003"]}); self.assertEqual(got["features"], ["f-003"])
    def test_link_typed_short_and_not_saved_counts(self):
        got = self.ask(RULE, docs={SCOPE3: f"## Links\n\n- **Governs:** [[{RULE}]] (why).\n"})
        self.assertEqual(got["projects"], {"mb-2-subs": ["through f-003"]})
    def test_mention_is_marked_and_a_typed_link_beside_it_wins(self):
        self.assertEqual(self.ask(RULE, docs={SCOPE3: f"See [[[{RULE}]]](C:/x.md).\n"})["features"], ["f-003 (mentions only)"])
        got = self.ask(RULE, docs={SCOPE3: f"See [[[{RULE}]]](C:/x.md).\n",
                                   "default:shared-features/shared-f-003/specification": governs(RULE)})
        self.assertEqual(got["features"], ["f-003"])
    def test_project_document_counts_and_a_record_does_not(self):
        lib = "mb-1-fda-project-library:"
        got = self.ask(RULE, docs={lib + "docs-local/plan": governs(RULE), "mb-2-subs-project-library:pdlf-outputs/b15/r": governs(RULE),
                                   "mb-2-subs-project-library:planned-work/t": governs(RULE), "data-mybizz-mgt:desktop/temp/n": governs(RULE)})
        self.assertEqual(got["projects"], {"mb-1-fda": ["governs: docs-local/plan"]}); self.assertEqual(got["shared"], [])
    def test_step_link_reaches_every_project_and_a_mention_in_a_step_does_not(self):
        step = "pdlf:app-factory/phase-c-design-and-plan/c22-config"
        got = self.ask(RULE, docs={step: governs(RULE)})
        self.assertEqual(sorted(got["projects"]), ["mb-1-fda", "mb-2-subs", "mb-5-mgmt"]); self.assertEqual(got["steps"], ["c22"])
        self.assertEqual(self.ask(RULE, docs={step: f"See [[[{RULE}]]](C:/x.md).\n"})["projects"], {})
    def test_feature_that_needs_another_is_listed_without_adding_projects(self):
        got = self.ask(SCOPE2, docs={SCOPE3: governs(SCOPE2)})
        self.assertEqual(got["features"], ["f-003"]); self.assertEqual(list(got["projects"]), ["mb-1-fda"])
    def test_register_is_never_counted_as_a_user(self):
        got = self.ask(SCOPE1, register=REG + governs(SCOPE1)); self.assertEqual(got["shared"], [])
    def test_nothing_uses_it_is_said_plainly(self):
        self.ask(RULE); self.assertIn("none: no project", m.used_by_report(self.library, tuple(RULE.split(":"))))
    def test_unknown_mark_missing_or_empty_register_stops(self):
        for register in (REG.replace("| A |", "| ? |"), "# nothing\n"):
            with self.assertRaises(SystemExit): self.ask(SCOPE1, register=register)
        library = Fake(self.dir, {RULE: "# a\n"})
        with self.assertRaises(SystemExit): m.used_by(library, tuple(RULE.split(":")))

class Kinds(Base):
    def read(self, text):
        return Fake(self.dir, {RULE: text}).read(tuple(RULE.split(":")))
    def test_each_kind_topics_and_plain_mentions(self):
        text = "[[[default:m]]](C:/m.md)\n\n## Links\n\n" + "".join(f"- **{k.capitalize()}:** [[[default:{k[0]}{n}]]](C:/x.md).\n" for n, k in enumerate(m.KINDS)) + "- **Topics:** screens; AI and voice.\n"
        links, topics, _ = self.read(text)
        self.assertEqual([links[("default", f"{k[0]}{n}")] for n, k in enumerate(m.KINDS)], list(m.KINDS))
        self.assertEqual(links[("default", "m")], "mentions"); self.assertEqual(topics, ["screens", "AI and voice"])
    def test_depends_on_heading_and_line_are_uses(self):
        links, _, _ = self.read("## Depends on\n\n- [[[default:a]]](C:/a.md)\n\n## Next\n\n- **Depends on:** [[[default:b]]](C:/b.md)\n- [[[default:c]]](C:/c.md)\n")
        self.assertEqual(links, {("default", "a"): "uses", ("default", "b"): "uses", ("default", "c"): "mentions"})
    def test_code_example_is_not_a_link(self):
        self.assertEqual(self.read("```\n## Links\n- **Governs:** [[[default:a]]](C:/a.md)\n```\n")[0], {})
