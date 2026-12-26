"""GA4 is off: no public page, source or config may load Google Analytics.

This game's site ships with no analytics at all — that is the promise the
privacy copy makes, so the gate is the reverse of a coverage test: the loader,
the measurement ID and any gtag call must be absent from every file that could
reach a browser (generated HTML, sources, config). If someone adds GA4 back,
this fails and the privacy copy must change in the same breath.

Run: python3 -m unittest discover -s tests
"""
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GA_ID = "G-XG4BH800J0"
LOADER = "googletagmanager.com/gtag/js"
NEEDLES = (LOADER, "gtag(", "dataLayer", "Google Analytics", "googletagmanager", GA_ID)
# What a browser could load or a reader could see: generated HTML plus the sources that build it.
# The tests own the banned strings themselves, so they are excluded.
SKIP_TOP = (".git", "vendor", "ops", "node_modules", "__pycache__", "tests")
TEXT_SUFFIXES = (".html", ".js", ".css", ".json", ".md", ".txt", ".xml", ".py")


def shipped_text_files():
    for p in sorted(REPO.rglob("*")):
        if not p.is_file() or p.suffix not in TEXT_SUFFIXES:
            continue
        rel = p.relative_to(REPO)
        if rel.parts[0] in SKIP_TOP:
            continue
        yield rel.as_posix(), p.read_text(encoding="utf-8", errors="replace")


class GtagAbsent(unittest.TestCase):
    def test_files_are_discovered(self):
        self.assertTrue(list(shipped_text_files()), "no text files found — wrong REPO path?")

    def test_no_gtag_or_analytics_anywhere(self):
        for rel, text in shipped_text_files():
            for needle in NEEDLES:
                with self.subTest(path=rel, needle=needle):
                    self.assertNotIn(needle, text, "%s still references GA4 (%r)" % (rel, needle))

    def test_no_measurement_id_pattern_in_build_output(self):
        # Any GA4 measurement ID (not just the old one) would be a regression.
        pat = re.compile(r"G-[A-Z0-9]{8,}")
        for rel, text in shipped_text_files():
            if not rel.endswith(".html"):
                continue
            with self.subTest(path=rel):
                self.assertEqual(pat.findall(text), [], "%s carries a measurement ID" % rel)


if __name__ == "__main__":
    unittest.main()
