---
published_at: '2026-12-18T00:59:13.213426-03:00'
title: 'Calibração e discriminação: duas formas de avaliar probabilidades'
summary: Uma previsão probabilística pode acertar a frequência média dos eventos sem
  distinguir situações de maior e menor risco. Um exemplo hipotético mostra por que
  calibração e discriminação devem ser avaliadas em conjunto.
date: '2026-12-18'
category: IA e Dados
image: 2026-12-18-calibracao-e-discriminacao-duas-formas-de-avaliar-probabilidades.webp
featured: true
draft: false
automated: true
topic_id: edu_3_4
angle: Explicar como avaliar previsões probabilísticas, que atribuem probabilidades
  a diferentes resultados, distinguindo calibração — se eventos previstos com certa
  probabilidade ocorrem com frequência compatível — de discriminação — se o modelo
  diferencia situações de maior e menor risco. Usar um exemplo
visual: 'Assunto obrigatório: Calibração e discriminação: duas formas de avaliar probabilidades.
  Subtítulo: Uma previsão probabilística pode acertar a frequência média dos eventos
  sem distinguir situações de maior e menor risco. Um exemplo hipotético mostra por
  que calibração e discriminação devem ser avaliadas em conjunto.. Descrição visual:
  Ilustração científica horizontal, profissional e conceitual sobre duas dimensões
  complementares da avaliação de previsões probabilísticas: calibração, que compara
  probabilidades previstas com frequências observadas, e discriminação, que diferencia
  situações de maior e menor risco. Organize a composição em duas áreas visuais equilibradas:
  em uma, uma curva de confiabilidade esquemática próxima de uma diagonal conceitual,
  com pontos de dispersão ilustrativos; na outra, dois grupos de pontos com probabilidades
  distribuídas de modo a sugerir separação entre casos em que o evento ocorre e não
  ocorre. Deixe clara a distinção entre compatibilidade das probabilidades com as
  frequências e capacidade de ordenar situações por risco, sem sugerir que uma dimensão
  implique a outra. Os gráficos e pontos são puramente ilustrativos, não resultados
  empíricos. Fundo claro, paleta sóbria e composição limpa. Não incluir números, escalas,
  eixos, equações, rótulos, legendas, texto sobreposto, valores ou resu'
aviso_editorial: nenhum
capa_ilustrativa: true
---

Uma previsão que atribui 20% de chance a um evento está errada quando ele acontece? Não necessariamente. Uma probabilidade de 20% admite tanto a ocorrência quanto a não ocorrência. Para avaliar se previsões desse tipo são boas, é preciso observar um conjunto de situações e comparar as probabilidades informadas com os resultados posteriores.

Duas perguntas são especialmente úteis. A primeira é se os eventos ocorrem com frequência compatível com as probabilidades anunciadas. Essa é a questão da **calibração**. A segunda é se o modelo distingue situações em que o evento é mais frequente daquelas em que é menos frequente. Essa é a questão da **discriminação**.

As duas dimensões são complementares. Uma avaliação de classificadores probabilísticos pode usar curvas de confiabilidade para examinar a calibração e curvas ROC para investigar a discriminação, entre outros instrumentos (Dimitriadis et al., 2024). O ponto central é que um único acerto ou erro não basta para verificar qualquer uma delas.

## O que significa estar calibrado

Considere previsões para um evento binário, isto é, que pode ocorrer ou não dentro de um prazo definido. Um exemplo seria a ocorrência de chuva em determinado local no dia seguinte. Se, entre muitos dias com previsão de 20% de probabilidade, chover em aproximadamente 20% deles, essas previsões serão compatíveis com a calibração nesse nível.

Isso não significa que deva chover exatamente em um de cada cinco dias em toda amostra. Mesmo que as probabilidades sejam adequadas, frequências observadas podem variar, sobretudo quando há poucos casos. Além disso, verificar apenas a frequência geral pode esconder problemas em faixas específicas de probabilidade.

Uma curva de confiabilidade organiza as previsões por níveis ou faixas de probabilidade e compara a probabilidade prevista com a frequência observada em cada grupo. Em uma curva idealmente calibrada, os valores coincidem e ficam sobre a diagonal (Dimitriadis et al., 2024). Na prática, a escolha dos grupos e o número de observações em cada um influenciam a leitura. Desvios observados em grupos pequenos exigem cautela.

## Um exemplo com dois modelos

Imagine, apenas para ilustrar, 100 previsões de chuva feitas antes de se conhecerem os resultados. O evento ocorreu em 20 dos 100 dias. Dois modelos foram avaliados sobre os mesmos dias e para o mesmo prazo.

