---
published_at: '2026-12-18T00:22:03.895177-03:00'
title: Por que uma regressão não prova causa e efeito
summary: Um coeficiente pode descrever uma associação mesmo após ajustes, sem medir
  o efeito de uma intervenção. Confundimento, seleção e variáveis omitidas ajudam
  a entender a diferença.
date: '2026-12-18'
category: IA e Dados
image: 2026-12-18-por-que-uma-regressao-nao-prova-causa-e-efeito.webp
featured: true
draft: false
automated: true
topic_id: edu_3_1
angle: Explicar por que uma regressão, por si só, não identifica um efeito causal.
  Usar um exemplo hipotético para distinguir associação condicional de causalidade
  e mostrar como confundimento, seleção da amostra e variáveis omitidas podem distorcer
  a interpretação de um coeficiente. Apresentar a lógica de
visual: 'Assunto obrigatório: Por que uma regressão não prova causa e efeito. Subtítulo:
  Um coeficiente pode descrever uma associação mesmo após ajustes, sem medir o efeito
  de uma intervenção. Confundimento, seleção e variáveis omitidas ajudam a entender
  a diferença.. Descrição visual: Fotografia editorial horizontal de uma sala real
  de formação profissional, desocupada, vista em perspectiva diagonal. Duas bancadas
  de trabalho semelhantes ocupam planos distintos, cada uma com ferramentas organizadas
  e equipamentos de uso cotidiano; uma divisória e uma porta entreaberta deixam parte
  do ambiente ao fundo visível e parte fora de vista. A composição sugere a comparação
  entre grupos observados e a dificuldade de conhecer a situação alternativa — o contrafactual
  — sem afirmar que as bancadas ou ferramentas representem causas ou resultados. Luz
  natural difusa, paleta sóbria de madeira, cinza e tons neutros, aparência documental
  e sem dramatização. Sem pessoas, rostos, mãos, partes do corpo, silhuetas ou reflexos
  humanos; sem inscrições, placas, etiquetas, documentos, papéis, telas, gráficos,
  logotipos ou texto sobreposto.'
aviso_editorial: nenhum
capa_ilustrativa: true
---

## A pergunta por trás do coeficiente

Um curso de qualificação aumenta a renda dos participantes? Uma regressão pode comparar a renda de quem fez o curso com a de quem não fez, levando em conta características observadas. Essa comparação, porém, não revela automaticamente o que teria acontecido com os participantes caso não tivessem feito o curso.

A distinção é central para a inferência causal. Uma associação descreve como variáveis aparecem juntas nos dados. Um efeito causal compara resultados sob situações alternativas: receber ou não receber uma intervenção. Para a mesma pessoa e no mesmo período, apenas uma dessas situações é observada. A outra é o **contrafactual**.

A regressão é uma ferramenta que pode participar de uma análise causal, mas não substitui o argumento que torna a comparação válida. A literatura sobre confundimento usa justamente a perspectiva contrafactual para distinguir uma diferença observada de um efeito causal (Greenland; Pearl; Robins, 1999).

## O que a regressão compara

Considere um exemplo inteiramente hipotético. Uma pesquisadora reúne dados sobre trabalhadores, registra quem participou de um curso e estima uma regressão da renda posterior à inscrição sobre participação, escolaridade e experiência anterior. Suponha que o coeficiente da participação seja positivo.

Nesse modelo, o coeficiente resume uma associação estimada entre participação e renda, considerando os controles e a forma funcional escolhidos. Em uma regressão linear simples com controles, ele representa uma diferença ajustada pelo modelo. Não é, por definição, o aumento de renda provocado pelo curso.

A interpretação causal exigiria que os participantes fossem comparáveis aos não participantes quanto aos resultados que teriam sem o curso, ao menos depois de considerar as características relevantes. Essa condição é uma forma de **comparabilidade**, ou permutabilidade. Ela não decorre da presença de controles na equação (Greenland; Pearl; Robins, 1999).

## O problema das diferenças anteriores

