# Site pessoal — Adilson Padovan Junior

Blog estático em Python, Jinja2 e Markdown. Paleta azul-marinho, cinza e branco. A pasta `docs` já contém o site gerado.

## Primeira publicação (Windows)
1. Extraia a pasta `site_pessoal` dentro de `portal_github`.
2. No GitHub Desktop, crie um repositório local nessa pasta (ou use Add Local Repository e a opção de criar repositório se necessário). Não sobrescreva um repositório existente. A pasta `.git` é criada pelo Git, não vem no ZIP.
3. Abra o terminal na pasta `site_pessoal` e execute:
   ```
   py -m pip install -r requirements.txt
   py python/gerar_site.py
   py -m http.server 8000 --directory docs
   ```
4. Abra http://localhost:8000 no navegador. Ctrl+C encerra o servidor.
5. Faça commit e Publish repository no GitHub Desktop, com visibilidade pública se desejar GitHub Pages gratuito.
6. No GitHub, Settings > Pages > Build and deployment > Deploy from a branch. Selecione `main` e `/docs`, depois Save. Aguarde o endereço informado pelo GitHub.

## Personalização
Edite `python/config.py` para configurar redes sociais e e-mail. Os links não confirmados estão vazios. A foto é representada por iniciais; as capas JPG são recortes ilustrativos do conceito visual gerado por IA. Os quatro artigos são demonstrações, não publicações reais do autor. Substitua-os antes da divulgação pública.

## Novo artigo
Copie um Markdown de `artigos/`, altere o nome (letras minúsculas, números e hífens), metadados e texto. Use uma das categorias Economia, Finanças ou IA e Dados. Coloque a imagem em `assets/imagens/`. Use `draft: true` para não gerar a página. Use `featured: true` para destaque. Remova `demo: true` apenas quando o conteúdo estiver revisado. Execute novamente `py python/gerar_site.py`, revise, faça commit e push.

Não edite `docs` manualmente: ela é regenerada. Para rascunhos privados, use a pasta ignorada `rascunhos/`; arquivos de origem em repositório público são visíveis mesmo com draft true. Não envie chaves de API. Use apenas conteúdo revisado. O renderizador escapa HTML bruto. IA, newsletter, domínio próprio e automações futuras não estão implementados.

## Atualização V1.1
Faça backup antes de substituir os arquivos. Não apague .git. Configure FOTO em python/config.py com o nome de uma fotografia real colocada em assets/imagens. As capas são provisórias e não documentam fatos reais. O carrossel é manual.

## V1.2
Layout editorial compacto, com largura máxima de 1190 px, tipografia e cartões menores e ajustes responsivos.

## V1.3
Destaques com fotografia em cor natural à direita e degradê CSS automático à esquerda; transições suaves e acabamento editorial. Não é necessário editar a imagem para aplicar o degradê.

## V2 — Automação editorial

Preserva o design V1.3. Sem agentes ou SQLite. O histórico vem dos Markdown. A seleção usa os últimos 40 artigos, intervalo mínimo de 14 dias por tema e revisão por IA; não garante originalidade absoluta. Fontes iniciais: SGS/BCB (Selic, IPCA, câmbio), yfinance (Ibovespa e soja, desabilitados até autorização de redistribuição) e pautas educacionais. Focus, notícias e calendário não estão integrados nesta versão. As capas existentes são reutilizadas; gráficos são gerados pelo Python.

### Instalação no repositório existente
1. Faça Pull origin no GitHub Desktop antes de copiar os arquivos. Faça backup. Copie o conteúdo da pasta do ZIP para `site-pessoal`, sem criar uma subpasta e sem apagar `.git`, `.gitattributes` ou `docs/CNAME`. Preserve artigos e configurações que você personalizou depois da V1.3. Não envie o ZIP ao GitHub.
2. Em Settings > Pages, mantenha o domínio personalizado e altere Source para **GitHub Actions** (não branch /docs). Confirme o domínio e HTTPS após a implantação.
3. Settings > Secrets and variables > Actions > New repository secret: `OPENAI_API_KEY`. Nunca coloque a chave em arquivo ou commit. A API é cobrada separadamente do ChatGPT. O modelo é configurável em `config/editorial.json`.
4. Faça commit e push. Em Actions, execute `Publicar site manual` se necessário. Depois execute `Automação editorial` > Run workflow, com publicar desmarcado. Baixe o artefato `rascunho-editorial` ao terminar. O repositório público pode expor artefatos e logs; não use informações confidenciais.
5. Para aprovar um rascunho: copie o Markdown para a categoria em `artigos/`, copie o PNG para `assets/imagens/`, ajuste o caminho do gráfico no Markdown para `../assets/imagens/NOME.png` e altere `draft: false`. Revise fontes, texto e imagem. Commit e push. O workflow manual gera e publica o site.
6. Para liberar automação integral, altere `auto_publish` para true em `config/editorial.json`. Agenda segunda, quarta e sexta às 13:17 UTC (10:17 Brasília). Pode atrasar. O workflow manual também permite publicação imediata. Se não houver pauta elegível ou se a revisão falhar, não publica. GitHub pode desativar agendamentos em repositórios públicos inativos.
7. Para habilitar yfinance, crie a variável Actions `ALLOW_MARKET_DATA=true` somente após verificar os direitos de redistribuição. Dados e gráficos publicados são públicos.

