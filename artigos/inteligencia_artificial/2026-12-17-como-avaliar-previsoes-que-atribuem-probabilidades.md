---
published_at: '2026-12-17T22:58:42.222547-03:00'
title: Como avaliar previsões que atribuem probabilidades
summary: Calibração verifica a compatibilidade entre probabilidades e resultados;
  regras de pontuação permitem comparar previsões. Os dois critérios complementam
  a avaliação de estimativas pontuais.
date: '2026-12-17'
category: IA e Dados
image: 2026-12-17-como-avaliar-previsoes-que-atribuem-probabilidades.webp
featured: true
draft: false
automated: true
topic_id: edu_3_4
angle: 'Explicar como avaliar previsões probabilísticas de variáveis econômicas: calibração,
  que verifica se eventos previstos com certa probabilidade ocorrem com frequência
  compatível, e regras de pontuação, que avaliam a qualidade das probabilidades atribuídas.
  Comparar esses critérios com a avaliação de '
visual: Fotografia editorial horizontal de uma estação meteorológica rural desocupada,
  enquadrada de perto por uma cerca baixa em primeiro plano. Um pluviômetro e instrumentos
  analógicos de medição ficam instalados em uma área gramada, com campos abertos e
  camadas distintas de nuvens ao longe. Luz natural difusa, paleta discreta de verdes,
  cinzas e terra, composição documental e plausível. A cena evoca observação sistemática
  e incerteza — ideias relacionadas à avaliação de previsões probabilísticas — sem
  indicar um resultado específico nem sugerir certeza. Sem pessoas, rostos, mãos,
  partes do corpo, silhuetas ou reflexos humanos; sem telas, gráficos, números, placas,
  etiquetas, documentos, papéis, logotipos ou texto sobreposto.
---

Uma previsão de inflação pode assumir a forma de um único número ou de uma distribuição de possibilidades. Na segunda opção, o interesse não está apenas em saber se o resultado ficou próximo do valor central: também importa verificar se a incerteza anunciada era compatível com o que ocorreu. Como distinguir uma previsão probabilística útil de outra que apenas parece prudente?

A resposta exige mais de um critério. A **calibração** examina a consistência entre previsões e resultados observados. As **regras de pontuação** atribuem uma nota ou perda às probabilidades anunciadas diante do resultado realizado, permitindo comparar previsões. Já a concentração da distribuição indica quão específicas são as previsões, mas não garante, por si só, que sejam confiáveis (Gneiting; Balabdaoui; Raftery, 2007).

## Do número único à distribuição

Uma previsão pontual resume o resultado esperado por um único valor. Sua avaliação pode comparar esse número com o observado, por exemplo, por meio do erro absoluto ou do erro quadrático. Esses indicadores respondem a perguntas sobre a distância entre uma estimativa e o resultado, mas não mostram se o modelo descreveu adequadamente a incerteza ao redor dela.

Uma previsão probabilística, por sua vez, pode atribuir chances a eventos específicos — como a inflação superar determinado limite — ou descrever uma distribuição para todos os valores possíveis. Dois modelos podem apresentar a mesma previsão central e, ainda assim, atribuir probabilidades muito diferentes a uma inflação excepcionalmente alta. Avaliar somente o valor central deixaria essa diferença de fora.

Antes de qualquer comparação, é preciso definir a variável, o horizonte e o resultado usado na verificação. Uma previsão feita para a inflação dos próximos 12 meses não deve ser comparada diretamente a outra para o próximo mês. Também é importante estabelecer se o resultado de referência será a primeira divulgação ou uma versão posteriormente revisada dos dados.

## O que a calibração mostra

Considere um exemplo hipotético: em diversas ocasiões, um modelo atribui 30% de probabilidade de a inflação superar um limite previamente definido. Se, entre essas ocasiões, o evento ocorrer em uma proporção próxima de 30%, isso é compatível com a calibração para esse grupo de previsões. Não significa que exatamente três em cada dez eventos tenham de ocorrer em qualquer conjunto pequeno: frequências observadas também variam por acaso.

A avaliação deve reunir previsões comparáveis e verificar outras faixas de probabilidade. Agrupar previsões semelhantes pode ajudar quando é raro que o modelo repita exatamente a mesma probabilidade. O tamanho de cada grupo importa: poucos casos tornam a frequência observada especialmente instável.

Calibração é uma propriedade conjunta das previsões e dos resultados, não de uma previsão isolada (Gneiting; Balabdaoui; Raftery, 2007). Se um evento ao qual se atribuiu 30% acontece, isso não prova que a probabilidade estava errada; o mesmo vale se ele não acontece. Um único desfecho não revela qual era a chance verdadeira.

O Quadro 1 resume as perguntas que cada dimensão ajuda a responder e por que elas devem ser usadas em conjunto.

**Quadro 1 – Dimensões da avaliação de previsões**

| Dimensão | Pergunta principal | Limite da interpretação |
|---|---|---|
| Calibração | As probabilidades são compatíveis com as frequências observadas? | Uma boa compatibilidade agregada pode esconder diferenças entre situações. |
| Concentração | As distribuições são específicas ou muito dispersas? | Uma distribuição concentrada pode ser excessivamente confiante. |
| Regra de pontuação | Que perda ou nota resulta das probabilidades e do desfecho? | A comparação depende da regra escolhida e da amostra avaliada. |
| Erro pontual | A estimativa numérica ficou próxima do resultado? | O erro não avalia, sozinho, a distribuição de incerteza. |

