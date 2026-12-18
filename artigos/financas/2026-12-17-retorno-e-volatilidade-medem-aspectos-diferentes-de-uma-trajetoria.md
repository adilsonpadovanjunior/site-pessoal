---
published_at: '2026-12-17T23:59:26.819550-03:00'
title: Retorno e volatilidade medem aspectos diferentes de uma trajetória
summary: O retorno mede a variação entre dois valores, enquanto a volatilidade resume
  a dispersão dos retornos. Exemplos hipotéticos mostram como frequência e janela
  afetam a medida.
date: '2026-12-17'
category: Finanças
image: 2026-12-17-retorno-e-volatilidade-medem-aspectos-diferentes-de-uma-trajetoria.webp
featured: true
draft: false
automated: true
topic_id: edu_1_2
angle: Explicar como retornos medem a variação de um ativo entre períodos e como a
  volatilidade resume a dispersão desses retornos. Distinguir retorno simples de retorno
  logarítmico e mostrar, com um exemplo hipotético, por que a volatilidade depende
  da frequência e da janela escolhidas e não informa, sozi
visual: 'Fotografia editorial horizontal de uma estrada sinuosa vista de um mirante
  rochoso, sem veículos ou pessoas. O traçado percorre uma paisagem de colinas suaves:
  um trecho próximo faz curvas mais fechadas, enquanto a via segue ao longe em percurso
  mais regular, sem indicar destino ou resultado. Enquadramento amplo e ligeiramente
  elevado, luz natural difusa e paleta de verdes apagados, terra e cinza. A cena evoca
  a diferença entre o ponto de partida e o de chegada e as oscilações ao longo do
  percurso; as curvas não representam dados de mercado nem sugerem direção futura.
  Aparência documental, natural e sem dramatização. Sem pessoas, rostos, mãos, partes
  do corpo, silhuetas ou reflexos humanos; sem veículos, placas, inscrições, telas,
  gráficos, documentos, papéis ou texto sobreposto.'
---

## Duas perguntas diferentes

Um ativo subiu ou caiu? E quanto seus retornos oscilaram ao longo do caminho? A primeira pergunta pode ser respondida comparando valores em dois momentos. A segunda exige observar uma sequência de retornos e medir sua dispersão.

Essa distinção importa porque duas trajetórias podem terminar com variações semelhantes e apresentar oscilações diferentes. Uma alta acumulada não revela, por si só, se o percurso foi estável. Da mesma forma, uma volatilidade elevada não informa se o retorno final foi positivo ou negativo.

A volatilidade histórica costuma ser calculada a partir do desvio padrão dos retornos observados. Seu resultado depende, entre outras escolhas, da frequência dos retornos e da janela de observação. Em pesquisa sobre previsão de volatilidade, diferentes tamanhos de janela produziram resultados distintos, o que reforça a importância de explicitar o período usado (Feng; Zhang, 2024).

## Como calcular o retorno

Considere o preço de um ativo no início e no fim de um período. O **retorno simples** é a diferença entre os dois preços dividida pelo preço inicial:

`retorno simples = (preço final / preço inicial) - 1`

Se, em um exemplo hipotético, o preço passa de R$ 100 para R$ 110, o retorno simples é 10%. Se cai de R$ 110 para R$ 99, é -10%. Embora as taxas tenham o mesmo tamanho em pontos percentuais e sinais opostos, o preço não volta a R$ 100, pois a queda incide sobre uma base maior.

O retorno de vários períodos é obtido pela multiplicação dos fatores de retorno. No exemplo, `(1 + 10%) × (1 - 10%) - 1` resulta em -1%. Somar as duas taxas levaria a zero e esconderia a perda acumulada.

Esses cálculos consideram apenas preços. Para medir o retorno total de um investimento, pode ser necessário incluir rendimentos distribuídos ao titular, além de definir o tratamento de custos e tributos. A escolha deve ser coerente ao comparar ativos ou períodos.

## O que muda no retorno logarítmico

O **retorno logarítmico** é o logaritmo natural da razão entre o preço final e o inicial:

`retorno logarítmico = ln(preço final / preço inicial)`

Para preços positivos, ele também indica a direção da variação. Na alta hipotética de R$ 100 para R$ 110, é aproximadamente 9,53%. Na queda de R$ 110 para R$ 99, é cerca de -10,54%. Em variações pequenas, os retornos simples e logarítmico ficam próximos, mas não são idênticos.

Uma propriedade útil do retorno logarítmico é que os valores de períodos consecutivos podem ser somados para obter o retorno logarítmico acumulado. Nesse caso, a soma é aproximadamente -1,01%, equivalente a `ln(99/100)`. Esse número não é o retorno simples acumulado de -1%, embora descreva a mesma mudança de preço em outra escala.

A fórmula apresentada exige preços positivos. Em qualquer comparação, é importante informar qual definição foi usada, pois a dispersão calculada com retornos simples pode diferir da obtida com retornos logarítmicos.

## A dispersão depende da janela

O desvio padrão mede o afastamento dos retornos em relação à sua média. Quanto maior a dispersão, maior a volatilidade medida por esse critério. Oscilações positivas e negativas contribuem para a dispersão, que não se limita às quedas.

Imagine quatro retornos diários simples consecutivos: +10%, -10%, +1% e -1%. Eles são inteiramente hipotéticos e não representam uma série de mercado. Na janela formada pelos dois primeiros dias, a média é zero e o desvio padrão amostral é aproximadamente 14,14% ao dia. Na janela dos dois últimos, a média também é zero, mas o desvio padrão amostral é aproximadamente 1,41% ao dia.