Imagine que pessoas com maior motivação tenham mais probabilidade de procurar o curso e também de buscar empregos melhores, independentemente da formação recebida. Se a motivação não for adequadamente medida, parte da diferença de renda associada ao curso poderá refletir essa característica anterior.

Nesse exemplo, a motivação funciona como um possível fator de confundimento. Sua omissão pode distorcer o coeficiente. O sentido da distorção depende das relações envolvidas. Uma variável omitida também pode fazer o efeito parecer menor, e nem toda variável ausente é um fator de confundimento.

Mesmo uma medida disponível pode ser incompleta. Se a pesquisadora usar escolaridade como substituta da motivação, isso não garante que as diferenças relevantes tenham sido removidas. Acrescentar mais controles pode ajudar, mas sua escolha deve se apoiar em uma explicação de como as variáveis se relacionam com a participação e a renda.

O Quadro 1 organiza os principais obstáculos do exemplo e as perguntas que eles impõem à análise. Eles podem coexistir e não são corrigidos apenas pela inclusão automática de colunas na regressão.

**Quadro 1 - Obstáculos à interpretação causal**

| Obstáculo | Pergunta para a pesquisa |
|---|---|
| Confundimento | Há características anteriores que influenciam tanto a participação quanto a renda? |
| Variáveis omitidas | As características necessárias à comparação foram medidas e incluídas de modo adequado? |
| Seleção da amostra | Quem aparece nos dados e essa seleção depende da participação ou de fatores ligados à renda? |
| Ajuste inadequado | Algum controle é consequência do curso ou abre uma associação indesejada? |

Fonte: elaboração própria com base em (Greenland; Pearl; Robins, 1999) e (Igelström et al., 2022).

## Seleção também muda a comparação

Suponha agora que a pesquisa observe renda apenas para trabalhadores empregados depois do curso. A amostra deixa de incluir pessoas sem emprego nesse momento. Se a participação influenciar a chance de estar empregado e características não medidas também influenciarem emprego e renda, selecionar apenas empregados poderá criar uma comparação distorcida.

Isso não significa que toda pesquisa com empregados esteja errada. Significa que a seleção precisa ser incorporada à pergunta e ao desenho. O resultado observado para empregados não é automaticamente o efeito do curso sobre todos os inscritos. Além disso, comparar empregados dos dois grupos pode reunir pessoas que chegaram ao emprego por razões diferentes.

Há também o problema de dados ausentes sobre características anteriores. Se a informação sobre um confundidor faltar de forma relacionada a fatores relevantes, limitar a análise aos registros completos pode não resolver o problema. A identificação de efeitos causais com confundidores ausentes depende de hipóteses sobre o mecanismo de ausência (Yang; Wang; Ding, 2019).

## Controlar tudo pode atrapalhar

A ordem dos acontecimentos importa. Suponha que o curso ajude participantes a obter uma certificação e que ela, por sua vez, afete a renda. Se a pergunta é sobre o efeito total do curso, controlar pela certificação pode retirar da comparação parte do caminho pelo qual o curso atua.

Outra cautela envolve variáveis que são consequência de dois fatores distintos. Condicionar a análise a uma variável desse tipo pode induzir uma associação entre fatores que, antes da seleção, não estavam associados. O viés de seleção descrito no exemplo dos empregados ilustra esse risco. Confundimento, seleção e mediação são problemas distintos e precisam ser tratados conforme a pergunta causal (Igelström et al., 2022).

Por isso, uma lista de controles não é um selo de qualidade. Antes de estimar, convém explicitar quais características são anteriores ao curso, quais podem ser afetadas por ele e quais determinam a presença de cada pessoa na amostra.

## Da associação à identificação

**Identificar** um efeito causal significa estabelecer, por meio de dados e hipóteses, uma comparação capaz de recuperar o efeito definido para uma população. Só depois vem a estimação numérica. Um coeficiente calculado com precisão não resolve, por si, uma comparação inadequada.