Fonte: elaboração própria com base em (Gneiting; Balabdaoui; Raftery, 2007) e (Bjerregård; Møller; Madsen, 2021).

## Por que calibração não basta

Imagine outro exemplo hipotético: um modelo sempre informa a mesma probabilidade histórica de um evento, mesmo quando recebe informações novas. Essa estratégia pode apresentar boa calibração agregada, mas não necessariamente distingue situações de risco maior e menor. Uma previsão útil deve, quando possível, refletir informações relevantes sem perder a compatibilidade com os resultados.

Para distribuições completas, a **concentração**, também chamada de nitidez, descreve quanto da previsão está reunido em uma faixa estreita. Uma faixa muito ampla pode abranger muitos resultados, mas informar pouco sobre onde eles são mais prováveis. Em contrapartida, uma faixa estreita demais pode transmitir segurança indevida. O princípio é buscar previsões mais concentradas sujeitas à calibração, e não simplesmente estreitar intervalos (Gneiting; Balabdaoui; Raftery, 2007).

Mesmo uma boa calibração média pode ocultar problemas em certos períodos ou grupos. Por isso, quando houver dados suficientes, vale examinar separadamente horizontes e condições relevantes. Essas divisões também diminuem o número de observações em cada grupo, aumentando a incerteza da avaliação.

## Pontuações para comparar probabilidades

Uma regra simples para eventos binários é a **perda de Brier**: subtrai-se da probabilidade prevista o indicador do resultado — 1 se o evento ocorreu, 0 se não ocorreu — e eleva-se a diferença ao quadrado. Quanto menor a perda média, melhor o desempenho segundo esse critério.

Em um exemplo hipotético, se a probabilidade prevista é 30% e o evento ocorre, a perda é `(0,30 − 1)² = 0,49`. Se não ocorre, é `(0,30 − 0)² = 0,09`. As duas contas mostram por que uma avaliação precisa considerar vários casos: o mesmo anúncio recebe perdas diferentes conforme o desfecho.

A perda de Brier é uma regra de pontuação **própria**: em termos esperados, informar a própria probabilidade avaliada não é pior do que informar outra. Isso não quer dizer que a previsão mais cautelosa vencerá em toda amostra finita, nem que uma pontuação determine a causa de um erro.

Para distribuições de variáveis contínuas, há outras regras, como a pontuação logarítmica e o CRPS. Elas avaliam a distribuição diante do valor observado, mas têm propriedades e sensibilidades distintas (Bjerregård; Møller; Madsen, 2021). A escolha deve acompanhar a pergunta: se o interesse principal estiver nos extremos, uma média geral pode não descrever bem o desempenho nesses episódios. Há métodos específicos para examinar a calibração das caudas, embora a escassez de eventos extremos torne essa tarefa difícil (Allen et al., 2025).

## Uma comparação justa

Na prática, modelos devem ser avaliados sobre os mesmos eventos, horizontes e períodos, com previsões registradas antes de os resultados serem conhecidos. Convém calcular a pontuação média, examinar a calibração e verificar como os resultados variam entre situações relevantes. Diferenças pequenas na pontuação observada não bastam, por si, para estabelecer uma superioridade persistente.

Previsões pontuais continuam úteis quando a pergunta exige um número. Mas, quando decisões dependem de riscos e possibilidades alternativas, avaliar apenas esse número descarta parte essencial da informação. Calibração, concentração e pontuação oferecem perspectivas complementares: juntas, ajudam a verificar se a incerteza anunciada era informativa e compatível com os resultados, sem confundir probabilidade com certeza.

![Ilustração gerada por IA](../assets/imagens/2026-12-17-como-avaliar-previsoes-que-atribuem-probabilidades-ilustracao.webp)

## Referências

ALLEN, Sam; KOH, Jonathan; SEGERS, Johan; ZIEGEL, Johanna. Tail Calibration of Probabilistic Forecasts. **Journal of the American Statistical Association**, v. 120, n. 552, p. 2796-2808, 2025. DOI: [10.1080/01621459.2025.2506194](https://doi.org/10.1080/01621459.2025.2506194).

BJERREGÅRD, Mathias Blicher; MØLLER, Jan Kloppenborg; MADSEN, Henrik. An introduction to multivariate probabilistic forecast evaluation. **Energy and AI**, v. 4, p. 100058, 2021. DOI: [10.1016/j.egyai.2021.100058](https://doi.org/10.1016/j.egyai.2021.100058).

GNEITING, Tilmann; BALABDAOUI, Fadoua; RAFTERY, Adrian E.. Probabilistic Forecasts, Calibration and Sharpness. **Journal of the Royal Statistical Society Series B: Statistical Methodology**, v. 69, n. 2, p. 243-268, 2007. DOI: [10.1111/j.1467-9868.2007.00587.x](https://doi.org/10.1111/j.1467-9868.2007.00587.x).

*Texto elaborado com auxílio de IA e verificações automatizadas. Capa ilustrativa. Não constitui recomendação de investimento.*
