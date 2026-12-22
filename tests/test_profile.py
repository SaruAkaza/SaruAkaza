import re
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "profile"))
import gen_stats  # noqa: E402


def repo(name, **sizes):
    return {"name": name, "isArchived": False,
            "languages": {"edges": [{"size": s, "node": {"name": n}} for n, s in sizes.items()]}}


class ProfileTest(unittest.TestCase):
    def test_images_are_valid_and_exist(self):
        for ref in re.findall(r'src="([^"]+)"', (ROOT / "README.md").read_text(encoding="utf-8")):
            self.assertTrue((ROOT / ref).is_file(), ref)
        for svg in (ROOT / "profile").glob("*.svg"):
            ET.parse(svg)

    def test_large_repo_does_not_dominate(self):
        share = dict(gen_stats.language_share([repo("a", JavaScript=9_000_000), repo("b", TypeScript=10), repo("vazio")]))
        self.assertEqual(share, {"JavaScript": .5, "TypeScript": .5})

    def test_no_languages(self):
        self.assertEqual(gen_stats.language_share([]), [])

    def test_api_error_raises_before_writing(self):
        response = mock.MagicMock()
        response.__enter__.return_value.read.return_value = b'{"errors":[{"message":"limite"}],"data":null}'
        before = (ROOT / "profile/activity.svg").read_bytes()
        with mock.patch("urllib.request.urlopen", return_value=response), self.assertRaises(RuntimeError):
            gen_stats.render(gen_stats.fetch("teste"))
        self.assertEqual(before, (ROOT / "profile/activity.svg").read_bytes())


if __name__ == "__main__":
    unittest.main()
