import sys, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
import yaml
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from artigos import carregar
import gerar_site

class HomePage(unittest.TestCase):
    def test_order_and_home(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            import shutil
            for folder in ('assets','templates'):
                shutil.copytree(gerar_site.ROOT/folder,root/folder)
            (root/'artigos').mkdir()
            for i in range(12):
                meta=dict(title=f'Artigo {i}',date='2026-12-13',category='Economia',image='economia.jpg',summary='Resumo',published_at=f'2026-12-13T12:{i:02}:00-03:00',featured=i==0)
                (root/'artigos'/f'artigo-{i}.md').write_text('---\n'+yaml.safe_dump(meta)+'---\nTexto',encoding='utf-8')
            a=carregar(root/'artigos')
            self.assertEqual(a[0]['slug'],'artigo-11')
            self.assertEqual(a[0]['date_display'],'13 de dezembro de 2026')
            with patch.object(gerar_site,'ROOT',root): gerar_site.gerar()
            html=(root/'docs/index.html').read_text()
            import re
            links=re.findall(r'href="artigos/(artigo-\d+)\.html"',html)
            self.assertEqual(links,[f'artigo-{i}' for i in range(11,2,-1)])

    def test_home_counts(self):
        import shutil, re
        for total in (6,9,12):
            with self.subTest(total=total), tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp)
                for folder in ('assets','templates'):
                    shutil.copytree(gerar_site.ROOT/folder,root/folder)
                (root/'artigos').mkdir()
                for i in range(total+1):
                    meta=dict(title=f'Artigo {i}',date='2026-12-13',category='Economia',image='economia.jpg',summary='Resumo',published_at=f'2026-12-13T12:{i:02}:00-03:00',draft=i==total)
                    (root/'artigos'/f'artigo-{i}.md').write_text('---\n'+yaml.safe_dump(meta)+'---\nTexto',encoding='utf-8')
                with patch.object(gerar_site,'ROOT',root): gerar_site.gerar()
                html=(root/'docs/index.html').read_text()
                links=re.findall(r'href="artigos/(artigo-\d+)\.html"',html)
                self.assertEqual(links,[f'artigo-{i}' for i in range(total-1,max(-1,total-10),-1)])
                self.assertEqual(html.count('class="card"'),min(6,total-3))
