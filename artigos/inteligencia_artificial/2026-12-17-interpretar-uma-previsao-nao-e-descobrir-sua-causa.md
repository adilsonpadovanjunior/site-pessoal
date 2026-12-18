---
published_at: '2026-12-17T23:27:32.110033-03:00'
title: Interpretar uma previsão não é descobrir sua causa
summary: Importância por permutação e valores SHAP ajudam a entender modelos econômicos,
  mas respondem a perguntas diferentes da inferência causal. Seus resultados dependem
  do modelo, dos dados e das escolhas de referência.
date: '2026-12-17'
category: IA e Dados
image: 2026-12-17-interpretar-uma-previsao-nao-e-descobrir-sua-causa.webp
featured: true
draft: false
automated: true
topic_id: edu_3_3
angle: Explicar como interpretar modelos de aprendizado de máquina usados em análises
  econômicas, distinguindo importância das variáveis, explicações locais e efeitos
  causais. Mostrar por que métodos como importância por permutação e valores SHAP
  podem mudar com a escolha do modelo, a correlação entre pred
visual: Fotografia editorial horizontal de uma oficina técnica desocupada, vista em
  perspectiva diagonal. Sobre uma bancada de madeira, um mecanismo de precisão parcialmente
  desmontado repousa ao lado de outro conjunto fechado; ferramentas organizadas e
  peças compatíveis ocupam o espaço de forma natural, sem indicar uma sequência de
  causa e efeito. Ao fundo, prateleiras e equipamentos semelhantes aparecem em planos
  suaves. Luz natural difusa, paleta sóbria de madeira, metal e cinza, composição
  documental realista. A cena evoca o exame de como um modelo funciona, sem sugerir
  que observar seus componentes revele as causas de um resultado econômico. Sem pessoas,
  rostos, mãos, partes do corpo, silhuetas ou reflexos humanos; sem telas, gráficos,
  placas, etiquetas, documentos, papéis, logotipos ou texto sobreposto.
---

Um modelo pode prever quais empresas apresentam maior risco de inadimplência sem revelar o que aconteceria se uma delas recebesse mais crédito. A distinção importa porque uma previsão descreve o resultado esperado com base nas informações disponíveis, enquanto uma pergunta causal trata das consequências de uma intervenção. Confundir as duas pode transformar uma associação útil em uma justificativa inadequada para uma decisão.

Como interpretar, então, as variáveis usadas por um modelo de aprendizado de máquina? A resposta depende da pergunta. Algumas ferramentas resumem quais informações ajudam o modelo a prever em um conjunto de casos. Outras explicam uma previsão específica. Nenhuma delas, por si só, demonstra que alterar uma variável produzirá o efeito indicado pela previsão.

A interpretabilidade é especialmente importante em decisões de alto impacto e na investigação de problemas dos modelos. A literatura também chama atenção para a existência de diferentes modelos com bom desempenho, cuja estrutura pode levar a interpretações distintas (Rudin et al., 2022).

## Três perguntas diferentes

Imagine um modelo hipotético que estima a probabilidade de inadimplência de empresas usando informações disponíveis antes da previsão, como faturamento, endividamento e histórico de pagamentos. Uma análise global pergunta quais variáveis são importantes para o desempenho do modelo em um conjunto de empresas. Uma explicação local pergunta como os dados de uma empresa contribuem para a previsão atribuída a ela. Já uma análise causal pergunta, por exemplo, o que mudaria na inadimplência se uma política alterasse o acesso ao crédito.

O Quadro 1 organiza essas perguntas. A diferença central não é apenas a escala da análise. É também o objeto: desempenho preditivo, previsão individual ou resultado de uma intervenção.

**Quadro 1 - Perguntas para interpretar modelos**

| Abordagem | Pergunta | Limite principal |
|---|---|---|
| Importância global | Quais informações ajudam este modelo a prever no conjunto avaliado? | Importância preditiva não identifica, por si, uma causa. |
| Explicação local | Como o modelo atribui uma previsão para este caso em relação a uma referência? | A atribuição depende do modelo e do procedimento de explicação. |
| Inferência causal | O que mudaria no resultado sob uma intervenção definida? | A resposta depende do desenho do estudo e de suas hipóteses. |

Fonte: elaboração própria com base em (Rudin et al., 2022) e (Yao et al., 2021).

## O que mede a permutação

A importância por permutação examina quanto o desempenho de um modelo já treinado muda quando os valores de uma variável são embaralhados entre observações de um conjunto de avaliação. O embaralhamento preserva os valores existentes, mas rompe sua ligação original com os demais dados de cada observação. Se o erro de previsão aumenta bastante, a variável era importante para aquele modelo, naquele conjunto e segundo aquela medida de erro.

O resultado não mostra quanto o desfecho mudaria se a variável fosse modificada no mundo real. Embaralhar faturamentos entre empresas, por exemplo, não equivale a implementar uma política que altere seu faturamento. Também não é um teste que elimina necessariamente toda a informação relacionada à variável: outros dados podem carregar sinais semelhantes.

Isso é particularmente relevante quando preditores são correlacionados. Suponha que faturamento e movimentação financeira contenham informações parecidas. Um modelo pode recorrer a ambos. Ao embaralhar apenas um deles, o outro pode continuar fornecendo parte da informação, e a perda de desempenho associada à primeira variável pode ser pequena. Isso não prova que a informação econômica representada por ela seja irrelevante.

