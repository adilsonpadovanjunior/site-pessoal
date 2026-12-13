---
published_at: '2026-12-13T15:30:57.236318-03:00'
title: Volatilidade, perda máxima e liquidez mostram riscos diferentes
summary: Oscilações históricas, quedas acumuladas e dificuldade de negociação respondem
  a perguntas distintas. A diversificação pode reduzir riscos específicos, mas não
  elimina a exposição a movimentos comuns.
date: '2026-12-13'
category: Finanças
image: 2026-12-13-volatilidade-perda-maxima-e-liquidez-mostram-riscos-diferentes.webp
featured: true
draft: false
automated: true
topic_id: financas_conceitos
angle: Explicar como volatilidade, perda máxima e risco de liquidez descrevem dimensões
  diferentes do risco financeiro. Mostrar por que a volatilidade histórica não prevê
  sozinha perdas futuras e como a diversificação pode reduzir riscos específicos,
  mas não eliminar riscos comuns aos ativos. Distinguir co
visual: Fotografia editorial horizontal, em uma pequena empresa brasileira durante
  o expediente, mostrando de lado uma pessoa conferindo caixas e organizando mercadorias
  para despacho, enquanto outra movimenta um carrinho pelo corredor ao fundo. Enquadramento
  documental amplo, com luz natural entrando pela área de carga e paleta discreta
  de cinza, azul e madeira. A atividade real de circulação e disponibilidade de mercadorias
  evoca diferenças entre variação de valor, quedas acumuladas e facilidade de negociação,
  sem sugerir resultados financeiros ou relações causais. Pessoas vistas de costas
  ou com o rosto naturalmente fora do enquadramento; sem telas, documentos, etiquetas
  legíveis, placas ou texto sobreposto.
---

## Uma medida não conta a história inteira

Um ativo que pouco oscilou no passado é necessariamente seguro? Não. Uma sequência de preços relativamente estável pode terminar em uma queda abrupta, e um ativo pode ser difícil de vender mesmo quando seu preço observado varia pouco. A resposta depende tanto do comportamento dos preços quanto das condições em que uma posição pode ser negociada.

Três conceitos ajudam a separar essas questões: **volatilidade**, **perda máxima acumulada**, também chamada de *maximum drawdown*, e **risco de liquidez**. Eles não são definições concorrentes de uma mesma estatística. Cada um descreve uma dimensão diferente da exposição financeira e depende do período, dos dados e da forma de cálculo escolhidos.

Uma revisão da literatura sobre medidas de drawdown descreve seu uso ao lado de métricas como volatilidade e valor em risco, além de discutir diferentes metodologias de cálculo e propriedades estatísticas (Geboers; Depaire; Annaert, 2022). A comparação é útil porque um único número dificilmente resume toda a experiência possível de uma perda.

## Volatilidade: quanto os retornos variam

A volatilidade histórica mede a dispersão dos retornos observados em torno de sua média em determinado intervalo. Em termos acessíveis, indica o quanto os retornos costumaram variar naquela amostra. É comum expressá-la pelo desvio-padrão dos retornos, especificando a frequência das observações, como diária ou mensal.

É importante distinguir retorno de preço. Se um preço sobe de 100 para 102, o retorno é de 2%; se depois cai de 102 para 100, a queda é de aproximadamente 1,96%. A volatilidade é calculada sobre uma sequência de retornos como esses, e não simplesmente sobre o nível dos preços.

Uma volatilidade maior indica mais dispersão histórica, mas não identifica, por si só, a direção da próxima variação. A medida usual considera desvios positivos e negativos em relação à média: ela não representa exclusivamente perdas. Além disso, sua leitura depende da janela escolhida. Um período curto e calmo pode produzir uma estimativa baixa mesmo que episódios de forte oscilação tenham ocorrido fora dele.

Tampouco a volatilidade histórica é uma previsão suficiente de perdas futuras. As condições podem mudar, eventos pouco frequentes podem não aparecer na amostra e a relação entre oscilações passadas e futuras não é fixa. Estimar volatilidade futura exige hipóteses ou modelos adicionais, sujeitos a erro. A distinção é entre um **resultado observado** e uma **expectativa**: a primeira não garante a segunda.

## Perda máxima: a profundidade da queda

O drawdown acompanha a queda de uma série de valor em relação a um pico anterior. A perda máxima acumulada em uma janela é a maior dessas quedas percentuais, medida de um pico até um fundo posterior dentro do período observado. Diferentemente da volatilidade, a medida depende diretamente da ordem em que os valores ocorrem.

Considere um exemplo hipotético: uma carteira vale 100, sobe para 120 e depois cai para 90. Do pico de 120 ao fundo de 90, a perda acumulada é de 25%. Embora o valor final esteja 10% abaixo do inicial, a queda máxima em relação ao pico é maior. As duas comparações respondem a perguntas diferentes: uma usa o início como referência; a outra, o maior valor anterior relevante.

