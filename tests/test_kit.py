"""Offline structure checks for the kit. Run: python3 -m unittest discover tests"""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGENT = ROOT / "agents" / "counterparty-desk.md"
SKILL_DIR = ROOT / "skills" / "consumer-claim"
TEMPLATE = ROOT / "templates" / "counterparty-profile.md"
EXAMPLE = ROOT / "examples" / "deposit-dispute"


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        raise AssertionError(f"{path.name}: no frontmatter block")
    fields = {}
    key = None
    for line in match.group(1).splitlines():
        top = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if top:
            key = top.group(1)
            fields[key] = top.group(2).strip()
        elif key:
            fields[key] += " " + line.strip()
    return fields


def headings(path, level="## "):
    return [line[len(level):].strip() for line in path.read_text(encoding="utf-8").splitlines()
            if line.startswith(level)]


class Manifests(unittest.TestCase):
    def test_marketplace_points_at_root_plugin(self):
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
        self.assertEqual(len(market["plugins"]), 1)
        entry = market["plugins"][0]
        self.assertEqual(entry["source"], "./")
        # Entry name and manifest name must match, or installs by name fail.
        self.assertEqual(entry["name"], plugin["name"])
        self.assertTrue(market["owner"]["name"])


class Agent(unittest.TestCase):
    def test_frontmatter_and_read_only(self):
        fm = frontmatter(AGENT)
        self.assertEqual(fm["name"], "counterparty-desk")
        self.assertTrue(fm["description"])
        tools = {t.strip() for t in fm["tools"].split(",")}
        self.assertFalse(tools & {"Write", "Edit", "Bash", "NotebookEdit"},
                         "the agent promises to be read-only")

    def test_template_path_exists(self):
        text = AGENT.read_text(encoding="utf-8")
        for rel in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]+)", text):
            self.assertTrue((ROOT / rel).is_file(), rel)

    def test_example_review_has_every_output_section(self):
        review = " ".join(headings(EXAMPLE / "review.md")).lower()
        for section in ["danger", "predicted reply", "per-ask table", "suggested edits",
                        "reserve list", "unverified"]:
            self.assertIn(section, review)


class Profile(unittest.TestCase):
    def test_template_covers_agent_intake(self):
        found = headings(TEMPLATE)
        for section in ["The Counterparty", "Your Records", "Governing Rules",
                        "Observed Habits", "Backfires"]:
            self.assertIn(section, found)

    def test_example_profile_matches_template(self):
        self.assertEqual(headings(EXAMPLE / "counterparty-profile.md"), headings(TEMPLATE))


class Skill(unittest.TestCase):
    def test_frontmatter(self):
        fm = frontmatter(SKILL_DIR / "SKILL.md")
        self.assertEqual(fm["name"], "consumer-claim")
        self.assertTrue(fm["description"])

    def test_referenced_files_exist(self):
        text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        refs = set(re.findall(r"`((?:assets|references)/[\w./-]+)`", text))
        self.assertTrue(refs)
        for rel in refs:
            self.assertTrue((SKILL_DIR / rel).is_file(), rel)

    def test_no_clean_result_without_a_search(self):
        # A recall or receipt check that was not run must be reported as such.
        text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("not checked", text)
        self.assertIn("unknown", text)

    def test_card_route_beyond_60_days(self):
        # The 60-day billing-error window must not be presented as the only card route.
        text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("1026.12(c)", text)
        self.assertIn("consumerfinance.gov/rules-policy/regulations/1026/12/", text)
        self.assertIn("still unpaid", text)


class NoPrivatePaths(unittest.TestCase):
    def test_no_absolute_home_paths_or_personal_mail(self):
        pattern = re.compile(r"/Users/|/home/\w|~/Documents|~/Library|@gmail\.com|@icloud\.com")
        for path in ROOT.rglob("*"):
            if path.is_file() and ".git" not in path.parts and path.suffix in {".md", ".json"}:
                self.assertIsNone(pattern.search(path.read_text(encoding="utf-8")), str(path))


if __name__ == "__main__":
    unittest.main()
