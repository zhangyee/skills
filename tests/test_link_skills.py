import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/link-skills.sh"
SKILLS_DIR = ".agents/skills"


class LinkSkillsTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.home = self.root / "home"
        self.project = self.root / "current project"
        self.repo = self.root / "skills checkout"
        self.script = self.repo / "scripts/link-skills.sh"
        for directory in (self.home, self.project, self.script.parent):
            directory.mkdir(parents=True)
        shutil.copy2(SCRIPT, self.script)
        self.source = self.repo / "skills"
        self.skills = {"alpha": "alpha", "beta": "beta", "gamma": "group/gamma"}
        for name in (*self.skills.values(), "misc/old", "deprecated/old", "node_modules/old"):
            skill = self.source / name
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text(name)

    def run_script(self, *args, success=True):
        result = subprocess.run(
            ["bash", self.script, *args], cwd=self.project, env=dict(os.environ, HOME=str(self.home)),
            capture_output=True, text=True,
        )
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0, result.stdout)
        return result

    def assert_links(self, root, *names):
        dest = root / SKILLS_DIR
        self.assertEqual({p.name for p in dest.iterdir()}, set(names))
        for name in names:
            link = dest / name
            self.assertTrue(link.is_symlink())
            self.assertEqual(link.resolve(), self.source / self.skills[name])

    def test_global_install_and_remove(self):
        self.run_script()
        self.assert_links(self.home, "alpha", "beta", "gamma")
        self.run_script("remove", "--global", "alpha", "gamma")
        self.assert_links(self.home, "beta")
        self.run_script("install", "-g", "alpha", "beta")
        self.assert_links(self.home, "alpha", "beta")
        self.run_script("remove", "--all")
        self.run_script("remove")
        self.assert_links(self.home)
        self.assertEqual((self.source / "alpha/SKILL.md").read_text(), "alpha")

    def test_project_scopes_are_independent(self):
        other = self.root / "other project"
        other.mkdir()
        self.run_script("install", "--project", ".", "alpha", "gamma")
        self.run_script("install", "-p", "../other project", "--all")
        self.assert_links(self.project, "alpha", "gamma")
        self.assert_links(other, "alpha", "beta", "gamma")
        self.run_script("remove", "-p", ".", "alpha")
        self.run_script("remove", "--project", other)
        self.assert_links(self.project, "gamma")
        self.assert_links(other)
        self.assertFalse((self.home / SKILLS_DIR).exists())

    def test_conflicts_are_preserved_and_other_skills_are_processed(self):
        dest = self.home / SKILLS_DIR
        dest.mkdir(parents=True)
        (dest / "alpha").write_text("keep")
        (dest / "beta").symlink_to(self.project)
        self.run_script("install", success=False)
        self.assertTrue((dest / "gamma").is_symlink())
        self.run_script("remove", success=False)
        self.assertFalse((dest / "gamma").is_symlink())
        self.assertEqual((dest / "alpha").read_text(), "keep")
        self.assertEqual((dest / "beta").resolve(), self.project)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_only_matching_links_change(self):
        dest = self.project / SKILLS_DIR
        dest.mkdir(parents=True)
        relative = os.path.relpath(self.source / "alpha", dest)
        (dest / "alpha").symlink_to(relative)
        (dest / "beta").mkdir()
        (dest / "gamma").symlink_to("missing")
        (dest / "other").symlink_to(self.source / "beta")
        self.run_script("add", "-p", ".", success=False)
        self.assertEqual(os.readlink(dest / "alpha"), relative)
        self.run_script("uninstall", "-p", ".", success=False)
        self.assertFalse((dest / "alpha").is_symlink())
        self.assertEqual(list((dest / "beta").iterdir()), [])
        self.assertEqual(os.readlink(dest / "gamma"), "missing")
        self.assertEqual((dest / "other").resolve(), self.source / "beta")

    def test_invalid_requests_make_no_changes(self):
        for args in (("alpha", "unknown"), ("../alpha",), ("old",), ("--bad",),
                     ("--project",), ("--project", "missing"), ("--global", "-p", "."),
                     ("--all", "alpha")):
            with self.subTest(args=args):
                self.run_script(*args, success=False)
        self.run_script("remove", "--project", ".")
        self.assertEqual(list(self.home.iterdir()), [])
        self.assertEqual(list(self.project.iterdir()), [])

    def test_unknown_name_aborts_removal_before_unlinking(self):
        self.run_script("alpha", "beta")
        self.run_script("remove", "alpha", "unknown", success=False)
        self.assert_links(self.home, "alpha", "beta")

    def test_destination_cannot_redirect_into_sources(self):
        dest = self.project / SKILLS_DIR
        dest.parent.mkdir()
        dest.symlink_to(self.source / "alpha")
        self.run_script("--project", ".", "beta", success=False)
        self.assertFalse((self.source / "alpha/beta").is_symlink())
