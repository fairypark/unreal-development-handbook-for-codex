"""Navigation and evidence boundaries, separate from evaluating a reader's choices."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
WORLD = SKILLS / "design-unreal-worlds-and-levels"
CASES = SKILLS / "analyze-unreal-development-cases"
QUALITY = SKILLS / "validate-unreal-production"
REFS = WORLD / "references"
CHAPTER = REFS / "04-world-level-design.md"
INDEX = REFS / "environment-design.ko.md"
WATER = REFS / "water-environments.ko.md"
CASE = CASES / "references/stormsea.ko.md"
STUDIES = CASES / "references/16-case-studies.md"
README = ROOT / "README.md"

# Required coverage, not a ceiling on future guide sections.
GUIDES = {
    WATER: "lakes rivers seas coasts surfing waterfalls",
    REFS / "terrain-relief.ko.md": "mountains cliffs canyons deserts dunes",
    REFS / "living-landscapes.ko.md": "forests grasslands wetlands",
    REFS / "terrain-transitions.ko.md": "caves underground portals boundaries",
}
LINK = re.compile(r"\[[^\]\n]*\]\(([^)\s]+)\)")
ANCHOR = re.compile(r'^<a id="([a-z0-9-]+)"></a>', re.M)


def read(path):
    return path.read_text(encoding="utf-8")


def links(source, excerpt=None):
    """Resolve inline links as the installed skill tree would, including #same-file."""
    for href in LINK.findall(read(source) if excerpt is None else excerpt):
        if href.startswith(("https://", "http://", "mailto:")):
            continue
        relative, _, fragment = unquote(href).partition("#")
        yield ((source.parent / relative).resolve() if relative else source, fragment)


def sections(path):
    parts = ANCHOR.split(read(path))
    return dict(zip(parts[1::2], parts[2::2]))


def anchors(path):
    # The linked chapter headings use simple Markdown slugs.
    headings = re.findall(r"^#{1,6} (.+)$", read(path), re.M)
    return set(ANCHOR.findall(read(path))) | {
        re.sub(r"[^\w -]", "", text.lower()).replace(" ", "-")
        for text in headings
    }


class EnvironmentDesignTests(unittest.TestCase):
    def test_discovery_from_skill_chapter_and_table_of_contents(self):
        for source in (README, WORLD / "SKILL.md", CHAPTER):
            with self.subTest(source=source):
                paths = {path for path, _ in links(source)}
                self.assertTrue({INDEX, *GUIDES, CASE} <= paths)
        self.assertIn((CHAPTER, "environment-decisions"), links(
            SKILLS / "reason-about-unreal-development/SKILL.md"))
        self.assertIn((INDEX, ""), links(QUALITY / "SKILL.md"))
        for name in ("judgment-evaluation.md", "judgment-evaluation.ko.md"):
            self.assertIn((INDEX, ""), links(QUALITY / "references" / name))

    def test_index_rows_reach_distinct_decisions(self):
        rows = [line for line in read(INDEX).splitlines() if line.startswith("| [")]
        primary = [next(links(INDEX, line)) for line in rows]
        self.assertIn((WATER, "diving"), links(INDEX))
        self.assertIn("FloorCheck.json", sections(WATER)["diving"])
        for guide, topics in GUIDES.items():
            self.assertIn((INDEX, ""), links(guide))
            for key in topics.split():
                with self.subTest(guide=guide, topic=key):
                    self.assertEqual(primary.count((guide, key)), 1)
                    topic = sections(guide)[key]
                    self.assertRegex(topic, r"(?m)^## .+")
                    self.assertRegex(topic, r"수용 기준|대표 구간과 판별")
                    self.assertIn("https://", topic)
                    # Some retained cases are in the domain chapter or a build review.
                    self.assertTrue(any(
                        path.is_relative_to(CASES) or path == CHAPTER
                        or path.name == "ue-5-9-preview.ko.md"
                        for path, _ in links(guide, topic)
                    ))

    def test_level_outcomes_return_to_design(self):
        for source in (CASES / "SKILL.md", CHAPTER, INDEX,
                       QUALITY / "references/12-validation-testing-debugging.md"):
            self.assertIn((STUDIES, "learning-from-a-level"), links(source))
        self.assertIn((INDEX, "reuse"), links(STUDIES))
        self.assertIn((CASE, ""), links(STUDIES))
        self.assertIn((STUDIES, "stormsea"), links(CASE))
        self.assertIn((CASE, ""), links(CASES / "SKILL.md"))
        decisions = sections(WATER)
        observations = sections(CASE)
        for decision, observation in (
            ("lakes", "contact"), ("contact", "contact"),
            ("seas", "scale"), ("coasts", "shore"),
            ("surfing", "transfer"), ("rivers", "effects"),
        ):
            with self.subTest(decision=decision):
                self.assertIn((CASE, observation), links(WATER, decisions[decision]))
        transfers = set(links(CASE, observations["transfer"]))
        for decision in ("lakes", "seas", "surfing", "coasts"):
            self.assertIn((WATER, decision), transfers)
        for chapter, anchor in (("10-rendering", "view"),
                                ("11-performance-scalability", "cost")):
            source = QUALITY / f"references/{chapter}.md"
            self.assertIn((CASE, anchor), links(source))

    def test_evidence_is_scoped_to_the_right_experiment(self):
        notes = sections(CASE)
        for key, terms in {
            "scale": ("Swell/verification.json", "중앙값"),
            "contact": ("measurements.json", "기준 수식", "흘수선"),
            "effects": ("StormSea-Niagara-PIE.csv", "Verification.json"),
            "shore": ("WaterLab", "transects.json", "단방향"),
            "view": ("Ocean53", "미검증"),
            "cost": ("GPU.json", "PIE", "95백분위", "패키지"),
            "transfer": ("미실행",),
        }.items():
            with self.subTest(section=key):
                for term in terms:
                    self.assertIn(term, notes[key])
        self.assertNotRegex(read(CASE), r"(?i)[A-Z]:[/\\]|\.jsonl\b|\.codex[/\\]")

    def test_internal_links_and_fragments_resolve_without_the_project(self):
        sources = [INDEX, CASE, *GUIDES, CHAPTER, STUDIES, README,
                   WORLD / "SKILL.md", CASES / "SKILL.md", QUALITY / "SKILL.md",
                   SKILLS / "reason-about-unreal-development/SKILL.md",
                   SKILLS / "design-unreal-automation-and-pcg/references/09-procedural-systems-pcg.md",
                   QUALITY / "references/10-rendering.md",
                   QUALITY / "references/11-performance-scalability.md",
                   QUALITY / "references/12-validation-testing-debugging.md",
                   QUALITY / "references/judgment-evaluation.md",
                   QUALITY / "references/judgment-evaluation.ko.md"]
        for source in sources:
            ids = ANCHOR.findall(read(source))
            self.assertEqual(len(ids), len(set(ids)), source)
            for target, fragment in links(source):
                with self.subTest(source=source.name, target=target, fragment=fragment):
                    self.assertTrue(target.is_relative_to(ROOT if source == README else SKILLS))
                    self.assertTrue(target.exists())
                    if fragment:
                        self.assertIn(fragment, anchors(target))


if __name__ == "__main__":
    unittest.main()
