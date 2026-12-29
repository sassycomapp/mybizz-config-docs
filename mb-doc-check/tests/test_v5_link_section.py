import os, re, tempfile, unittest
import test_v3_links as b

GOOD = "# x\n\n## Links\n\n- **Governs:** [[y]] (why).\n- **Topics:** bookings; AI and voice.\n"
NONE = "# x\n\nwords\n"

class Section(b.Base):
    """A new document needs a right '## Links' section; an older one is only stopped for a fault the commit adds."""
    def setUp(self):
        super().setUp(); b.m.SOURCES = b.m.SourceMap({"srca": self.A, "pdlf": self.B}, links=True)
        self.y = self.d(self.A, "y.md", GOOD.replace("[[y]]", "words")); b.commit_all(self.A)
    def out(self, top=None):
        top = top or self.A; b.git(top, "add", "-A"); return self.hook(top)[1]
    def new(self, text, rel="docs/x.md"):
        p = self.d(self.A, rel, text); got = self.out(); b.git(self.A, "rm", "-qf", "--cached", rel); os.remove(p); return got
    def test_new_document_without_the_section_stops(self):
        text, blocked = self.new(NONE)
        self.assertTrue(blocked); self.assertIn("docs/x.md", text); self.assertIn("ends with a section '## Links'", text)
        self.assertIn("adr-document-frontmatter-and-identity", text)
    def test_right_section_passes_with_short_and_stored_links(self):
        self.assertFalse(self.new(GOOD)[1])
        for topics in ("bookings", "bookings; contacts; payments; PDLF"):
            self.assertFalse(self.new(GOOD.replace("bookings; AI and voice", topics))[1], topics)
    def test_each_fault_in_the_section_stops(self):
        for change, words in ((("- **Topics:** bookings; AI and voice.\n", ""), "no line '- **Topics:**'"),
                              (("bookings;", "holidays;"), "'holidays' is not a topic"),
                              (("**Governs:**", "**Rules:**"), "'Rules' is not a kind"),
                              (("bookings;", "bookings; contacts; payments; media;"), "5 topics"),
                              (("# x\n", "# x\n\n## Links\n"), "more than one section")):
            text, blocked = self.new(GOOD.replace(*change)); self.assertTrue(blocked, words); self.assertIn(words, text)
    def test_section_only_in_a_code_example_does_not_count(self):
        self.assertTrue(self.new("# x\n\n```\n" + GOOD + "```\n")[1])
        self.assertFalse(self.new("# x\n\n```\n## Links\n- **Rules:** a\n```\n" + GOOD)[1])
    def test_section_before_the_comments_of_a_ticket_passes(self):
        self.assertFalse(self.new(GOOD + "\n## Comments\n\n- **Note:** words\n", "pdlf-tickets/app1/01-x.md")[1])
    def test_older_document_without_the_section_never_stops(self):
        b.m.SOURCES.links = False; p = self.d(self.A, "old.md", NONE); b.commit_all(self.A); b.m.SOURCES.links = True
        open(p, "a").write("more\n"); self.assertFalse(self.out()[1])
        b.git(self.A, "mv", "old.md", "moved.md"); self.assertFalse(self.out()[1])
        os.remove(os.path.join(self.A, "moved.md")); self.out()
    def test_older_document_stops_only_for_a_fault_it_did_not_have(self):
        p = self.d(self.A, "old.md", GOOD.replace("bookings;", "holidays;")); b.commit_all(self.A)
        open(p, "a").write("more\n"); self.assertFalse(self.out()[1])
        changed = b.read(self.y).replace("bookings;", "holidays;"); open(self.y, "w").write(changed); text, blocked = self.out()
        self.assertTrue(blocked); self.assertIn("y.md", text); self.assertNotIn("old.md:", text)
    def test_files_that_carry_no_section_pass(self):
        for rel in ("f/screens.md", "docs-local/GLOSSARY.md", "docs-local/application-schema.md", "sessions/a.md",
                    "pdlf-outputs/b15/a.md", "planned-work/a.md", "docs/agents/issue-tracker.md", "docs-local/design/app1/plan.md", ".hidden/a.md"):
            self.assertFalse(self.new(NONE, rel)[1], rel)
        for rel in ("docs-local/design-notes.md", "f-1/f-1-readme.md", "specifications-global/GLOSSARY.md"):
            self.assertTrue(self.new(NONE, rel)[1], rel)
    def test_a_step_carries_its_links_in_its_configuration(self):
        for name, stops in (("c19-reference", False), ("c19-explainer", False), ("c19-test-spec", False), ("c19-learnings", False), ("c19-config", True)):
            p = self.d(self.B, "app-factory/c/%s.md" % name, NONE); self.assertEqual(self.out(self.B)[1], stops, name)
            b.git(self.B, "rm", "-qf", "--cached", os.path.relpath(p, self.B)); os.remove(p)
    def test_source_document_of_a_skill_passes(self):
        b.m.SOURCES = b.m.SourceMap({"mb-form-builder": self.A}, links=True)
        self.assertFalse(self.new(NONE, "mb-form-builder.md")[1]); self.assertTrue(self.new(NONE, "other.md")[1])
    def test_repository_that_is_not_a_source_is_left_alone(self):
        b.m.SOURCES = b.m.SourceMap({"pdlf": self.B}, links=True); self.assertFalse(self.new(NONE)[1])

class Setting(unittest.TestCase):
    def test_the_line_in_the_sources_file_switches_the_rule_on(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "s"); os.environ["MB_DOC_CHECK_SOURCES"] = path; self.addCleanup(os.environ.pop, "MB_DOC_CHECK_SOURCES", None)
            for line, on in (("", False), ("@links = required\n", True)):
                with open(path, "w") as f: f.write("srca = /mnt/c/a\n" + line)
                self.assertEqual(b.m.SourceMap.load().links, on)

class OneList(unittest.TestCase):
    """The standard, this check and map-links.py name the same kinds and topics."""
    ADR = os.environ.get("LINK_STANDARD", "/mnt/c/dev/project-library-global/adr-global/adr-document-frontmatter-and-identity.md")
    def test_the_same_everywhere(self):
        adr = open(self.ADR, encoding="utf-8").read()
        tool = open("/mnt/c/mybizz/scripts/map-links.py", encoding="utf-8").read()
        topics = re.search(r"(?m)^\s+(bookings; .+)\.\s*$", adr).group(1).split("; ")
        kinds = tuple(k.lower() for k in re.findall(r"(?m)^\| (Governs|Uses|Built from|Tested by|Varies|Implements|Supersedes) +\|", adr))
        types = re.findall(r"(?m)^\| `([a-z-]+)` \|", adr.split("The type is the first line")[1].split("\n---\n")[0])[1:]
        self.assertEqual(types, [kind for _pattern, kind in b.m.TYPE_RULES])
        self.assertEqual(tuple(topics), b.m.TOPICS); self.assertEqual(kinds, b.m.LINK_KINDS)
        self.assertEqual(tuple(re.findall(r'"([^"]+)"', re.search(r"(?m)^KINDS = \((.+)\)", tool).group(1))), b.m.LINK_KINDS)
