import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from main import Vault,normalize

class LinkTests(unittest.TestCase):
    def test_vault(self):
        with TemporaryDirectory() as d:
            path=Path(d)/'links.json'; v=Vault(path); v.add('https://github.com/','GitHub')
            with self.assertRaises(ValueError): v.add('https://github.com#top','Duplicate')
            self.assertEqual(Vault(path).search('coding')[0]['title'],'GitHub')
            v.remove(1); self.assertEqual(v.items,[])
    def test_url(self):
        with self.assertRaises(ValueError): normalize('file:///x')
