---
published_at: '2026-12-30T15:13:43.566245-03:00'
title: Por que uma regressão não demonstra causalidade sozinha
summary: Uma regressão pode descrever associações, mas estimar um efeito causal exige
  uma comparação adequada. Um exemplo hipotético mostra como a confusão distorce resultados
  e por que a escolha dos controles importa.
date: '2026-12-30'
category: IA e Dados
image: 2026-12-30-por-que-uma-regressao-nao-demonstra-causalidade-sozinha.webp
featured: true
draft: false
automated: true
topic_id: edu_3_1
angle: Explicar a diferença entre usar regressão para descrever associações e estimar
  efeitos causais. Com um exemplo hipotético, mostrar como uma variável de confusão
  pode distorcer a relação entre duas variáveis e por que incluir controles, por si
  só, não garante causalidade; indicar o papel de um desenh
visual: 'Assunto obrigatório: Por que uma regressão não demonstra causalidade sozinha.
  Subtítulo: Uma regressão pode descrever associações, mas estimar um efeito causal
  exige uma comparação adequada. Um exemplo hipotético mostra como a confusão distorce
  resultados e por que a escolha dos controles importa.. Descrição visual: Ilustração
  científica editorial horizontal, profissional e sóbria, sobre por que uma regressão,
  por si só, não demonstra causalidade. Mostrar pontos de dispersão esquemáticos sugerindo
  uma associação entre uma variável de intervenção e um resultado, com uma linha de
  ajuste discreta. Incluir uma terceira variável conceitual conectada às duas primeiras,
  formando um diagrama causal simples que ilustra como a confusão pode influenciar
  a associação observada. Deixar visualmente claro que a regressão descreve uma relação
  nos dados, enquanto a interpretação causal depende de uma comparação justificável;
  as conexões são conceituais e não comprovam causalidade. Todos os elementos são
  ilustrativos, não representam dados ou resultados empíricos. Fundo claro, paleta
  discreta e composição limpa. Não incluir valores, escalas, equações, rótulos, legendas,
  texto sobreposto, marcas ou conclusões específicas. Sem pessoas, mãos, rostos, silhuetas,
  reflexos humanos, metáforas indiretas, oficinas, ferramen'
aviso_editorial: nenhum
capa_ilustrativa: true
---

Uma empresa quer saber se oferecer treinamento aumenta a produtividade de seus funcionários. Ao comparar os registros disponíveis, ela encontra produtividade maior entre os treinados. Uma regressão pode resumir essa diferença, mas ela responde à pergunta principal? Não necessariamente. Os participantes talvez já fossem diferentes antes do treinamento.

A distinção é relevante para avaliar políticas públicas, programas empresariais e decisões de gestão. Uma associação descreve como variáveis aparecem juntas nos dados. Um efeito causal procura medir o que mudaria no resultado se uma intervenção fosse realizada, em comparação com o que aconteceria sem ela. Para passar de uma interpretação à outra, é preciso justificar a comparação, não apenas escolher uma técnica estatística.

## O que a regressão descreve

Uma regressão relaciona uma variável de resultado a uma ou mais variáveis explicativas. No exemplo, o resultado pode ser a quantidade produzida por funcionário em determinado período, enquanto uma variável indica quem recebeu treinamento. Uma regressão simples resume a diferença média de produtividade entre treinados e não treinados, nos termos do modelo escolhido.

Esse resumo pode ser útil mesmo sem uma interpretação causal. Ele ajuda a descrever o padrão dos dados e pode orientar perguntas adicionais. Contudo, dizer que a produtividade é maior *entre* os treinados não equivale a dizer que o treinamento *aumentou* a produtividade. A segunda afirmação envolve uma mudança hipotética no treinamento, mantendo adequada a comparação com o cenário sem ele.

A diferença também não desaparece quando a associação é estatisticamente significativa. Um resultado preciso pode descrever uma diferença real entre grupos e, ainda assim, não identificar o que a provocou. A incerteza estatística é importante, mas não substitui a análise de como os grupos foram formados.

## Um exemplo de confusão

Imagine agora uma situação inteiramente hipotética. Uma empresa convida para treinamento principalmente funcionários que já tinham mais experiência. Suponha também que a experiência anterior aumente a produtividade, independentemente do curso. Nesse cenário, experiência influencia tanto a chance de receber treinamento quanto o resultado medido depois dele.

Se a produtividade média for maior entre os treinados, parte ou mesmo toda a diferença pode refletir a experiência anterior. A comparação bruta mistura a possível contribuição do treinamento com diferenças que já existiam. A experiência é, nesse exemplo, uma variável de confusão. A literatura destaca que a confusão é central tanto no planejamento quanto na análise de estudos causais (Greenland; Pearl; Robins, 1999).

Para entender o problema, considere o resultado que cada funcionário teria em duas situações: com treinamento e sem treinamento. O efeito individual seria a diferença entre esses dois resultados para a mesma pessoa no mesmo contexto. Na prática, apenas uma dessas situações é observada. A outra é o chamado resultado contrafactual.

Como não se observa diretamente o contrafactual de cada pessoa, o estudo precisa construir uma comparação informativa. Usar pessoas não treinadas pode ajudar, mas somente se elas forem comparáveis aos treinados nos aspectos relevantes para o resultado que ocorreria sem o curso. No exemplo, a diferença de experiência ameaça essa comparação.

