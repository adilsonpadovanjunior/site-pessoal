# V2.8 — SEO e presença digital

Atualização sobre V2.7. Copie o conteúdo da pasta site_pessoal do ZIP de atualização para a raiz do repositório existente, após Fetch/Pull. Não substitua artigos, imagens, registros ou configuração editorial. O GitHub Actions reconstrói docs automaticamente. Não há novas chamadas de IA.

- Sitemap: https://adilsonpadovanjunior.com.br/sitemap.xml
- RSS: https://adilsonpadovanjunior.com.br/rss.xml
- robots.txt: https://adilsonpadovanjunior.com.br/robots.txt
- Search Console: adicione propriedade de domínio, valide TXT no Registro.br e envie sitemap.xml após deploy.
- Analytics: em python/config.py preencha GOOGLE_ANALYTICS_ID com o identificador G-... somente após criar propriedade e revisar a política de privacidade. Por padrão está desativado. A coleta depende de consentimento no navegador; recusar ou revogar desabilita novas medições. Revogação não apaga dados anteriores. A política deve ser revisada pelo responsável, inclusive contato e informações específicas do tratamento, antes de habilitar a coleta.
- LATTES e ORCID: preencher URLs reais em python/config.py. Não foram inventados identificadores.
- Artigos relacionados: até três da mesma categoria, sem chamadas de IA. Rascunhos não são publicados; demonstrações têm noindex e ficam fora do sitemap/RSS. Imagens de capa usam descrição genérica contextual quando não existe image_alt; miniaturas decorativas mantêm alt vazio.
- O domínio canônico foi definido como https://adilsonpadovanjunior.com.br. Não altere DNS nem CNAME para instalar esta versão.
- A versão completa inclui apenas os artigos de demonstração da base V2.7. Use o ZIP de atualização para preservar conteúdo real.
- Testes locais não confirmam indexação, deploy, consentimento em navegador real ou coleta Analytics. Não há garantia de posicionamento nem certificação LGPD.
