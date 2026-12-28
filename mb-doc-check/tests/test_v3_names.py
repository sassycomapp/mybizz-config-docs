import os, unittest
import test_v3_links as b

class UnreadNames(b.Base):
    """GBrain skips schema.md, README.md, index.md, log.md or RESOLVER.md."""
    def out(self): return self.hook(self.A, [self.B])[1]
    def test_new_document_with_an_unread_name_stops(self):
        for n in ("schema.md", "README.md", "readme.md", "index.md", "log.md", "RESOLVER.md"):
            p = self.d(self.A, "f-001/" + n, "x\n"); b.git(self.A, "add", "-A")
            text, blocked = self.out()
            self.assertTrue(blocked, n); self.assertIn("Rename it to 'f-001-%s'" % n.lower(), text)
            b.git(self.A, "rm", "-qf", "--cached", "f-001/" + n); os.remove(p)
    def test_name_with_the_folder_in_front_passes(self):
        self.d(self.A, "f-001/f-001-schema.md", "x\n"); b.git(self.A, "add", "-A")
        self.assertFalse(self.out()[1])
    def test_top_folder_gives_the_repository_name(self):
        self.d(self.A, "README.md", "x\n"); b.git(self.A, "add", "-A")
        self.assertIn("Rename it to 'repoA-readme.md'", self.out()[0])
    def test_rename_away_and_edit_of_an_existing_one_pass(self):
        p = self.d(self.A, "f-001/schema.md", "one two three\n" * 9); q = self.d(self.A, "f-002/schema.md", "four five\n" * 9); b.commit_all(self.A)
        open(q, "a").write("more\n"); b.git(self.A, "mv", "f-001/schema.md", "f-001/f-001-schema.md"); b.git(self.A, "add", "-A")
        self.assertFalse(self.out()[1])
    def test_rename_to_an_unread_name_stops(self):
        self.d(self.A, "f-001/f-001-schema.md", "one two three\n" * 9); b.commit_all(self.A)
        b.git(self.A, "mv", "f-001/f-001-schema.md", "f-001/schema.md")
        self.assertTrue(self.out()[1])
    def test_hidden_folder_and_other_repository_are_left_alone(self):
        self.d(self.A, ".hidden/README.md", "x\n"); b.git(self.A, "add", "-A"); self.assertFalse(self.out()[1])
        b.m.SOURCES = b.m.SourceMap({"srcb": self.B})
        self.d(self.A, "README.md", "x\n"); b.git(self.A, "add", "-A"); self.assertFalse(self.out()[1])
