"""The validator must catch what it says it catches, and nothing it should not."""

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import validate  # noqa: E402  pylint: disable=wrong-import-position

SLOT = validate.UNWRITTEN_SLOT


def voices(*lines):
    """Return the failures for one strict chapter body."""
    failures = []
    validate.validate_voice_rules("BOOK.md", list(lines), failures)
    return [item.split(": ")[1] for item in failures]


class Validator(unittest.TestCase):
    """One case each for what slipped through before 28 December 2026."""

    def test_key_shapes(self):
        """Keys are joined here so this file holds no key-shaped text."""
        run = "abCD" * 9
        for start in ("ghp" + "_", "gho" + "_", "github" + "_pat_", "sk" + "-",
                      "sk" + "-ant-api03-", "sk" + "-proj-", "sk" + "_live_",
                      "rk" + "_test_", "xoxb" + "-", "npm" + "_", "AIza"):
            with self.subTest(start=start):
                self.assertTrue(any(shape.search("key " + start + run)
                                    for shape in validate.SECRET_SHAPES))
        for plain in ("a task-oriented-and-long-winded phrase", "sk-folding-cube-container-2",
                      "npm_config_registry_and_more"):
            self.assertFalse(any(shape.search(plain) for shape in validate.SECRET_SHAPES))

    def test_no_text_beside_a_question_in_a_reserved_slot(self):
        """A comment may ask him something. Nothing may follow it."""
        slot = ("**Voice: Justichuu.**", SLOT)
        self.assertEqual(voices(*slot, "<!-- What did you mean? -->"), [])
        self.assertEqual(voices(*slot, "<!-- One? --> <!-- Two? -->"), [])
        for line in ("<!-- q --> Machine words.", "<!--> Machine words. -->",
                     "<!-- q --!> Machine words. -->"):
            with self.subTest(line=line):
                self.assertEqual(voices(*slot, line), ["reserved-slot-holds-other-text"])

    def test_a_marker_never_becomes_the_passage_above(self):
        """Another person's words must not be counted under his name."""
        for marker in ("**Voice: Jos\u00e9.**", "**Voice: Bob**", "**voice: Bob.**",
                       "__Voice: Bob.__", "*Voice: Bob.*", "**Voice**: Bob.",
                       "> **Voice: Bob.**"):
            with self.subTest(marker=marker):
                self.assertIn("voice-not-in-contributors",
                              voices("**Voice: Justichuu.**", "Mine.", marker, "Theirs."))
                blocks = validate.voice_blocks(
                    ["**Voice: Justichuu.**", "Mine.", marker, "Theirs."])[0]
                self.assertEqual(blocks, [("Justichuu", ["Mine."])])

    def test_an_accented_name_can_register(self):
        """Anyone may hold a voice."""
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "CONTRIBUTORS.md").write_text(
                "| Jos\u00e9 | writing voice | link |\n", encoding="utf-8")
            with mock.patch.object(validate, "ROOT", Path(folder)):
                self.assertEqual(voices("**Voice: Jos\u00e9.**", "Hola."), [])

    def test_a_look_alike_name_cannot_register(self):
        """One letter here is Cyrillic, and reads the same."""
        forged = "Just\u0456chuu"
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "CONTRIBUTORS.md").write_text(
                f"| {forged} | writing voice | link |\n", encoding="utf-8")
            with mock.patch.object(validate, "ROOT", Path(folder)):
                self.assertNotIn(forged, validate.contributors())

    def test_a_home_folder_is_a_private_path(self):
        """On Linux too."""
        path = "/ho" + "me/somebody/notes.txt"
        self.assertTrue(any(shape.search(path) for shape in validate.PRIVATE_PATH_SHAPES))

    def test_links_are_reported(self):
        """A link to a folder or to nothing still publishes where it points."""
        with tempfile.TemporaryDirectory() as folder:
            try:
                os.symlink("nowhere", Path(folder, "broken"))
                os.symlink(folder, Path(folder, "folder"), target_is_directory=True)
            except OSError:
                self.skipTest("this machine may not make links")
            with mock.patch.object(validate, "ROOT", Path(folder)):
                self.assertEqual([p.name for p in validate.public_files()],
                                 ["broken", "folder"])


if __name__ == "__main__":
    unittest.main()
