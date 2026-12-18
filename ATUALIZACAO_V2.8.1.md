# V2.8.1 — Elementos analíticos

Atualização incremental sobre a V2.8. Copie os arquivos para o repositório existente, preservando artigos, imagens, configurações e registros.

- A V2.8 exigia gráfico quando havia série, mas aceitava table=false. Agora uma série disponível exige gráfico e tabela calculada, com marcador e discussão. Ausência gera feedback no ciclo de revisão existente.
- Pautas sem série exigem quadro qualitativo com título, discussão e fonte bibliográfica. O Python verifica a estrutura; a IA revisora avalia o conteúdo e a fundamentação.
- Nova opção de estatísticas mensais (média, mínimo e máximo das observações disponíveis). Mantidas as demais opções e a formatação acadêmica.
- Logs registram opções disponíveis e elementos inseridos. Sem novas chamadas obrigatórias de IA; correções podem aumentar o consumo dentro do ciclo existente.
- Não inclui novos cálculos de correlação, regressão ou métricas de ML; esses requerem dados e protocolos próprios.
- Testes locais: 28 testes unitários e cinco artigos sintéticos (não publicados). APIs reais e implantação não testadas. Artigos antigos não são alterados.
