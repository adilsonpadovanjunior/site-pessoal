import sys, unittest, tempfile, shutil, json, re
from pathlib import Path
from unittest.mock import patch
import xml.etree.ElementTree as ET
import yaml
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
import gerar_site
class SEO(unittest.TestCase):
 def test_build(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp)
   for folder in ('assets','templates'): shutil.copytree(gerar_site.ROOT/folder,root/folder)
   (root/'artigos').mkdir()
   for slug,extra in [('real',{}),('demo',{'demo':True}),('draft',{'draft':True}),('related',{})]:
    meta=dict(title='Economia & dados',summary='Análise < teste',date='2026-12-13',category='Economia',image='economia.jpg',**extra)
    (root/'artigos'/f'{slug}.md').write_text('---\n'+yaml.safe_dump(meta)+'---\nTexto',encoding='utf-8')
   with patch.object(gerar_site,'ROOT',root): gerar_site.gerar()
   out=root/'docs'; html=(out/'artigos/real.html').read_text()
   self.assertIn('https://adilsonpadovanjunior.com.br/artigos/real.html',html)
   self.assertIn('related.html',html); self.assertNotIn('googletagmanager',html)
   schema=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',html).group(1)); self.assertEqual(schema['@graph'][-1]['@type'],'Article')
   sitemap=ET.parse(out/'sitemap.xml'); locs=[e.text for e in sitemap.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]; self.assertTrue(any(x.endswith('/real.html') for x in locs)); self.assertFalse(any(x.endswith(('/demo.html','/draft.html')) for x in locs))
   self.assertEqual(len(ET.parse(out/'rss.xml').findall('./channel/item')),2)
   self.assertIn('noindex,follow',(out/'artigos/demo.html').read_text()); self.assertFalse((out/'artigos/draft.html').exists())
   with patch.object(gerar_site,'ROOT',root),patch.object(gerar_site.cfg,'GOOGLE_ANALYTICS_ID','G-TEST123'): gerar_site.gerar()
   self.assertIn('data-measurement-id="G-TEST123"',(out/'index.html').read_text())
