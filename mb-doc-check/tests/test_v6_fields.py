import os, unittest
import test_v3_links as b

HEAD = '---\ntitle: "x"\ndoc-id: "mb-11111111"\nupdated: "2020-01-01"\n---\n'
BODY = "# x\n\n```\n## Links\n- **Topics:** media.\n```\n\n## Links\n\n- **Topics:** bookings; AI and voice.\n"

class Fields(b.Base):
    """The program writes type, tags and aliases, and they never move the date."""
    def setUp(self):
        super().setUp(); b.m.SOURCES = b.m.SourceMap({"default": self.A, "pdlf": self.B})
    def put(self, rel, text, top=None):
        path = os.path.join(top or self.A, rel); os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f: f.write(text)
        return path
    def fields(self, path):
        return b.m.set_fields(b.m.read_bytes(path), path).decode()
    def test_three_fields_follow_the_date(self):
        got = self.fields(self.put("adr-global/adr-x.md", HEAD + BODY))
        self.assertEqual(got, HEAD[:-4] + 'type: decision\ntags: ["bookings", "AI and voice"]\naliases: ["mb-11111111"]\n---\n' + BODY)
    def test_second_run_changes_nothing(self):
        p = self.put("adr-global/adr-x.md", HEAD + BODY); once = self.fields(p); open(p, "w").write(once); self.assertEqual(self.fields(p), once)
    def test_type_follows_the_place(self):
        for name, kind in (("default/shared-features/shared-f-001/scope.md", "feature"), ("default/shared-features/shared-f-001/tests.md", "test"),
                           ("default/shared-features/shared-f-013/decisions/adr-y.md", "feature"), ("pdlf/app-factory/c/c19-config.md", "step"),
                           ("pdlf/app-factory/c/c19-test-spec.md", "test"), ("default/anvil-docs/a/b.md", "manual-page"),
                           ("mb-3-cs-project-library/docs-local/x.md", "project"), ("mb-3-cs-project-library/sessions/x.md", "record"),
                           ("mybizz-config-docs/gbrain/gbrain-config.md", "system"), ("default/security-global/x.md", "security-rule")):
            self.assertEqual(b.m.type_of(name), kind, name)
    def test_no_type_is_one_gbrain_pays_an_ai_to_read(self):
        paid = {"note", "meeting", "slack", "email", "calendar-event", "source", "writing", "media", "tweet", "atom", "analysis",
                "article", "video", "book", "original"}
        self.assertFalse(paid & {kind for _p, kind in b.m.TYPE_RULES})
    def test_a_name_an_author_added_is_kept_and_an_old_code_is_not(self):
        p = self.put("policy-global/pol-x.md", HEAD[:-4] + 'aliases: ["money back", "mb-99999999"]\n---\n' + BODY)
        self.assertIn('aliases: ["mb-11111111", "money back"]\n', self.fields(p))
    def test_no_topics_gives_no_tags(self):
        self.assertNotIn("tags", self.fields(self.put("wip/x.md", HEAD + "words\n")))
    def test_left_alone(self):
        for rel, text in (("AGENTS.md", HEAD + BODY), ("a/README.md", HEAD + BODY), ("a/nocode.md", '---\ntitle: "x"\n---\nB\n'),
                          ("a/many.md", HEAD[:-4] + "tags:\n  - a\n---\nB\n"), ("a/many2.md", HEAD[:-4] + "tags:\n- a\n---\nB\n")):
            p = self.put(rel, text); self.assertEqual(self.fields(p), text, rel)
        b.m.SOURCES = b.m.SourceMap({"pdlf": self.B}); p = self.put("a/x.md", HEAD); self.assertEqual(self.fields(p), HEAD)
    def test_line_endings_are_kept(self):
        p = self.put("a/x.md", ""); raw = (HEAD + "B\n").replace("\n", "\r\n").encode(); open(p, "wb").write(raw)
        new = b.m.set_fields(raw, p); self.assertEqual(new.count(b"\n"), new.count(b"\r\n")); self.assertIn(b"type: system\r\n", new)
    def test_the_fields_alone_never_move_the_date_and_a_real_change_does(self):
        b.m.SOURCES = b.m.SourceMap({}); p = self.put("adr-global/adr-x.md", HEAD + BODY); b.commit_all(self.A)
        b.m.SOURCES = b.m.SourceMap({"default": self.A}); before = b.m.date_value(b.m.read_bytes(p))
        new = b.m.set_fields(b.m.read_bytes(p), p); open(p, "wb").write(new); b.git(self.A, "add", "-A"); self.hook(self.A)
        self.assertEqual(b.m.date_value(b.m.read_bytes(p)), before); self.assertIn("type: decision", b.read(p))
        os.environ["MB_DOC_CHECK_TODAY"] = "2031-03-03"
        try:
            open(p, "a").write("more\n"); b.git(self.A, "add", "-A"); self.hook(self.A)
        finally: os.environ["MB_DOC_CHECK_TODAY"] = "2030-01-02"
        self.assertEqual(b.m.date_value(b.m.read_bytes(p)), "2031-03-03")
    def test_the_hook_writes_the_fields_of_a_new_document(self):
        p = self.put("policy-global/pol-new.md", BODY); b.git(self.A, "add", "-A"); self.hook(self.A)
        self.assertIn("type: policy\n", b.read(p)); self.assertIn('aliases: ["mb-', b.read(p))

if __name__ == "__main__":
    unittest.main()
