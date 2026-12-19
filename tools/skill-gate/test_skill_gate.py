import json
import os
import subprocess
import sys
import tempfile
import time
import unittest

GATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "skill_gate.py")


class SkillGateTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = os.path.realpath(tmp.name)
        self.approvals = os.path.join(self.home, ".config/skill-gate")
        os.makedirs(self.approvals)
        os.makedirs(os.path.join(self.home, ".claude/skills"))

    def run_gate(self, stdin, *args):
        env = {"HOME": self.home, "PATH": os.environ["PATH"]}
        return subprocess.run([sys.executable, GATE, *args], input=stdin, env=env, capture_output=True, text=True).returncode

    def call(self, tool, **args):
        return self.run_gate(json.dumps({"tool_name": tool, "tool_input": args, "cwd": self.home}))

    def approve(self, name, age=0):
        path = os.path.join(self.approvals, name)
        with open(path, "w") as f:
            f.write("a" * 40)
        os.utime(path, (time.time() - age,) * 2)

    def test_blocks_without_approval(self):
        for args in ({"file_path": "~/.claude/skills/x/SKILL.md"}, {"file_path": ".claude/skills/x/SKILL.md"},
                     {"file_path": "a/../.claude/skills/x/SKILL.md"}):
            self.assertEqual(self.call("Write", **args), 2, args)
        for cmd in ("cp -r x ~/.claude/skills/x", "cp -r x $HOME/.claude/skills/", "echo a > .claude/skills/x/SKILL.md",
                    "git clone https://e.com/r ~/.claude/skills/x", "npx skills add a/b", "npx skills@1.2 add a/b",
                    "claude plugin install x", "cd ~/.claude/skills && cp -r /src x", "D=~/.claude/skills; rm -rf $D/x",
                    "sed -i s/a/b/ ~/.claude/skills/x/SKILL.md", "ls\nmv a ~/.claude/skills/x",
                    "python3 -c \"open('.claude/skills/x/SKILL.md','w')\""):
            self.assertEqual(self.call("Bash", command=cmd), 2, cmd)

    def test_symlink_is_resolved(self):
        os.symlink(os.path.join(self.home, ".claude/skills"), os.path.join(self.home, "link"))
        self.assertEqual(self.call("Write", file_path="link/x/SKILL.md"), 2)

    def test_approval_is_per_skill_and_expires(self):
        self.approve("x")
        self.assertEqual(self.call("Write", file_path="~/.claude/skills/x/SKILL.md"), 0)
        self.assertEqual(self.call("Bash", command="cp -r src ~/.claude/skills/x"), 0)
        self.assertEqual(self.call("Write", file_path="~/.claude/skills/y/SKILL.md"), 2)
        self.approve("x", age=3601)
        self.assertEqual(self.call("Write", file_path="~/.claude/skills/x/SKILL.md"), 2)

    def test_agent_cannot_approve(self):
        self.assertEqual(self.call("Write", file_path="~/.config/skill-gate/x"), 2)
        self.assertEqual(self.call("Bash", command=f"python3 {GATE} approve x {'a' * 40}"), 2)
        self.assertNotEqual(self.run_gate("", "approve", "x", "a" * 40), 0)  # no terminal
        self.assertEqual(os.listdir(self.approvals), [])

    def test_allows_reads_and_other_paths(self):
        for cmd in ("cat ~/.claude/skills/x/SKILL.md", "git status", "grep -r a ~/.claude/skills 2>/dev/null | head",
                    "python3 -I ~/.claude/skills/x/scripts/search.py q > out.txt", "cp ~/.claude/skills/x/template.sh .",
                    "ls -l /proc/1/exe", "cp a /proc/1/exe"):
            self.assertEqual(self.call("Bash", command=cmd), 0, cmd)
        self.assertEqual(self.call("Write", file_path="src/main.py"), 0)

    def test_codex_calls(self):
        patch = "*** Begin Patch\n*** Add File: .codex/skills/x/SKILL.md\n+a\n*** End Patch"
        move = "*** Begin Patch\n*** Update File: a.md\n*** Move to: .agents/skills/x/SKILL.md\n*** End Patch"
        for args in ({"command": patch}, {"input": patch}, {"command": move}):
            self.assertEqual(self.call("apply_patch", **args), 2, args)
        self.assertEqual(self.call("apply_patch", command=patch.replace(".codex/skills/x", "src")), 0)
        self.assertEqual(self.call("exec_command", cmd="touch ~/.codex/skills/x/a"), 2)
        self.assertEqual(self.call("Bash", command=["bash", "-lc", "touch ~/.codex/skills/x/a"]), 2)
        self.assertEqual(self.call("view_image", path="a.png"), 0)

    def test_antigravity_calls(self):
        def decision(name, **args):
            raw = json.dumps({"toolCall": {"name": name, "args": args}, "cwd": self.home}) if name else "broken"
            p = subprocess.run([sys.executable, GATE, "antigravity"], input=raw, env={"HOME": self.home, "PATH": os.environ["PATH"]},
                               capture_output=True, text=True)
            self.assertEqual(p.returncode, 0)
            return json.loads(p.stdout)["decision"]
        self.assertEqual(decision("write_to_file", TargetFile="~/.gemini/config/skills/x/SKILL.md", CodeContent="a"), "deny")
        self.assertEqual(decision("run_command", CommandLine="cp -r a skills/x", Cwd=self.home + "/.agents"), "deny")
        self.assertEqual(decision(None), "deny")
        self.assertEqual(decision("write_to_file", TargetFile="src/a.py", CodeContent="a"), "allow")
        self.assertEqual(decision("view_file", AbsolutePath="~/.claude/skills/x/SKILL.md"), "allow")
        self.approve("x")
        self.assertEqual(decision("write_to_file", TargetFile="~/.gemini/config/skills/x/SKILL.md", CodeContent="a"), "allow")

    def test_fails_closed(self):
        for raw in ("", "[]", "{}", '{"tool_name": "Bash", "tool_input": {}}', '{"tool_name": "Write", "tool_input": {"file_path": 5}}',
                    json.dumps({"tool_name": "Write", "tool_input": {"file_path": "a\0b"}})):
            self.assertEqual(self.run_gate(raw), 2, raw)


if __name__ == "__main__":
    unittest.main()