A diferença decorre dos retornos incluídos no cálculo. Nesse exemplo, a janela recente contém movimentos menores. Usar o desvio padrão amostral significa dividir a soma dos desvios quadráticos pelo número de observações menos um, antes de extrair a raiz quadrada. Outra convenção de cálculo produziria valores diferentes e deveria ser identificada.

Duas observações por janela tornam o exemplo fácil de verificar, mas são insuficientes para uma avaliação robusta. Em aplicações reais, uma janela curta pode reagir rapidamente a movimentos recentes e ser sensível a observações isoladas. Uma janela longa reúne mais informação, mas pode incorporar períodos de comportamento diferente. O estudo sobre escolha de janela para previsão encontrou diferenças de desempenho conforme seu tamanho, sem que isso transforme um intervalo específico em regra universal (Feng; Zhang, 2024).

## A frequência também altera a leitura

Os mesmos quatro dias podem ser agrupados em dois períodos consecutivos de dois dias. No primeiro, os retornos de +10% e -10% produzem retorno acumulado de -1%. No segundo, +1% e -1% produzem -0,01%. O desvio padrão amostral desses dois retornos é aproximadamente 0,70% por período de dois dias.

Esse valor não contradiz as medidas diárias. Ele responde a outra pergunta, pois movimentos dentro de cada intervalo foram compostos em um único retorno. Parte das oscilações intraperíodo deixa de aparecer quando se observa apenas o início e o fim de cada intervalo. Além disso, os números são expressos em horizontes diferentes e não devem ser comparados diretamente sem cuidado.

Uma regra usada para relacionar horizontes multiplica o desvio padrão pela raiz quadrada do número de períodos. Ela vale exatamente para a dispersão de uma **soma de retornos**, como os logarítmicos, quando os retornos dos períodos têm a mesma variância e não são correlacionados entre si. Mesmo para esses retornos, a conversão pode ser enganosa se tais hipóteses não forem adequadas.

Os retornos simples acumulados, por sua vez, resultam de composição, não de uma soma. Por isso, aquelas hipóteses não garantem a conversão exata de seu desvio padrão pela raiz do tempo. A regra pode servir apenas como aproximação para retornos simples, especialmente quando as variações são pequenas. A comparação também deve usar estimativas construídas de modo compatível. A pesquisa sobre séries de volatilidade com dados diários e de alta frequência ilustra a importância da construção da medida e de sua dinâmica (Varneskov; Perron, 2017).

O Quadro 1 reúne escolhas importantes para interpretar uma medida histórica. Elas descrevem o que entrou no cálculo e ajudam a evitar comparações entre números que respondem a perguntas diferentes.

**Quadro 1 - Escolhas na leitura da volatilidade**

| Escolha | Pergunta para interpretar a medida |
|---|---|
| Frequência dos retornos | As variações são diárias, intradiárias ou referentes a outro intervalo? |
| Janela de observação | Quais períodos foram incluídos e quais ficaram de fora? |
| Objetivo | A medida descreve oscilações passadas ou integra um modelo de previsão? |

Fonte: elaboração própria com base em (Varneskov; Perron, 2017) e (Feng; Zhang, 2024).

## Retorno final e perda máxima

Uma volatilidade histórica é um resumo do passado, não uma previsão certa. Ela também não indica, sozinha, o retorno médio, a perda máxima ou a chance de uma perda específica. Dois ativos podem ter a mesma dispersão histórica e resultados acumulados distintos.

Para os mesmos retornos periódicos, a **ordem não altera o retorno acumulado final**, pois os fatores de retorno são multiplicados. Ela pode, porém, alterar a perda máxima ao longo da trajetória, medida como a maior queda percentual de um pico observado até um ponto posterior.

Considere outro exemplo hipotético, com preço inicial de R$ 100 e retornos de +100%, -50% e -50%. O preço segue de R$ 100 para R$ 200, depois R$ 100 e, por fim, R$ 50. A perda máxima é 75%, do pico de R$ 200 até R$ 50. Se a ordem for -50%, +100% e -50%, os preços serão R$ 100, R$ 50, R$ 100 e R$ 50. A perda máxima será 50%. Nas duas ordens, o retorno acumulado final é -50%, mas o percurso é diferente.

Modelos de previsão procuram usar informações disponíveis para estimar a volatilidade futura, mas seus resultados dependem da especificação e dos dados. Uma pesquisa que modela séries de volatilidade considera, por exemplo, mudanças de nível e erros de medida ao construir previsões (Varneskov; Perron, 2017). Uma previsão deve, portanto, ser distinguida da oscilação efetivamente observada depois.

Em síntese, o retorno informa a variação entre dois momentos, enquanto a volatilidade resume como os retornos se dispersaram dentro de uma janela. Para ler ambos com rigor, é preciso identificar a definição do retorno, a frequência, o intervalo observado e a convenção de cálculo. Nenhum desses números, isoladamente, descreve toda a trajetória ou garante o resultado seguinte.

## Referências

FENG, Yuqing; ZHANG, Yaojie. Forecasting Realized Volatility: The Choice of Window Size. **Journal of Forecasting**, v. 44, n. 2, p. 692-705, 2024. DOI: [10.1002/for.3221](https://doi.org/10.1002/for.3221).

VARNESKOV, Rasmus T.; PERRON, Pierre. Combining long memory and level shifts in modelling and forecasting the volatility of asset returns. **Quantitative Finance**, v. 18, n. 3, p. 371-393, 2017. DOI: [10.1080/14697688.2017.1329591](https://doi.org/10.1080/14697688.2017.1329591).

*Texto elaborado com auxílio de IA e verificações automatizadas. Capa ilustrativa. Não constitui recomendação de investimento.*