No exemplo, uma possibilidade seria oferecer o curso por sorteio entre pessoas elegíveis e comparar os grupos conforme a oferta recebida. A distribuição aleatória fornece uma base para separar a oferta de fatores anteriores, embora, em uma amostra concreta, diferenças possam permanecer por acaso. Se nem todos seguirem a oferta, o efeito de oferecer o curso não deve ser confundido automaticamente com o efeito de efetivamente frequentá-lo.

Sem sorteio, a análise pode buscar comparabilidade por meio de características observadas anteriores à participação. Para interpretar a diferença ajustada como causal, seria necessário supor, entre outras condições, que os confundidores relevantes foram adequadamente medidos e considerados. Também deve haver participantes e não participantes comparáveis nas combinações de características usadas na análise, condição conhecida como positividade. A intervenção precisa estar definida de modo coerente com os resultados observados, e possíveis efeitos de um participante sobre outro precisam ser considerados (Igelström et al., 2022).

Essas hipóteses não são garantidas por um teste estatístico convencional. Análises de sensibilidade ajudam a discutir o quanto a conclusão dependeria de vieses não observados. Em estudos observacionais, essa preocupação é especialmente importante quando a participação não foi aleatória (Rosenbaum, 2002).

Mesmo em um experimento, outra pergunta permanece: para quem o resultado vale? Participantes de um estudo podem diferir da população à qual se deseja aplicar a conclusão. Um desenho que isola bem o efeito no grupo estudado não garante, sozinho, que a mesma magnitude apareça em outros contextos (Colnet et al., 2024).

## Conclusão

Uma regressão pode descrever associações úteis e integrar uma investigação causal bem planejada. O coeficiente passa a ter interpretação causal apenas quando a pergunta, a seleção da amostra, os controles e as hipóteses sustentam a comparação com o contrafactual relevante. A questão decisiva não é quantas variáveis entraram na equação, mas por que os grupos comparados permitem responder à pergunta feita.

![Ilustração gerada por IA](../assets/imagens/2026-12-18-por-que-uma-regressao-nao-prova-causa-e-efeito-ilustracao.webp)

## Referências

COLNET, Bénédicte; MAYER, Imke; CHEN, Guanhua; DIENG, Awa; LI, Ruohong; VAROQUAUX, Gaël; VERT, Jean-Philippe; JOSSE, Julie; YANG, Shu. Causal Inference Methods for Combining Randomized Trials and Observational Studies: A Review. **Statistical Science**, v. 39, n. 1, p. 165-191, 2024. DOI: [10.1214/23-sts889](https://doi.org/10.1214/23-sts889).

GREENLAND, Sander; PEARL, Judea; ROBINS, James M.. Confounding and Collapsibility in Causal Inference. **Statistical Science**, v. 14, n. 1, p. 29-46, 1999. DOI: [10.1214/ss/1009211805](https://doi.org/10.1214/ss/1009211805).

IGELSTRÖM, Erik; CRAIG, Peter; LEWSEY, Jim; LYNCH, John; PEARCE, Anna; KATIKIREDDI, Srinivasa Vittal. Causal inference and effect estimation using observational data. **Journal of Epidemiology and Community Health**, v. 76, n. 11, p. 960-966, 2022. DOI: [10.1136/jech-2022-219267](https://doi.org/10.1136/jech-2022-219267).

ROSENBAUM, Paul R.. Covariance Adjustment in Randomized Experiments and Observational Studies. **Statistical Science**, v. 17, n. 3, p. 286-327, 2002. DOI: [10.1214/ss/1042727942](https://doi.org/10.1214/ss/1042727942).

YANG, S; WANG, L; DING, P. Causal inference with confounders missing not at random. **Biometrika**, v. 106, n. 4, p. 875-888, 2019. DOI: [10.1093/biomet/asz048](https://doi.org/10.1093/biomet/asz048).

*Texto elaborado com auxílio de inteligência artificial e submetido a verificações automatizadas. Imagem de capa ilustrativa.*