### Teste local sem API
`python python/automacao.py --fixture` gera um rascunho sintético e gráfico; nunca publica. `python python/gerar_site.py` reconstrói docs. Para execução real local, configure a variável de ambiente OPENAI_API_KEY fora do código. Em Windows pode ser necessário instalar tzdata (`pip install tzdata`).

### Limitações
Revisão automatizada não substitui revisão humana. Não há garantia de ausência de alucinações. Os dados são verificados quanto a disponibilidade e idade, não auditados independentemente. Não há execução ao vivo das APIs no teste de distribuição. O GitHub Actions precisa de permissão para escrever na main e implantar Pages; proteções de branch podem impedir o commit. Se ocorrer falha, consulte Actions. Não publique os artigos demonstrativos como se fossem análises reais.

## V2.1 — Operação atual (prevalece sobre instruções anteriores)
Design preservado. Em Settings > Pages selecione GitHub Actions. Configure o secret OPENAI_API_KEY. Em Actions > Automação editorial > Run workflow, escolha quantidade (até cinco), categoria, assunto opcional, imagens e publicação. Para teste gratuito marque teste_sem_api; dados sintéticos nunca são publicados. Para teste real deixe publicar desmarcado e baixe o artefato. Para publicar rascunho aprovado, copie Markdown à categoria correta, altere draft para false e copie imagens à pasta assets/imagens; os caminhos internos já estão prontos para o site. Metadados de rascunhos reais ficam em registros/historico.jsonl (públicos em repo público); apague entradas se desejar liberar novamente pautas de teste. A execução pode produzir menos artigos se não houver pautas elegíveis ou aprovação.

Agenda desativada inicialmente: configure schedule_enabled e auto_publish em config/editorial.json para true quando estiver satisfeito. Cron: 10:17 Brasília, seg/qua/sex. Modelos configuráveis: Luna, Terra e Flare, qualidade média, capa WebP 1200x675. Custos são reservas estimadas por chamada, inclusive falhas, não faturamento real. Ajuste estimativas conforme tabela vigente e configure limites/alertas também na conta da API. O registro mensal é persistido inclusive em execução de rascunhos; falhas de push ou cancelamento podem impedir persistência. Não é teto garantido da cobrança. Focus usa mediana IPCA para ano corrente; acesso real ainda precisa ser testado. Marcadores numéricos são substituídos por valores calculados, mas revisão semântica continua necessária. Fontes de mercado permanecem desativadas por padrão. Não há coleta de notícias nem calendário econômico nesta versão. A revisão automática não garante exatidão. Artigos demonstrativos originais permanecem; revise ou retire antes de divulgação. Não envie informações privadas em assuntos ou prompts.

## V2.2 — Correções
Validação aceita Markdown comum, listas numeradas e valores literais idênticos aos fatos; marcadores continuam preferidos. Até três tentativas por pauta, com feedback. Falhas Python agora propagam pelo pipefail; ausência de artigo aprovado é informada sem deploy. Focus filtra ano localmente e registra HTTP status em falhas; acesso real não verificado. Revisão semântica não garante exatidão. Preserve registros e artigos existentes ao atualizar; não substitua a pasta .git.

## V2.3
Validação de anos conforme data da execução e observações; consulta Focus com janela e filtro alternativo, sem misturar bases de cálculo; até duas pautas adicionais por execução, três tentativas por pauta. Rejeições ficam no artefato rascunho-editorial (diagnostico.jsonl). Execução manual sem artigos aprovados sinaliza falha. Testes unitários antes da geração. A consulta Focus ainda requer confirmação real no GitHub. Atualize sem sobrescrever registros, artigos novos ou .git.

## V2.4
A revisão contextual por IA substitui a lista rígida de números. Até cinco versões por pauta, com feedback e texto anterior; marcadores desconhecidos e formatos inseguros continuam bloqueados. A revisão por IA não garante exatidão. Modelo visual atualizado para gpt-image-2.6-flare, qualidade média; custo reservado continua estimativo. O modelo mini anterior foi encerrado em 01/12/2026. Consulte https://developers.openai.com/api/docs/models/gpt-image-1-mini e https://developers.openai.com/api/docs/guides/image-generation.
Primeiro execute Actions com somente_imagem=true, teste_sem_api=false, publicar=false. Baixe o artefato rascunho-editorial para ver a imagem ou o diagnóstico. Depois execute normalmente com somente_imagem=false. Se a imagem falhar após aprovação textual, o arquivo aprovado.json estará no artefato por sete dias; a retomada automática ainda não está implementada. Não há teste autenticado neste pacote. Mantenha a agenda desativada até validar a operação. Preserve registros de consumo e artigos existentes ao atualizar.