O modelo A atribuiu 20% de probabilidade a todos os dias. Como choveu em 20% deles, sua frequência observada coincide com a probabilidade anunciada. Nesse conjunto hipotético, ele está calibrado no único nível de probabilidade que produziu.

O modelo B atribuiu 10% de probabilidade a 50 dias e 30% aos outros 50. No primeiro grupo, choveu em cinco dias, ou 10%. No segundo, choveu em 15 dias, ou 30%. O modelo B também está calibrado nesses dois níveis da amostra. Diferentemente do modelo A, porém, ele separou os dias em grupos com frequências observadas distintas.

O exemplo mostra o limite de olhar apenas para a calibração: informar sempre a frequência geral pode produzir um resultado calibrado, mas não diferencia as situações. Também mostra que discriminar não significa prever com certeza. No grupo de 30%, houve dias sem chuva, e isso é compatível com uma previsão que nunca afirmou que a chuva era certa.

Esses números foram construídos para facilitar a comparação. Não são dados meteorológicos nem demonstram como um modelo real se comportaria fora da amostra. Em uma aplicação, seria necessário repetir a avaliação com previsões feitas antes dos resultados, em quantidade suficiente e em condições pertinentes ao uso pretendido.

## Discriminar é ordenar, não necessariamente quantificar

Um modelo discrimina quando tende a atribuir probabilidades maiores aos casos em que o evento ocorre do que àqueles em que ele não ocorre. A curva ROC examina essa capacidade a partir de diferentes limiares usados para classificar os casos (Dimitriadis et al., 2024).

Por exemplo, pode-se classificar como alerta toda previsão acima de determinado valor. Ao mudar o limiar, mudam as proporções de eventos identificados e de alertas para casos em que o evento não ocorreu. A curva reúne essas combinações. Ela não escolhe, por si só, qual limiar deve ser usado, pois essa decisão depende das consequências de alertas e de eventos não identificados.

Uma ordenação útil não garante probabilidades corretas. Um modelo poderia atribuir valores sistematicamente altos, mas ainda colocar os casos de maior risco acima dos de menor risco. Nesse caso, a discriminação pode ser boa enquanto a calibração é insatisfatória. Em sentido inverso, o modelo A do exemplo é calibrado na amostra, mas não ordena os dias por risco porque fornece o mesmo valor a todos.

## Como combinar os diagnósticos

Além de olhar para calibração e discriminação separadamente, é possível calcular uma medida que resuma a qualidade das probabilidades. Para um evento binário, o **escore de Brier** é a média dos quadrados das diferenças entre cada probabilidade prevista e o resultado observado, representado por 1 quando o evento ocorre e por 0 quando não ocorre. Valores menores indicam melhor desempenho segundo essa medida.

No exemplo hipotético, o escore do modelo A é 0,16 e o do modelo B é 0,15. Assim, nessa amostra, a medida favorece o modelo que diferenciou os dois grupos. Mas o número isolado não explica toda a origem da diferença. Por isso, faz sentido examiná-lo junto com os diagnósticos de calibração e discriminação. A literatura também apresenta decomposições do escore para investigar esses atributos (Dimitriadis et al., 2024).

Comparações precisam usar os mesmos eventos e horizontes sempre que possível. Misturar perguntas de naturezas diferentes, previsões atualizadas em momentos distintos ou pesos desiguais pode exigir adaptações da avaliação, em vez de uma decomposição convencional aplicada sem cuidado (Merkle; Hartman, 2018).

O procedimento mais informativo, portanto, começa pela definição clara do evento e do prazo, segue com a comparação entre probabilidades e frequências e verifica se o modelo ordena os casos de maneira útil. Por fim, uma medida agregada ajuda a comparar o desempenho, sem substituir os demais diagnósticos. Calibração responde se os números são compatíveis com o que acontece. Discriminação mostra se eles ajudam a distinguir situações. Uma previsão probabilística deve ser julgada pelas duas perguntas.

## Referências

DIMITRIADIS, Timo; GNEITING, Tilmann; JORDAN, Alexander I.; VOGEL, Peter. Evaluating probabilistic classifiers: The triptych. **International Journal of Forecasting**, v. 40, n. 3, p. 1101-1122, 2024. DOI: [10.1016/j.ijforecast.2023.09.007](https://doi.org/10.1016/j.ijforecast.2023.09.007).

MERKLE, Edgar C.; HARTMAN, Robert. Weighted Brier score decompositions for topically heterogenous forecasting tournaments. **Judgment and Decision Making**, v. 13, n. 2, p. 185-201, 2018. DOI: [10.1017/s1930297500007099](https://doi.org/10.1017/s1930297500007099).

*Texto elaborado com auxílio de inteligência artificial e submetido a verificações automatizadas. Imagem de capa ilustrativa.*
