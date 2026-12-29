"""The twelve tests of the lock, and the rules behind them, on a throwaway database and made-up session records.

  python3 /mnt/c/mybizz/mybizz-config-docs/mb-systems-manager/tests/test_lock.py [Lock.test_01_start_without_a_job_sheet ...]

Needs PostgreSQL's own programs in WSL (initdb, pg_ctl, psql). It never reaches the PDLF ledger."""
import datetime, glob, importlib.util, json, os, shutil, subprocess, sys, tempfile, unittest

import yaml

SCRIPTS = os.environ.get("MB_SCRIPTS", "/mnt/c/mybizz/scripts")      # another folder, to test programs not yet in place
BIN = sorted(glob.glob("/usr/lib/postgresql/*/bin"))[-1]
sys.dont_write_bytecode = True
SCHEMA = """
CREATE TABLE projects (slug text PRIMARY KEY, project_name text);
CREATE TABLE steps (id serial PRIMARY KEY, project_slug text NOT NULL REFERENCES projects(slug), step_number text NOT NULL,
  run text NOT NULL, ticket text NOT NULL DEFAULT '', status text NOT NULL DEFAULT 'pending', notes_for_next_session text,
  UNIQUE (project_slug, step_number, run, ticket));
CREATE TABLE triage_findings (id serial PRIMARY KEY, step_id integer NOT NULL REFERENCES steps(id), finding_id text NOT NULL,
  triage_label text NOT NULL, resolved_at timestamptz);
ALTER TABLE projects OWNER TO pdlf_owner; ALTER TABLE steps OWNER TO pdlf_owner; ALTER TABLE triage_findings OWNER TO pdlf_owner;
GRANT SELECT, INSERT, UPDATE, DELETE ON projects, steps, triage_findings TO pdlf_agent;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO pdlf_agent;
INSERT INTO projects VALUES ('mb-1-fda', 'Test');
"""
RULE = "/mnt/c/dev/project-library-global/specifications-global/spec-ui-standards.md"


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), f"{SCRIPTS}/{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Lock(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.home = tempfile.mkdtemp(prefix="lock-")
        cls.sock = tempfile.mkdtemp(prefix="pg", dir="/tmp" if os.access("/tmp", os.W_OK) else None)
        run = lambda *a: subprocess.run(a, check=True, capture_output=True, text=True)
        run(f"{BIN}/initdb", "-D", cls.home + "/db", "-U", "postgres", "-A", "trust", "--no-sync")
        run(f"{BIN}/pg_ctl", "-D", cls.home + "/db", "-w", "-l", cls.home + "/log", "-o",
            f"-c listen_addresses='' -c unix_socket_directories='{cls.sock}' -c fsync=off", "start")
        cls.psql("postgres", "CREATE ROLE pdlf_owner NOLOGIN; CREATE ROLE pdlf_agent LOGIN; CREATE ROLE pdlf_developer LOGIN;", "postgres")
        cls.psql("postgres", "CREATE DATABASE pdlf OWNER pdlf_agent", "postgres")
        cls.psql("postgres", SCHEMA)
        with open(f"{SCRIPTS}/pdlf-lock.sql", encoding="utf-8") as f:
            lock = f.read()
        cls.psql("postgres", lock)
        cls.psql("postgres", lock)                          # it may be run again without harm
        cls.sheets = load("check-task")
        cls.listing = [r["path"] for r in load("reading-list").ReadingList("33", "mb-1-fda", "app1").build().rows()
                       if r["group"] in ("open", "built", "tests")]

    @classmethod
    def tearDownClass(cls):
        subprocess.run([f"{BIN}/pg_ctl", "-D", cls.home + "/db", "-m", "immediate", "stop"], capture_output=True)
        shutil.rmtree(cls.home, ignore_errors=True)
        shutil.rmtree(cls.sock, ignore_errors=True)

    @classmethod
    def command(cls, user, database="pdlf"):
        return ["psql", "-h", cls.sock, "-U", user, "-d", database, "-w", "-At", "-v", "ON_ERROR_STOP=1", "-f", "-"]

    @classmethod
    def psql(cls, user, text, database="pdlf", ok=True):
        run = subprocess.run(cls.command(user, database), input=text, capture_output=True, text=True)
        if ok and run.returncode:
            raise AssertionError(run.stderr)
        return run

    def setUp(self):
        self.psql("postgres", "ALTER TABLE tasks DISABLE TRIGGER USER; ALTER TABLE steps DISABLE TRIGGER USER; "
                              "DELETE FROM tasks; DELETE FROM triage_findings; DELETE FROM steps; "
                              "ALTER TABLE tasks ENABLE TRIGGER USER; ALTER TABLE steps ENABLE TRIGGER USER; "
                              "INSERT INTO steps (project_slug, step_number, run, status) VALUES ('mb-1-fda', '33', 'app1', 'in_progress')")
        self.at = tempfile.mkdtemp(dir=self.home)
        self.records = self.at + "/records"
        os.makedirs(self.records + "/p/lead/subagents")
        self.out = self.at + "/result.md"
        self.map = self.file("map.yaml", {"project": "mb-1-fda", "run": "app1", "step": 33, "tasks": [{"task": 1, "title": "One"}]})
        self.sheet = self.write_sheet()
        self.clock = 0

    def file(self, name, data):
        path = f"{self.at}/{name}"
        with open(path, "w", encoding="utf-8") as f:
            f.write(data if isinstance(data, str) else yaml.safe_dump(data, sort_keys=False))
        return path

    def write_sheet(self, name="sheet.yaml", **changes):
        data = {"project": "mb-1-fda", "run": "app1", "step": 33, "task": 1, "title": "One", "runs_in": "step session", "difficulty": "easy",
                "items": [{"do": "Write the result", "outputs": [self.out], "rules": [{"doc": RULE, "sections": ["Links"]}]}],
                "leave_out": [{"doc": p, "why": "not needed for a test of the lock"} for p in self.listing],
                "checks": [{"rule": RULE, "read": "the result is clear"}]}
        data.update(changes)
        return self.file(name, data)

    # ---- made-up session records
    def add(self, who, *entries):
        path = f"{self.records}/p/{who}.jsonl" if "/" not in who else f"{self.records}/p/{who.split('/')[0]}/subagents/agent-{who.split('/')[1]}.jsonl"
        with open(path, "a", encoding="utf-8") as f:
            for entry in entries:
                self.clock += 1
                entry["timestamp"] = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(milliseconds=self.clock)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
                f.write(json.dumps(entry) + "\n")

    def saw(self, who, text):
        self.add(who, {"type": "user", "message": {"content": [{"type": "tool_result", "content": text}]}})

    def used(self, who, name, given):
        self.add(who, {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": name, "input": given}]}})

    def run_as(self, who, kind, *words):
        self.used(who, "Bash", {"command": f"python3 {SCRIPTS}/pdlf-task.py " + " ".join(words)})
        if "/" in who:
            with open(f"{self.records}/p/{who.split('/')[0]}/subagents/agent-{who.split('/')[1]}.meta.json", "w") as f:
                json.dump({"agentType": kind}, f)
        env = dict(os.environ, CLAUDE_CODE_SESSION_ID=who.split("/")[0], MB_SESSION_RECORDS=self.records,
                   MB_LEDGER_TEST=json.dumps(getattr(self, "ledger", None) or self.command("pdlf_checker")))
        run = subprocess.run([sys.executable, f"{SCRIPTS}/pdlf-task.py", *words], capture_output=True, text=True, env=env)
        return run.returncode, run.stdout + run.stderr

    def good(self, result):
        self.assertEqual(result[0], 0, result[1])

    def refused(self, result, *said):
        self.assertEqual(result[0], 1, result[1])
        for text in said:
            self.assertIn(text, result[1])

    def rule_text(self):
        return self.sheets.section(self.sheets.text_of(RULE), "Links")

    def recorded(self, sheet=None):
        self.good(self.run_as("lead/sm1", "systems-manager", "map", self.map))
        self.good(self.run_as("lead/sm1", "systems-manager", "sheet", sheet or self.sheet))

    def started(self, sheet=None):
        self.recorded(sheet)
        self.good(self.run_as("work", "main", "start", sheet or self.sheet))

    def worked(self, text="# Result\n\nThis is the finished result of the test task, long enough to tell apart.\n", read=True):
        if read:
            self.saw("work", self.rule_text())
        self.used("work", "Write", {"file_path": self.out})
        with open(self.out, "w", encoding="utf-8") as f:
            f.write(text)

    def verdicts(self, sheet=None, method=True, quality=True):
        self.good(self.run_as("work", "main", "check", sheet or self.sheet))
        sheet, text = sheet or self.sheet, open(self.out, encoding="utf-8").read()
        looks = self.sheets.check_work(self.sheets.read_sheet(sheet))[1]
        if method:
            v = self.file("method.yaml", {"findings": [], "answers": [{"look": l, "answer": "The result is clear and short", "source": self.out} for l in looks]})
            self.saw("lead/sm2", text)
            self.good(self.run_as("lead/sm2", "systems-manager", "method", sheet, v))
        if quality:
            self.saw("lead", text)
            self.good(self.run_as("lead", "main", "quality", sheet, self.file("quality.yaml", {"findings": []})))

    def agent(self, text):
        return self.psql("pdlf_agent", text, ok=False)

    # ---- the twelve tests of the plan
    def test_01_start_without_a_job_sheet(self):
        self.good(self.run_as("lead/sm1", "systems-manager", "map", self.map))
        self.refused(self.run_as("work", "main", "start", self.sheet), "no recorded job sheet")
        run = self.psql("pdlf_checker", "UPDATE tasks SET status = 'in_progress', session = 'x', started_at = now()", ok=False)
        self.assertIn("has no job sheet and cannot start", run.stderr)

    def test_02_a_governing_rule_unopened(self):
        self.started(); self.worked(read=False)
        self.refused(self.run_as("work", "main", "close", self.sheet), "not opened in full", RULE)

    def test_03_a_report_that_claims_too_much(self):
        self.out = self.at + "/test-receipt.md"
        self.sheet = self.write_sheet()
        self.started()
        self.worked("# Receipt\n\n## Canonical files read\n\n| File | Applied |\n|---|---|\n| spec-translation | Every text of the result |\n")
        self.refused(self.run_as("work", "main", "close", self.sheet), "the receipt says it was read", "spec-translation")

    def test_04_an_open_finding(self):
        self.started(); self.worked(); self.good(self.run_as("work", "main", "check", self.sheet)); self.verdicts()
        self.psql("pdlf_agent", "INSERT INTO triage_findings (step_id, finding_id, triage_label) SELECT id, 'T-1', 'needs-triage' FROM steps")
        self.refused(self.run_as("work", "main", "close", self.sheet), "a finding is open: T-1")
        run = self.psql("pdlf_checker", "UPDATE tasks SET status = 'complete'", ok=False)
        self.assertIn("1 open finding", run.stderr)

    def test_05_only_one_pass(self):
        self.started(); self.worked(); self.verdicts(quality=False)
        self.refused(self.run_as("work", "main", "close", self.sheet), "no pass of the quality check")

    def test_06_a_pass_by_a_plain_command(self):
        self.started()
        for text in ("UPDATE tasks SET method_at = now()", "INSERT INTO tasks (project_slug, run, step_number, task_no, title) VALUES ('mb-1-fda','app1','33',2,'x')",
                     "DELETE FROM tasks", "ALTER TABLE steps DISABLE TRIGGER steps_guard", "SET ROLE pdlf_checker", "DROP TRIGGER steps_guard ON steps"):
            run = self.agent(text)
            self.assertNotEqual(run.returncode, 0, text)
            self.assertRegex(run.stderr, "permission denied|must be owner")

    def test_07_the_check_cannot_run(self):
        self.started(); self.worked()
        os.rename(self.records + "/p/work.jsonl", self.at + "/away")
        code, said = self.run_as("lead", "main", "check", self.sheet)
        self.assertEqual(code, 2, said)
        self.ledger = ["false"]
        self.assertEqual(self.run_as("lead", "main", "close", self.sheet)[0], 2)
        self.assertEqual(self.psql("postgres", "SELECT status, evidence_at IS NULL FROM tasks").stdout.strip(), "in_progress|t")

    def test_08_finished_work_that_breaks_a_rule(self):
        results = self.file("r.xml", "<testsuite><testcase name='one filled button'><failure/></testcase></testsuite>")
        sheet = self.write_sheet(checks=[{"rule": "spec-ui-standards section 9", "results": results}])
        self.started(sheet); self.worked()
        self.refused(self.run_as("work", "main", "close", sheet), "one filled button", "spec-ui-standards section 9")

    def test_09_a_rule_opened_too_late_or_not_again(self):
        self.started(); self.worked(read=False); self.saw("work", self.rule_text())
        self.refused(self.run_as("work", "main", "close", self.sheet), "opened only after the work it governs")
        self.setUp()
        self.started(); self.worked()
        self.add("work", {"type": "system", "subtype": "compact_boundary"})
        self.used("work", "Edit", {"file_path": self.out})
        self.refused(self.run_as("work", "main", "close", self.sheet), "after its memory was cleared")

    def test_10_a_note_for_later(self):
        self.started(); self.worked("# Result\n\nThe colour is to be decided in a later step.\n")
        self.refused(self.run_as("work", "main", "close", self.sheet), "a note leaves work for later")

    def test_11_a_step_with_a_task_open(self):
        close = "UPDATE steps SET status = 'complete' WHERE step_number = '33'"
        self.assertIn("has no task map and cannot close", self.agent(close).stderr)
        self.started()
        self.assertIn("1 task(s) that are not closed", self.agent(close).stderr)
        self.assertIn("LOCK", self.agent("UPDATE steps SET status = 'skipped' WHERE step_number = '33'").stderr)
        self.assertIn("LOCK", self.agent("INSERT INTO steps (project_slug, step_number, run, status) VALUES ('mb-1-fda','34','app1','complete')").stderr)
        self.assertIn("LOCK", self.agent("INSERT INTO steps (project_slug, step_number, run, status) VALUES ('mb-1-fda','03','app1','complete'); "
                                         "UPDATE steps SET step_number = '34' WHERE step_number = '03'").stderr)

    def test_12_a_task_that_meets_everything(self):
        self.started(); self.worked(); self.good(self.run_as("work", "main", "check", self.sheet)); self.verdicts()
        self.good(self.run_as("work", "main", "close", self.sheet))
        self.assertEqual(self.agent("UPDATE steps SET status = 'complete' WHERE step_number = '33'").returncode, 0)
        # a step opened again needs its tasks done again
        self.assertEqual(self.agent("UPDATE steps SET status = 'in_progress' WHERE step_number = '33'").returncode, 0)
        self.assertIn("no task map", self.agent("UPDATE steps SET status = 'complete' WHERE step_number = '33'").stderr)

    # ---- the rules behind them
    def test_who_may_pass(self):
        self.started(); self.worked()
        v = self.file("v.yaml", {"findings": [], "answers": []})
        self.refused(self.run_as("lead", "main", "method", self.sheet, v), "only the Systems Manager")
        self.refused(self.run_as("lead/x", "general-purpose", "method", self.sheet, v), "only the Systems Manager")
        self.refused(self.run_as("work", "main", "quality", self.sheet, v), "cannot pass that work")
        os.makedirs(self.records + "/p/work/subagents", exist_ok=True)
        self.refused(self.run_as("work/sm", "systems-manager", "method", self.sheet, v), "cannot pass that work")
        self.refused(self.run_as("work", "main", "sheet", self.sheet), "only the Systems Manager")

    def test_a_verdict_needs_reading_and_answers(self):
        self.started(); self.worked()
        v = self.file("v.yaml", {"findings": [], "answers": []})
        self.refused(self.run_as("lead/sm2", "systems-manager", "method", self.sheet, v), "evidence check has not passed")
        self.good(self.run_as("work", "main", "check", self.sheet))
        code, said = self.run_as("lead", "main", "show", "mb-1-fda", "app1", "33")
        self.assertIn("session work since 20", said)
        self.refused(self.run_as("lead/sm2", "systems-manager", "method", self.sheet, v), "did not open the finished work")
        self.saw("lead/sm2", open(self.out).read())
        self.refused(self.run_as("lead/sm2", "systems-manager", "method", self.sheet, v), "no answer with its source")
        v = self.file("v2.yaml", {"findings": ["The heading is wrong"]})
        self.refused(self.run_as("lead/sm2", "systems-manager", "method", self.sheet, v), "The heading is wrong")

    def test_work_changed_after_a_pass(self):
        self.started(); self.worked(); self.verdicts()
        self.worked("# Result\n\nThis text was changed after both of the passes were recorded for it.\n")
        self.refused(self.run_as("work", "main", "close", self.sheet), "changed after a pass")

    def test_a_changed_job_sheet(self):
        self.started(); self.worked(); self.verdicts()
        with open(self.sheet, "a", encoding="utf-8") as f:
            f.write("note: changed\n")
        self.refused(self.run_as("work", "main", "close", self.sheet), "not the one the Systems Manager recorded")
        self.good(self.run_as("lead/sm3", "systems-manager", "sheet", self.sheet))
        self.refused(self.run_as("work", "main", "close", self.sheet), "no pass of the Systems Manager")

    def test_a_job_sheet_that_leaves_out_a_rule(self):
        self.good(self.run_as("lead/sm1", "systems-manager", "map", self.map))
        self.refused(self.run_as("lead/sm1", "systems-manager", "sheet", self.write_sheet(leave_out=[])), "neither used nor left out", "d33-config.md")
        bad = self.write_sheet(checks=[{"rule": "x", "run": "../../evil.py; rm x"}])
        self.refused(self.run_as("lead/sm1", "systems-manager", "sheet", bad), "not a check program")

    def test_a_release_by_david(self):
        self.started()
        self.assertIn("only David", self.psql("pdlf_checker", "UPDATE tasks SET released_at = now(), release_reason = 'x'", ok=False).stderr)
        self.psql("pdlf_developer", "UPDATE tasks SET released_at = now(), release_reason = 'The check has a fault' WHERE task_no = 1")
        self.good(self.run_as("work", "main", "close", self.sheet))
        self.assertNotEqual(self.psql("pdlf_developer", "UPDATE tasks SET method_at = now()", ok=False).returncode, 0)

    def test_a_ticket(self):
        self.psql("pdlf_agent", "INSERT INTO steps (project_slug, step_number, run, ticket, status) VALUES ('mb-1-fda','35','app1','01-x','in_progress'), ('mb-1-fda','39','app1','01-x','in_progress')")
        close = "UPDATE steps SET status = 'complete' WHERE ticket = '01-x' AND step_number = '{}'"
        self.assertIn("no task map", self.agent(close.format("35")).stderr)
        self.psql("pdlf_checker", "INSERT INTO tasks (project_slug, run, step_number, ticket, task_no, title) VALUES ('mb-1-fda','app1','39','01-x',1,'Ticket'); "
                                  "UPDATE tasks SET sheet = 's', sheet_hash = 'h'; UPDATE tasks SET status = 'in_progress', session = 'w', started_at = now()")
        self.assertEqual(self.agent(close.format("35")).returncode, 0)
        self.assertIn("LOCK", self.agent(close.format("39")).stderr)

    def test_the_lock_cannot_be_removed_or_misled(self):
        for text in ("DROP TABLE tasks", "DROP TRIGGER steps_guard ON steps", "ALTER TABLE steps DISABLE TRIGGER ALL",
                     "DROP FUNCTION steps_guard() CASCADE", "SET session_replication_role = replica", "CREATE TABLE public.other (a int)"):
            self.assertNotEqual(self.agent(text).returncode, 0, text)
        misled = self.agent("CREATE TEMP TABLE tasks AS SELECT p.slug AS project_slug, 'app1'::text AS run, '33'::text AS step_number, "
                            "''::text AS ticket, 'complete'::text AS status FROM projects p; UPDATE steps SET status = 'complete' WHERE step_number = '33'")
        self.assertIn("LOCK", misled.stderr + misled.stdout)

    def test_work_sent_together_with_the_start(self):
        # Claude Code stamps every command of one message with one moment; and a memory cleared before the start does not matter
        self.recorded()
        self.saw("work", "earlier work"); self.add("work", {"type": "system", "subtype": "compact_boundary"})
        self.used("work", "Bash", {"command": f"python3 {SCRIPTS}/pdlf-task.py start {self.sheet}"})
        with open(f"{self.records}/p/work.jsonl", encoding="utf-8") as f:
            moment = json.loads(f.readlines()[-1])["timestamp"]
        with open(f"{self.records}/p/work.jsonl", "a", encoding="utf-8") as f:
            for kind, block in (("user", {"type": "tool_result", "content": self.rule_text()}),
                                ("assistant", {"type": "tool_use", "name": "Write", "input": {"file_path": self.out}})):
                f.write(json.dumps({"type": kind, "timestamp": moment, "message": {"content": [block]}}) + "\n")
        with open(self.out, "w", encoding="utf-8") as f:
            f.write("# Result\n\nThis is the finished result of the test task, long enough to tell apart.\n")
        env = dict(os.environ, CLAUDE_CODE_SESSION_ID="work", MB_SESSION_RECORDS=self.records, MB_LEDGER_TEST=json.dumps(self.command("pdlf_checker")))
        run = subprocess.run([sys.executable, f"{SCRIPTS}/pdlf-task.py", "start", self.sheet], capture_output=True, text=True, env=env)
        self.assertEqual(run.returncode, 0, run.stdout)
        self.good(self.run_as("work", "main", "check", self.sheet))

    def test_the_step_progress_log(self):
        os.environ["MB_PROGRESS_HOME"] = self.at
        self.addCleanup(os.environ.pop, "MB_PROGRESS_HOME", None)
        log = lambda: open(self.at + "/step-progress-log.md", encoding="utf-8").read()
        self.started()
        self.assertIn("🔄 Being done", log())
        self.assertIn("0 of 1 tasks done", log())
        self.worked()
        self.verdicts()
        self.assertIn("🔄 Checked, being closed", log())
        self.good(self.run_as("work", "main", "close", self.sheet))
        self.assertIn("✅ Done", log())
        self.assertIn("1 of 1 tasks done", log())
        self.psql("postgres", "INSERT INTO tasks (project_slug, run, step_number, task_no, title, created_at) "
                              "VALUES ('mb-1-fda', 'app1', '34', 1, 'The next step', now() + interval '1 minute')")
        self.good(self.run_as("work", "main", "progress", "mb-1-fda"))
        self.assertIn("The next step", log())
        self.assertNotIn("✅", log())                       # the list of the step before is cleared

    def test_steps_closed_before_the_lock_and_entries(self):
        self.psql("postgres", "ALTER TABLE steps DISABLE TRIGGER steps_guard; INSERT INTO steps (project_slug, step_number, run, status) VALUES ('mb-1-fda','22','app1','complete'); ALTER TABLE steps ENABLE TRIGGER steps_guard")
        self.assertEqual(self.agent("UPDATE steps SET notes_for_next_session = 'x' WHERE step_number = '22'").returncode, 0)
        self.assertEqual(self.agent("INSERT INTO steps (project_slug, step_number, run, status) VALUES ('mb-1-fda','04','f1','complete')").returncode, 0)


if __name__ == "__main__":
    unittest.main()