O embaralhamento também pode criar combinações pouco plausíveis, como associar a uma empresa um faturamento incompatível com suas demais características. Nesse caso, a avaliação passa a incluir situações distantes das observadas. Agrupar variáveis relacionadas ou usar procedimentos que considerem sua dependência pode ajudar a formular outra pergunta, mas não elimina automaticamente todas as dificuldades de interpretação.

## O que uma explicação SHAP acrescenta

Valores SHAP atribuem parcelas da diferença entre a previsão de um caso e uma previsão de referência às variáveis utilizadas pelo modelo. De forma intuitiva, o método compara contribuições das variáveis em diferentes combinações. Assim, uma explicação local pode indicar que certos dados da empresa hipotética empurraram a previsão para cima da referência, enquanto outros a puxaram para baixo.

Essa decomposição explica a saída do modelo, não o processo econômico que gerou a inadimplência. Uma contribuição positiva do endividamento significa que, naquela explicação, ele elevou a previsão em relação à referência. Não significa necessariamente que reduzir o endividamento por qualquer meio diminuiria a probabilidade real de inadimplência na mesma proporção.

A referência importa. Comparar a empresa com uma população ampla ou com um grupo de empresas semelhantes pode produzir atribuições diferentes, porque muda o padrão contra o qual a previsão é avaliada. A forma de tratar variáveis ausentes nas comparações também importa, sobretudo quando os preditores são correlacionados. Métodos que preservam dependências entre variáveis e métodos que as rompem podem distribuir as contribuições de maneira diferente.

Explicações locais também podem ser resumidas para descrever padrões em muitos casos, mas esse resumo não é a mesma medida que a importância por permutação. Um agrega atribuições de previsões individuais. O outro examina a mudança no desempenho após embaralhar informações. Portanto, rankings diferentes não são, por si, sinal de que um dos resultados esteja errado.

## Quando modelos semelhantes contam histórias diferentes

Mesmo que dois modelos apresentem desempenho preditivo semelhante, um pode se apoiar mais no faturamento e outro na movimentação financeira. Se ambas as variáveis trouxerem informações relacionadas, as explicações podem mudar com a escolha do modelo, embora a qualidade das previsões seja parecida. A possibilidade de existirem vários bons modelos é uma questão central para a interpretabilidade (Rudin et al., 2022).

Por isso, convém relatar qual modelo foi explicado, quais dados entraram na avaliação, qual medida de desempenho foi usada e qual população serviu de referência para as explicações locais. Comparar resultados entre modelos plausíveis e verificar sua estabilidade em diferentes conjuntos de avaliação ajuda a revelar conclusões frágeis. Uma explicação visualmente convincente não substitui esse exame.

Também é importante verificar se as variáveis estavam disponíveis no momento em que a previsão seria feita. Um dado conhecido apenas depois da inadimplência poderia tornar a explicação aparentemente informativa, mas não serviria para uma previsão feita antes do evento.

## O passo adicional para falar em causa

Uma pergunta causal exige definir a intervenção e o resultado que se deseja comparar. No exemplo, seria preciso especificar o que significa ampliar o acesso ao crédito, para quais empresas e em que período. A análise busca comparar o resultado sob essa intervenção com o resultado que teria ocorrido sem ela, para as mesmas unidades ou uma população de interesse.

Como não se observam os dois resultados para a mesma unidade na mesma situação, a comparação exige um desenho e hipóteses apropriados. Uma revisão de métodos de inferência causal em dados observacionais apresenta essas abordagens no quadro de resultados potenciais, inclusive métodos que incorporam aprendizado de máquina (Yao et al., 2021). Outra revisão discute variáveis instrumentais como estratégia para lidar com confundimento não observado, sob condições de identificação específicas (Wu et al., 2025). Um instrumento candidato, porém, não se torna válido apenas por estar disponível nos dados.

Em síntese, importância por permutação ajuda a examinar a dependência do desempenho em relação às informações. SHAP ajuda a decompor previsões em relação a uma referência. Ambas tornam o funcionamento de um modelo mais examinável, mas a escolha de uma política exige uma pergunta causal e evidências compatíveis com ela.

![Ilustração gerada por IA](../assets/imagens/2026-12-17-interpretar-uma-previsao-nao-e-descobrir-sua-causa-ilustracao.webp)

## Referências

RUDIN, Cynthia; CHEN, Chaofan; CHEN, Zhi; HUANG, Haiyang; SEMENOVA, Lesia; ZHONG, Chudi. Interpretable machine learning: Fundamental principles and 10 grand challenges. **Statistics Surveys**, v. 16, n. none, p. 1-85, 2022. DOI: [10.1214/21-ss133](https://doi.org/10.1214/21-ss133).

WU, Anpeng; KUANG, Kun; XIONG, Ruoxuan; WU, Fei. Instrumental Variables in Causal Inference and Machine Learning: A Survey. **ACM Computing Surveys**, v. 57, n. 11, p. 1-36, 2025. DOI: [10.1145/3735969](https://doi.org/10.1145/3735969).

YAO, Liuyi; CHU, Zhixuan; LI, Sheng; LI, Yaliang; GAO, Jing; ZHANG, Aidong. A Survey on Causal Inference. **ACM Transactions on Knowledge Discovery from Data**, v. 15, n. 5, p. 1-46, 2021. DOI: [10.1145/3444944](https://doi.org/10.1145/3444944).

*Texto elaborado com auxílio de IA e verificações automatizadas. Capa ilustrativa. Não constitui recomendação de investimento.*
