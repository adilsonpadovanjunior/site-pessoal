# V2.7 — atualização

Base: V2.6.1 + atualizações V2.6.2, V2.6.3 e V2.6.4. A versão completa contém os artigos de demonstração da base, não os artigos do seu GitHub. Use preferencialmente o ZIP de atualização sobre V2.6.4. Faça Fetch/Pull antes de copiar; preserve artigos, imagens, registros, docs/CNAME, .git e configurações pessoais. Revise o diff antes do commit. Não substitua a pasta inteira.

## Agenda
A agenda e publicação automática estão habilitadas em config/editorial.json. Horário de Brasília: seg/qua/sex 08h, ter/qui 12h, sáb 09h, dom 18h. GitHub usa UTC; execução pode atrasar. O workflow contém horários alternativos que são descartados antes de chamadas de API. Para horário fixo, use schedule_mode=fixed e fixed_hour=8, 9, 12 ou 18. Para desativar, schedule_enabled=false; para somente rascunhos, auto_publish=false. Não há sorteio de horário. A publicação diária depende de aprovação, fontes e orçamento. O limite estimado de US$5 e 40 imagens permanece; não é garantia de custo real. Não há recuperação automática de dias perdidos.

## Commodities
FRED CSV sem chave: Brent, WTI, Henry Hub (fonte EIA). Séries internacionais de soja, milho, trigo, cobre e café (FMI via FRED) e Yahoo Finance só são habilitadas com variável de repositório ALLOW_MARKET_DATA=true, após verificar permissões de uso de cada série. Não habilite sem verificar direitos. CONAB, USDA e Banco Mundial ainda não integrados; nenhuma série brasileira é simulada. Pautas conceituais de commodities disponíveis sem preços. As consultas reais não foram testadas neste ambiente. Datas mensais são referências, não datas de divulgação. O equilíbrio de categorias é uma preferência do planejamento, não uma cota rígida.

## Teste
python -m unittest discover -s tests
python python/automacao.py --fixture --category Commodities --count 5 --no-images
O fixture não publica nem usa APIs. Para teste real manual, selecione Commodities e deixe Publicar desmarcado. Os novos prompts preservam as restrições de imagens sem pessoas. Corrigida também uma substituição HTML que podia apagar tabelas e a palavra Fonte.
