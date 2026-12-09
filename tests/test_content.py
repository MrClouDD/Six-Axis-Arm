"""Pins accuracy and credit fixes on the site's Markdown sources (final review, 2026-12-03)."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_site  # noqa: E402


def read(rel: str) -> str:
    return (ROOT / rel).read_text()


def flat(text: str) -> str:
    return " ".join(text.split())


class Credit(unittest.TestCase):
    def test_no_annin_ui_screenshot_hosted(self):
        self.assertFalse((ROOT / "assets/images/hmi-screenshot.png").exists())
        self.assertNotIn("hmi-screenshot", read("assets/provenance.csv"))
        self.assertNotIn("hmi-screenshot", read("scripts/prepare_media.sh"))

    def test_opto_diagnosis_credited_to_chris_annin(self):
        home = flat(read("index.md"))
        self.assertNotIn("I traced it to one unplugged jumper", home)
        self.assertIn("pointer from Chris Annin", home)
        self.assertIn("Chris Annin pointed to", flat(read("credits.md")))
        self.assertIn("Chris Annin pointed to the unplugged OPTO jumper", flat(read("arm.md")))

    def test_credits_photo_claim_is_scoped(self):
        credits = flat(read("credits.md"))
        self.assertNotIn("All photos and diagrams on this site are my own", credits)
        self.assertIn("All photos and diagrams on these pages are my own", credits)

    def test_provenance_list_not_published(self):
        self.assertIn("assets/provenance.csv", read("_config.yml"))


class Accuracy(unittest.TestCase):
    def test_ramp_is_in_jog_slices(self):
        story = flat(read("arm.md"))
        self.assertNotIn("eight steps", story)
        self.assertIn("eight jog slices", story)

    def test_serial_trace_told_right(self):
        story = flat(read("arm.md"))
        self.assertNotIn("the thread that sent it", story)
        self.assertIn("I had added the day before", story)

    def test_no_overbroad_claims(self):
        home, story = flat(read("index.md")), flat(read("arm.md"))
        self.assertNotIn("comparable industrial arm", home)
        self.assertNotIn("jogging safe", home)
        self.assertNotIn("The 167 automated tests run against fake firmware", story)
        self.assertNotIn("passed every check", story)


class Drafts(unittest.TestCase):
    def draft_pages(self):
        pages = list((ROOT / "guide").glob("*.md")) + [ROOT / "troubleshooting.md"]
        return [p for p in pages if re.search(r"^published: false$", p.read_text(), re.M)]

    def test_every_draft_page_shows_the_banner(self):
        drafts = self.draft_pages()
        self.assertTrue(drafts)
        for p in drafts:
            self.assertIn(check_site.DRAFT_BANNER, flat(p.read_text()), p.name)

    def test_unsupported_draft_steps_are_marked(self):
        self.assertRegex(read("guide/requirements.md"), r"wmctrl.*CONFIRM")
        self.assertIn("CONFIRM", read("troubleshooting.md").split("## A limit switch")[1].split("##")[0].split("**Fix:**")[0])
        self.assertRegex(read("guide/run-a-program.md"), r"▶.*\n?.*CONFIRM|CONFIRM.*▶")


if __name__ == "__main__":
    unittest.main()


class Structure(unittest.TestCase):
    def test_earlier_robots_page(self):
        page = flat(read("earlier-robots.md"))
        for text in ("Runt Rover", "summer 2025", "mBot Ultimate", "overvolt",
                     "rover.jpg", "balancer-1.mp4", "balancer-2.mp4"):
            self.assertIn(text, page)

    def test_story_has_no_earlier_robots(self):
        self.assertNotIn("Runt Rover", read("arm.md"))

    def test_no_story_links(self):
        for rel in ("index.md", "credits.md", "earlier-robots.md", "_includes/topbar.html"):
            self.assertNotIn("'/story/'", read(rel), rel)

    def test_arm_page_sections(self):
        headings = [line.lstrip("#").strip() for line in read("arm.md").splitlines()
                    if line.startswith("#")]
        order = ["Hardware", "The build", "How the arm is controlled", "Four hardware faults",
                 "Software", "The runaway jog"]
        self.assertEqual([h for h in headings if h in order], order)

    def test_joints_table_in_guide(self):
        self.assertIn("Human analogue", read("guide/jog.md"))
        self.assertNotIn("Human analogue", read("arm.md"))

    def test_arm_page_reader_fixes(self):
        arm = flat(read("arm.md"))
        self.assertIn("J1, the base", arm)
        self.assertNotIn("seen from behind", arm)

    def test_balancer_caption(self):
        page = read("earlier-robots.md")
        self.assertIn("Perfectly balancing on its own.", page)
        self.assertNotIn("Driving while balancing", page)

    def test_arm_page_top(self):
        arm = read("arm.md")
        headings = [line.lstrip("#").strip() for line in arm.splitlines() if line.startswith("## ")]
        order = ["Hardware", "Software", "Why this arm", "Where it stands"]
        self.assertEqual([h for h in headings if h in order], order)
        self.assertLess(arm.index("arm-demo.mp4"), arm.index("What I did"))
        self.assertLess(arm.index("What I did"), arm.index("## Hardware"))
        for anchor in ("#the-build", "#four-hardware-faults", "#smooth-controller-jogging-on-linux",
                       "#the-runaway-jog", "#three-firmware-bugs-found-on-the-arm"):
            self.assertIn(f'href="{anchor}"', arm)
        self.assertNotIn("<details open", arm)
        video = re.search(r"<video[^>]*arm-demo\.mp4[^>]*>", arm).group(0)
        self.assertNotIn("autoplay", video)
        self.assertFalse(any(line.startswith("Skills") for line in arm.splitlines()))
        built = next(line for line in arm.splitlines() if line.startswith("Built with"))
        for text in ("C++", "Python", "Claude Code"):
            self.assertIn(text, built)
        self.assertTrue(any(line.startswith("My part") for line in arm.splitlines()))
        self.assertIn("PID controller myself in C++", flat(read("earlier-robots.md")))

    def test_summary_claims_match_body(self):
        arm = read("arm.md")
        self.assertNotIn("backed by 167", arm)
        faults = next(line for line in arm.splitlines() if "four hardware faults" in line.lower()
                      and "<li>" in line)
        self.assertIn("Chris Annin", faults)

    def test_arm_top_polish(self):
        arm = read("arm.md")
        video = re.search(r"<video[^>]*arm-demo\.mp4[^>]*>", arm).group(0)
        self.assertIn('width="478"', video)
        self.assertIn('height="720"', video)
        self.assertRegex(arm, r"<h2[^>]*>What I did</h2>")
        self.assertFalse((ROOT / "assets/images/arm-back.jpg").exists())
        self.assertNotIn("arm-back", read("assets/provenance.csv") + read("scripts/prepare_media.sh"))