Essa medida aproxima a análise da experiência de quem acompanha uma queda prolongada. Ela não diz, porém, qual será a próxima perda máxima. Um histórico sem grandes quedas pode refletir o intervalo observado, não a impossibilidade de uma queda maior. Também convém explicitar se a série inclui rendimentos, custos e outros elementos relevantes: mudar a série de valor pode mudar o resultado.

Volatilidade e drawdown podem divergir. Uma trajetória com várias altas e baixas rápidas pode apresentar volatilidade elevada sem uma queda máxima muito profunda. Outra, com perdas pequenas e persistentes, pode acumular uma queda expressiva em relação ao pico, mesmo sem grandes oscilações em cada período. Assim, a dispersão dos retornos não substitui a análise do percurso da carteira.

## Liquidez: a possibilidade de negociar

Risco de liquidez de mercado é a possibilidade de não conseguir comprar ou vender a quantidade desejada com rapidez, sem afetar significativamente o preço ou incorrer em custos relevantes. Uma referência é a diferença entre o melhor preço de compra e o melhor preço de venda disponível, conhecida como *spread*. A profundidade das ofertas — quanto pode ser negociado em cada preço — também importa.

Imagine, em um exemplo hipotético, um ativo cujo último preço registrado seja 100. Se houver poucos compradores e a venda de uma posição grande exigir aceitar preços progressivamente menores, o valor efetivamente recebido pode ficar abaixo daquele último preço. A baixa variação dos negócios anteriores não elimina essa dificuldade; preços observados e preços executáveis para uma quantidade específica não são necessariamente iguais.

Há ainda o risco de liquidez de financiamento: a possibilidade de faltar caixa ou acesso a recursos para cumprir uma obrigação no prazo. Ele é diferente da liquidez de mercado, embora os dois possam interagir. Uma necessidade urgente de caixa, por exemplo, pode levar à venda de ativos em condições desfavoráveis.

A liquidez também pode ter componentes comuns entre ativos. Em estudo sobre a bolsa de Istambul, pesquisadores examinaram a relação entre risco de liquidez e retornos e encontraram relevância estatística para medidas associadas à iliquidez dos ativos e do mercado (Altay; Çalgıcı, 2019). Esse resultado se refere ao mercado e ao modelo estudados; não estabelece uma relação universal nem prova que toda dificuldade de negociação tenha a mesma causa.

## O que a diversificação faz — e o que não faz

Diversificar significa distribuir exposições entre ativos ou fontes de risco. Quando parte das oscilações é específica de cada ativo e não ocorre de forma perfeitamente sincronizada, a combinação pode reduzir o efeito dessas oscilações sobre o conjunto. A redução depende dos pesos, das características dos ativos e de como seus retornos variam em conjunto.

Correlação descreve a associação entre movimentos dos retornos; não demonstra que um ativo cause a variação do outro. Uma correlação historicamente baixa pode ajudar a explicar uma redução de oscilações na carteira observada, mas não assegura que a relação permanecerá igual no futuro. Em situações de tensão, ativos diferentes podem cair ao mesmo tempo ou tornar-se mais difíceis de negociar.

Por isso, ter muitos ativos não elimina necessariamente riscos comuns a eles. Uma carteira distribuída entre empresas distintas, por exemplo, ainda pode estar exposta a fatores que afetem várias empresas simultaneamente. Também pode conservar risco de liquidez se seus componentes forem difíceis de vender ao mesmo tempo. Diversificação reduz determinadas concentrações; não constitui garantia contra perdas.

## Uma leitura conjunta

As três perguntas são complementares: quanto os retornos oscilaram, qual foi a maior queda acumulada em relação a um pico e em que condições a posição pode ser negociada? Nenhuma resposta, isoladamente, determina as outras. Acrescentar a composição da carteira e as relações entre seus ativos ajuda a identificar riscos específicos e exposições compartilhadas.

A conclusão é metodológica, não uma promessa sobre resultados: medidas históricas descrevem a amostra disponível, enquanto perdas e condições futuras permanecem incertas. Interpretá-las em conjunto oferece um quadro mais completo do risco do que tratar baixa volatilidade passada como sinônimo de segurança.

## Referências

ALTAY, Erdinç; ÇALGICI, Seda. Liquidity adjusted capital asset pricing model in an emerging market: Liquidity risk in Borsa Istanbul. **Borsa Istanbul Review**, v. 19, n. 4, p. 297-309, 2019. DOI: [10.1016/j.bir.2019.06.002](https://doi.org/10.1016/j.bir.2019.06.002).

GEBOERS, Hans; DEPAIRE, Benoît; ANNAERT, Jan. A review on drawdown risk measures and their implications for risk management. **Journal of Economic Surveys**, v. 37, n. 3, p. 865-889, 2022. DOI: [10.1111/joes.12520](https://doi.org/10.1111/joes.12520).

*Texto elaborado com auxílio de IA e verificações automatizadas. Capa ilustrativa. Não constitui recomendação de investimento.*