## V2.5
Modelos por etapa em config/editorial.json: planejamento e descrição visual gpt-6-luna; redação e revisão gpt-6.1-terra; imagem gpt-image-2.6-flare. Chat Completions com reasoning_effort low e limite de 4000 tokens de conclusão. Reservas estimadas por etapa, não faturamento real. A descrição visual é produzida após aprovação textual. Referências: https://developers.openai.com/api/docs/models/gpt-6-luna e https://developers.openai.com/api/docs/models/gpt-6.1-terra. Teste real autenticado ainda necessário.

## V2.6 — política científica

Mantém os modelos e a arquitetura da V2.5. Artigos de 800–1500 palavras, literatura recuperada pelo OpenAlex e validada pelo Crossref, com resumo disponível. Configure o secret opcional `OPENALEX_API_KEY` em Settings > Secrets and variables > Actions; se o serviço exigir autenticação, ele será necessário. Sem literatura verificável a pauta é adiada. Referências são geradas a partir de marcadores autorizados, sem referências não citadas. Nesta versão a busca automática é restrita a artigos de periódico com DOI; livros não são inseridos automaticamente. Revisão por IA não equivale a revisão por pares. A formatação bibliográfica segue um padrão autor-data inspirado na ABNT, sem garantia de cobertura de todos os casos normativos.

Gráfico de linha obrigatório para séries disponíveis; tabela de seis observações recentes quando solicitada. Quadros qualitativos em Markdown. Fontes serifadas com fallback Liberation Serif/DejaVu Serif quando Times New Roman não estiver instalada. Capas com composição livre. Não foram acrescentadas novas fontes econômicas nem novos agentes. Teste sem API não consulta literatura real. Antes de publicar, execute um artigo real com publicar=false e examine o artefato. Preserve artigos, imagens, registros de consumo e CNAME existentes ao atualizar.

## V2.6.1 — Atualização visual e página inicial

- Carrossel: três publicações mais recentes, rotação a cada sete segundos, navegação manual e pausa durante interação ou preferência por movimento reduzido.
- Até seis artigos recentes adicionais, sem duplicação com o carrossel. O campo `featured` antigo não determina mais os destaques.
- Novos artigos publicados registram `published_at` com horário e fuso. Para artigos automatizados antigos, o primeiro commit de inclusão serve como aproximação quando disponível. Empates sem horário conhecido usam ordem determinística pelo slug; demonstrações ficam atrás de publicações reais do mesmo dia. Não são inventados horários históricos.
- Datas exibidas em português; prompts de imagem evitam objetos vazios e espaços reservados para texto. Não altera artigos, capas já publicadas ou pipeline científico.
- Para atualizar um repositório existente: Pull origin, backup e copie apenas `python/artigos.py`, `python/gerar_site.py`, `python/automacao.py`, `templates/index.html`, `templates/cards.html`, `templates/artigo.html`, `assets/js/site.js`, `prompts/imagens.txt`, `prompts/visual.txt`, `.github/workflows/automacao.yml`, `.github/workflows/site.yml`, `tests/test_homepage.py` e `README.md`. Preserve artigos, imagens, configurações, registros e domínio. Commit e Push. O workflow Publicar site manual reconstrói docs sem consumir API. O ZIP completo contém somente os quatro artigos demonstrativos da base original, não os artigos produzidos no GitHub.

## V2.6.2 — Conferência da página inicial

Mantém três destaques e até seis artigos adicionais, sem duplicação. O log informa o total publicado e quantos faltam para completar as duas linhas. Rascunhos não contam. Para atualizar a V2.6.1, copie somente python/gerar_site.py e tests/test_homepage.py (README.md opcional). Não substitua artigos, imagens, registros ou docs. Execute Publicar site manual após o push.

## V2.6.3 — atualização incremental
Copie somente os arquivos deste pacote de atualização para as pastas correspondentes do repositório. Preserve artigos, imagens, configurações, registros, domínio e Git. A versão mantém a página inicial da V2.6.2. Novos artigos posicionam gráfico e tabela após a primeira menção por marcadores validados; quadros qualitativos acompanham o texto. As capas passam a considerar o resultado do artigo e evitar rostos identificáveis. Ajustes de citações, fontes e datas de acesso seguem o padrão ABNT adotado. Artigos anteriores não são reescritos. Testes locais não substituem a execução real das APIs.
