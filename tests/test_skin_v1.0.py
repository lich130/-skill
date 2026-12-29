"""Regression tests for skin previews. Fixtures contain no personal data."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from master_and_split_turnaround import retinex_delight_albedo as estimate


class SkinPreview(unittest.TestCase):
    def setUp(self):
        self.skin = Image.new("RGB", (180, 80), (73, 43, 34))
        self.full = Image.new("L", self.skin.size, 255)
        self.ref = Image.new("L", self.skin.size, 0)
        self.ref.paste(255, (8, 8, 28, 55))

    def test_dark_matte_samples_no_global_lift(self):
        for color in [(73, 43, 34), (42, 30, 28), (69, 46, 51), (181, 148, 122)]:
            self.skin.paste(color, (0, 0, *self.skin.size))
            out = estimate(self.skin, self.full, self.ref)
            self.assertLessEqual(max(abs(a-b) for a,b in zip(color, out.getpixel((80, 72)))), 1)

    def test_excluded_pixels_and_backdrop(self):
        roi = (60, 47, 122, 79)
        self.skin.paste((24, 7, 18), roi)
        self.full.paste(0, roi)
        self.assertEqual(estimate(self.skin, self.full, self.ref).crop(roi).tobytes(),
                         self.skin.crop(roi).tobytes())
        self.skin.paste((38, 40, 44), (0, 0, 7, 80))
        self.assertEqual(estimate(self.skin).getpixel((1, 60)), (38, 40, 44))

    def test_invalid_sources_fail_without_fabricating_tone(self):
        with self.assertRaises(ValueError):
            estimate(self.skin, self.full, Image.new("L", self.skin.size))
        with self.assertRaises(ValueError):
            estimate(self.skin, Image.new("L", (17, 13)))
        with self.assertRaises(ValueError):
            estimate(Image.new("RGB", self.skin.size, "white"), self.full, self.ref)

    def test_shadow_glare_and_pigment(self):
        self.skin.paste((52, 30, 23), (55, 5, 96, 76))
        self.skin.paste((207, 191, 180), (120, 28, 124, 32))
        self.skin.putpixel((154, 52), (43, 21, 17))
        out = estimate(self.skin, self.full, self.ref)
        self.assertTrue(52 < out.getpixel((73, 36))[0] <= 75)
        self.assertLess(out.getpixel((122, 30))[0], 133)
        self.assertLess(out.getpixel((154, 52))[0], out.getpixel((156, 52))[0] - 14)

    def test_pair_cli_and_splits(self):
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            sheet = Image.new("RGB", (640, 200), (38, 40, 44))
            draw = ImageDraw.Draw(sheet)
            for x in range(64, 640, 128):
                draw.ellipse((x-48, 22, x+48, 178), fill=(82, 46, 38))
            sheet.save(base / "in.png")
            args = [sys.executable, str(ROOT / "scripts/master_and_split_turnaround.py"),
                    "--s3", str(base/"in.png"), "--s5", str(base/"in.png"),
                    "--output-dir", str(base/"out"), "--layout", "tripo",
                    "--width", "640", "--height", "200"]
            subprocess.run(args, check=True, capture_output=True)
            images = list((base/"out").glob("*.png"))
            self.assertEqual(len(images), 2)
            with Image.open(images[0]) as a, Image.open(images[1]) as b:
                self.assertEqual(a.size, (640, 200))
                self.assertEqual(a.tobytes(), b.tobytes())
                self.assertEqual(a.getpixel((64,100)), (82,46,38))
            splits = list((base/"out").glob("*/*/*.png"))
            self.assertEqual(len(splits), 10)
            self.assertEqual(sum("右侧面" in x.name for x in splits), 2)
            Image.new("RGB", (100, 200)).save(base/"bad.png")
            args[5] = str(base/"bad.png")
            self.assertNotEqual(subprocess.run(args, capture_output=True).returncode, 0)


if __name__ == "__main__":
    unittest.main()