## O que os controles podem fazer

Uma alternativa é incluir a experiência anterior na regressão. Intuitivamente, isso permite comparar funcionários com níveis semelhantes de experiência, em vez de comparar apenas os grupos completos. Se a experiência for o único fator de confusão relevante, estiver bem medida e o modelo representar adequadamente a relação entre as variáveis, o ajuste pode ajudar a recuperar o efeito causal no cenário hipotético.

Essas condições são importantes. A regressão é uma ferramenta comum para ajustar fatores de confusão em estudos observacionais, mas decidir quais variáveis devem ser ajustadas não é automático (Ho, 2025). A experiência registrada em anos, por exemplo, pode não refletir diferenças relevantes de funções anteriores. Se houver erro de medida ou outras diferenças anteriores não observadas, ainda pode restar confusão após o ajuste.

Também é necessário que exista comparação possível. Se todos os funcionários muito experientes forem treinados e todos os demais não forem, os dados não permitem comparar diretamente treinados e não treinados dentro dos mesmos níveis de experiência. Nesse caso, o resultado dependerá mais de extrapolações do modelo. Acrescentar uma variável à equação não cria, por si só, observações comparáveis.

Outro cuidado é a forma da relação. Uma regressão que imponha uma relação linear simples pode resumir mal uma situação em que o efeito da experiência sobre a produtividade varia conforme o nível de experiência ou o acesso ao treinamento. Modelos mais flexíveis podem ser úteis, mas não eliminam automaticamente fatores de confusão ausentes.

## Nem toda variável é um controle adequado

Suponha que o treinamento melhore uma habilidade, que por sua vez aumente a produtividade. A habilidade medida depois do curso seria uma possível variável intermediária no caminho entre treinamento e resultado. Se a pergunta for sobre o efeito total do treinamento, ajustar por essa habilidade pode retirar da comparação uma parte do efeito que se deseja medir.

Isso não torna a variável inútil. Ela pode ser relevante para outra pergunta: quanto do efeito opera por meio da habilidade? Essa análise, porém, exige definir efeitos diretos e indiretos e adotar hipóteses adicionais, inclusive sobre confusão nas relações que envolvem a variável intermediária (Valeri; VanderWeele, 2015).

Assim, o mesmo ajuste pode ter sentidos diferentes conforme a pergunta. Incluir mais variáveis não é uma regra geral para obter causalidade. É preciso distinguir características anteriores que podem gerar confusão de resultados intermediários e considerar como a seleção dos participantes afeta a interpretação. A própria literatura mostra que controles e seleção da população podem alterar o significado de coeficientes de regressão (VanderWeele; Robinson, 2014).

## O papel do desenho do estudo

Uma forma de fortalecer a comparação seria distribuir aleatoriamente a oferta de treinamento entre funcionários elegíveis. Antes da oferta, a distribuição aleatória tende a tornar os grupos comparáveis, em média, inclusive quanto a características não observadas. A diferença posterior entre os grupos pode então informar o efeito da oferta, desde que o estudo seja executado e analisado de modo adequado.

A distinção entre oferta e participação importa. Se algumas pessoas convidadas não fizerem o curso, comparar apenas quem participou com quem não participou pode reintroduzir diferenças de escolha e experiência. A distribuição aleatória da oferta não transforma automaticamente essa comparação em uma estimativa do efeito de participar.

Quando um experimento não é viável, estudos observacionais ainda podem buscar efeitos causais. Para isso, devem explicitar a intervenção, a população, os fatores de confusão considerados e as hipóteses que tornam a comparação defensável. Medir características antes do treinamento, verificar a existência de participantes comparáveis e examinar a sensibilidade das conclusões são passos úteis. Nenhum deles garante que todos os fatores relevantes tenham sido observados.

Em síntese, regressão e inferência causal não são tarefas opostas. A primeira pode ser parte da segunda, mas seu coeficiente não carrega uma interpretação causal por definição. Essa interpretação depende da pergunta, do desenho, dos dados e das hipóteses que sustentam a comparação.

## Referências

GREENLAND, Sander; PEARL, Judea; ROBINS, James M.. Confounding and Collapsibility in Causal Inference. **Statistical Science**, v. 14, n. 1, p. 29-46, 1999. DOI: [10.1214/ss/1009211805](https://doi.org/10.1214/ss/1009211805).

HO, Frederick. Regression adjustment for causal inference. **BMJ Medicine**, v. 4, n. 1, p. e000816, 2025. DOI: [10.1136/bmjmed-2023-000816](https://doi.org/10.1136/bmjmed-2023-000816).

VALERI, Linda; VANDERWEELE, Tyler J.. SAS Macro for Causal Mediation Analysis with Survival Data. **Epidemiology**, v. 26, n. 2, p. e23-e24, 2015. DOI: [10.1097/ede.0000000000000253](https://doi.org/10.1097/ede.0000000000000253).

VANDERWEELE, Tyler J.; ROBINSON, Whitney R.. On the Causal Interpretation of Race in Regressions Adjusting for Confounding and Mediating Variables. **Epidemiology**, v. 25, n. 4, p. 473-484, 2014. DOI: [10.1097/ede.0000000000000105](https://doi.org/10.1097/ede.0000000000000105).

*Texto elaborado com auxílio de inteligência artificial e submetido a verificações automatizadas. Imagem de capa ilustrativa.*
