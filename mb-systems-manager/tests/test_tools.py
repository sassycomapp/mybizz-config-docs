#!/usr/bin/env python3
"""Tests of the reading list, the screens check, the session check, the system map and the settings part of the installer.
Read-only on every real file. Run: python3 test_tools.py"""
import importlib.util, json, os, shutil, subprocess, sys, tempfile, unittest
sys.dont_write_bytecode = True
SCRIPTS = os.environ.get("MB_SCRIPTS", "/mnt/c/mybizz/scripts")
RULES = "/mnt/c/dev/project-library-global/"


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), f"{SCRIPTS}/{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(*words, env=None):
    r = subprocess.run(["python3", *words], capture_output=True, text=True, env={**os.environ, **(env or {})})
    return r.returncode, r.stdout + r.stderr


class Tools(unittest.TestCase):
    def test_the_reading_list_reaches_every_link_and_folder_of_a_step(self):
        listing = load("reading-list")
        paths = {r["path"] for r in listing.ReadingList("22", "mb-1-fda", "app1").build().rows()}
        for name in ("specifications-global/spec-ui-standards.md", "specifications-global/spec-component-properties.md",
                     "specifications-global/spec-nomenclature.md", "specifications-global/spec-translation.md",
                     "docs-platform/mo-ui-production.md", "docs-platform/project-suite-scope/mybizz-feature-register.md",
                     "test-suite/ts-catalogue.md", "shared-features/shared-f-031/scope.md"):
            self.assertIn(RULES + name, paths)

    def test_the_screens_check_finds_the_known_faults_and_passes_the_corrected_screens(self):
        code, said = run(f"{SCRIPTS}/check-screens.py", "mb-1-fda", "app1", "--at", "2026-12-27 23:00")
        self.assertEqual(code, 1, said[-400:])
        self.assertGreater(int(said.rsplit(" fault(s)", 1)[0].split()[-1]), 200)
        code, said = run(f"{SCRIPTS}/check-screens.py", "mb-1-fda", "app1")
        self.assertEqual(code, 0, said[-400:])

    def test_a_check_that_cannot_run_is_no_pass(self):
        self.assertEqual(run(f"{SCRIPTS}/check-screens.py", "no-such-product", "app1")[0], 2)
        self.assertEqual(run(f"{SCRIPTS}/check-task.py", "work", "/no/such/sheet.yaml", "no-such-session")[0], 2)

    def test_how_much_of_a_document_reached_a_session(self):
        rule = RULES + "specifications-global/spec-ui-standards.md"
        with open(rule, encoding="utf-8") as f:
            lines = f.read().split("\n")
        with tempfile.TemporaryDirectory() as home:
            os.makedirs(home + "/p")
            for name, shown in (("all", lines), ("none", lines[:3])):
                with open(f"{home}/p/{name}.jsonl", "w", encoding="utf-8") as f:
                    f.write(json.dumps({"type": "user", "timestamp": "2027-01-01T00:00:00Z", "message": {"role": "user", "content": [
                        {"type": "tool_result", "tool_use_id": "t", "content": "\n".join(shown)}]}}) + "\n")
            env = {"MB_SESSION_RECORDS": home}
            full, none = (run(f"{SCRIPTS}/check-task.py", "reached", s, rule, env=env)[1] for s in ("all", "none"))
        numbers = lambda text: [int(n) for n in __import__("re").findall(r"\d+", text.replace(rule, ""))[:2]]
        self.assertEqual(numbers(full)[0], numbers(full)[1], full)
        self.assertEqual(numbers(none)[0], 0, none)

    def test_the_system_map_is_current_and_holds_every_step(self):
        self.assertEqual(run(f"{SCRIPTS}/build-sysmap.py"), (0, "up to date: 49 steps\n"))

    def test_the_installer_adds_what_is_missing_and_nothing_else(self):
        with tempfile.TemporaryDirectory() as home:
            os.makedirs(home + "/.claude")
            space = home + "/claude-workspace/Projects-X/.claude"
            os.makedirs(space)
            hub = "/mnt/c/dev/project-library-global"
            before = {"permissions": {"allow": ["Read"], "deny": ["Bash(sudo:*)"]},
                      "sandbox": {"excludedCommands": ["gbrain *"], "filesystem": {"denyWrite": ["/a"]}}}
            work = {"permissions": {"deny": [f"Edit(/{hub}/**)", "Edit(//mnt/c/pdlf/**)"], "additionalDirectories": ["/mnt/c/dev/dev-mb-x"]},
                    "sandbox": {"filesystem": {"allowWrite": ["/mnt/c/dev/dev-mb-x"], "denyWrite": [hub, "/mnt/c/pdlf"]}}}
            for path, data in ((home + "/.claude/settings.json", before), (space + "/settings.local.json", work)):
                with open(path, "w", encoding="utf-8") as f:
                    json.dump(data, f)
            self.assertEqual(run(f"{SCRIPTS}/install-pdlf-lock.py", home)[0], 0)
            self.assertIn("already right", run(f"{SCRIPTS}/install-pdlf-lock.py", home)[1])
            with open(home + "/.claude/settings.json", encoding="utf-8") as f:
                user = json.load(f)
            with open(space + "/settings.local.json", encoding="utf-8") as f:
                after = json.load(f)
            self.assertEqual(user["permissions"]["allow"], ["Read", "Bash(python3 /mnt/c/mybizz/scripts/pdlf-task.py:*)"])
            self.assertEqual(user["permissions"]["deny"][0], "Bash(sudo:*)")
            self.assertEqual(after["permissions"]["deny"], ["Edit(//mnt/c/pdlf/**)"])
            self.assertEqual(after["sandbox"]["filesystem"], {"allowWrite": ["/mnt/c/dev/dev-mb-x", hub], "denyWrite": ["/mnt/c/pdlf"]})


if __name__ == "__main__":
    unittest.main()
