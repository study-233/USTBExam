"""Compile the public example with Tectonic and inspect both editions."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]


class BookletTest(unittest.TestCase):
    def test_editions(self):
        example = (ROOT / "booklet.tex").read_text(encoding="utf-8")
        for answers, pages in [(False, 1), (True, 2)]:
            with self.subTest(answers=answers), tempfile.TemporaryDirectory() as dest:
                folder = Path(dest)
                for source in ["USTBExam.cls", "ustbexam-booklet.sty"]:
                    shutil.copy(ROOT / source, folder)
                tex = example.replace("answers=true", f"answers={str(answers).lower()}")
                (folder / "test.tex").write_text(tex, encoding="utf-8")
                args = ["tectonic", "-X", "compile", "--untrusted", "--keep-logs"]
                if os.getenv("OFFLINE"):
                    args.append("-C")
                subprocess.run([*args, "test.tex"], cwd=folder, check=True)
                log = (folder / "test.log").read_text(encoding="utf-8")
                for error in ("Overfull", "Missing character", "undefined references"):
                    self.assertNotIn(error, log)
                pdf = PdfReader(folder / "test.pdf")
                self.assertEqual(len(pdf.pages), pages)
                self.assertEqual("key" in pdf.named_destinations, answers)
                self.assertIn("choice", pdf.named_destinations)
                self.assertIn("calc", pdf.named_destinations)
                for page in pdf.pages:
                    for ref in page.get("/Annots", []):
                        action = ref.get_object()["/A"]
                        self.assertEqual(action["/S"], "/GoTo")
                        self.assertIn(action["/D"], pdf.named_destinations)


if __name__ == "__main__":
    unittest.main()
