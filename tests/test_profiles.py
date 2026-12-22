import unittest
from pathlib import Path
import validate as v


class Checks(unittest.TestCase):
    def test_syntax(self):
        for bad in ['{"x":1 "y":2}', '{"x":1,"x":2}', 'NaN']:
            with self.assertRaises(ValueError):
                v.parse(bad)

    def test_prompts(self):
        for bad in ["", "# Title", "Unstructured", "# Title\n<!-- placeholder -->"]:
            with self.assertRaises(ValueError):
                v.prompt(bad)
        v.prompt("# Title\nExplain what changed.")

    def test_privacy(self):
        for val in ["ghp_" + "x"*20, "sk-" + "x"*20, "name" + "@example.org",
                    "-----BEGIN " + "PRIVATE KEY-----"]:
            with self.assertRaises(ValueError):
                v.scan(val)

    def test_profiles(self):
        validator = v.build()
        for name in v.NAMES:
            src = Path("agents", name, "profile.json").read_text(encoding="utf8")
            v.profile(v.parse(src), name, validator)
            for field, key, bad in [('role','en',' '), ('mission','en',''),
                                    ('boundaries','human_in_the_loop',False),
                                    ('boundaries','allow_live_execution',True)]:
                data = v.parse(src)
                data[field][key] = bad
                with self.assertRaises(ValueError):
                    v.profile(data, name, validator)

    def test_paired_translations(self):
        validator = v.build()
        source = Path("agents/maia/profile.json").read_text(encoding="utf8")
        for lang, phrase in [("fr", "Expliquer"), ("he", "להסביר")]:
            for field in ("role", "mission"):
                with self.subTest(lang=lang, field=field):
                    data = v.parse(source)
                    data["role"].pop(lang, None)
                    data["mission"].pop(lang, None)
                    v.profile(data, "maia", validator)
                    data[field][lang] = phrase
                    with self.assertRaisesRegex(ValueError, "Incomplete translation"):
                        v.profile(data, "maia", validator)
                    for key in ("role", "mission"):
                        data[key][lang] = phrase
                    v.profile(data, "maia", validator)
