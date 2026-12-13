---
title: 'Regressão linear em Python: o que os coeficientes realmente mostram'
summary: Um exemplo hipotético mostra como estimar uma reta, interpretar suas unidades
  e distinguir uma associação estatística de um efeito causal.
date: '2026-12-13'
category: IA e Dados
image: 2026-12-13-regressao-linear-em-python-o-que-os-coeficientes-realmente-mostram.webp
featured: true
draft: false
automated: true
topic_id: python
angle: 'Use Python para estimar uma regressão linear simples e interpretar seus coeficientes:
  mostre como a associação entre duas variáveis depende da unidade de medida e por
  que incluir controles, por si só, não demonstra causalidade. Diferencie descrição
  estatística de identificação causal e destaque a im'
visual: Fotografia editorial horizontal, enquadramento oblíquo e cenário de sala de
  trabalho contemporânea. No centro de uma mesa fosca, uma folha sem inscrições traz
  pontos discretos feitos à mão e uma linha reta traçada entre eles; ao lado, lápis
  e régua usados, sem números visíveis. Um laptop fechado aparece parcialmente ao
  fundo, fora de foco. Luz natural lateral, paleta de azul acinzentado, madeira clara
  e grafite, composição equilibrada com espaço livre ao redor. Sem texto, marcas,
  logotipos ou telas legíveis.
---

## Uma pergunta, duas interpretações

Se pessoas que dedicam mais horas a um curso apresentam notas maiores, cada hora adicional melhora a nota? Uma regressão linear simples pode quantificar a associação observada entre horas e notas. Ela não responde, sozinha, à pergunta sobre o efeito de acrescentar uma hora de estudo.

A distinção importa em economia e em políticas públicas: o mesmo raciocínio vale para relações entre renda e consumo ou entre participação em um programa e emprego. Antes de atribuir uma mudança em um resultado a alguma intervenção, é preciso avaliar o que teria acontecido sem ela. Essa situação alternativa é o **contrafactual**, elemento central da análise causal (Varian, 2016).

A seguir, todos os dados são **hipotéticos** e servem apenas para ilustrar o método. Não representam resultados de um curso real.

## A reta estimada

Uma regressão linear simples descreve uma variável de resultado, aqui chamada de nota, por meio de uma reta associada a uma variável explicativa, as horas de estudo. Sua forma é:

`nota estimada = intercepto + inclinação × horas`

A inclinação informa quanto a nota ajustada pela reta varia quando as horas aumentam uma unidade. O intercepto é o valor ajustado quando as horas são zero. Pelo método dos mínimos quadrados, os coeficientes são escolhidos para minimizar a soma dos quadrados das diferenças entre as notas observadas e as estimadas.

Essas diferenças são os **resíduos**. A reta resume um padrão na amostra; ela não precisa passar por todos os pontos. Além disso, o ajuste linear supõe que a mudança prevista na nota para cada hora adicional seja constante, uma simplificação que pode ser inadequada para outras bases.

## Estimando com Python

O exemplo usa cinco pares de observações inventados. Para executá-lo, é necessário ter a biblioteca NumPy instalada:

```python
import numpy as np

# Dados inteiramente hipotéticos
horas = np.array([1, 2, 3, 4, 5], dtype=float)
notas = np.array([3, 4, 4, 6, 8], dtype=float)

# A primeira coluna estima o intercepto; a segunda, a inclinação.
X = np.column_stack([np.ones(len(horas)), horas])
coeficientes = np.linalg.lstsq(X, notas, rcond=None)[0]
intercepto, inclinacao = coeficientes

notas_estimadas = X @ coeficientes
residuos = notas - notas_estimadas
r2 = 1 - np.sum(residuos ** 2) / np.sum((notas - notas.mean()) ** 2)

print(f"Intercepto: {intercepto:.2f}")
print(f"Inclinação: {inclinacao:.2f}")
print(f"R²: {r2:.2f}")
```

Para esses dados inventados, a reta tem intercepto de 1,4 ponto e inclinação de 1,2 ponto por hora. Portanto, a nota ajustada aumenta 1,2 ponto para cada hora adicional **na descrição linear da amostra**. Isso não significa que dar uma hora extra a um aluno produziria necessariamente esse ganho.

O intercepto é a nota estimada para zero hora. Como o exemplo só contém valores de uma a cinco horas, essa interpretação depende de estender a reta além dos dados disponíveis. Mesmo dentro do intervalo observado, uma nota ajustada não é uma garantia para uma pessoa específica.

O `R²` mede a parcela da variação das notas da amostra explicada pelo ajuste linear com intercepto. Um valor elevado indica proximidade maior entre a reta e os dados usados no ajuste, segundo essa medida; não estabelece causalidade nem assegura bom desempenho em outra amostra. Com apenas cinco observações hipotéticas, tampouco há base para generalizar a relação.

## Por que a unidade muda o coeficiente

A inclinação tem unidade: **pontos de nota por hora**. Se o tempo for registrado em minutos, os mesmos valores de estudo passam a ser 60 vezes maiores numericamente. A inclinação, então, torna-se 60 vezes menor: 0,02 ponto por minuto. Multiplicada por 60 minutos, ela continua correspondendo a 1,2 ponto por hora.

Da mesma forma, mudar a escala da nota altera o número que aparece no coeficiente. Se todas as notas forem multiplicadas por dez, tanto a inclinação quanto o intercepto também serão multiplicados por dez. As previsões descrevem a mesma relação, apenas expressa em outra escala.

Isso ajuda a evitar comparações enganosas. Uma inclinação numericamente maior não demonstra, por si, uma associação mais forte entre bases cujas variáveis usam unidades diferentes. Também é importante não confundir uma variação absoluta, como pontos de nota, com uma variação percentual. A inclinação da regressão em níveis não é automaticamente uma elasticidade.

## Acrescentar controles resolve?

Suponha agora que se disponha de uma medida de conhecimento anterior. Uma regressão múltipla poderia incluir horas de estudo e conhecimento anterior como variáveis explicativas. O coeficiente das horas resumiria a associação ajustada pelo conhecimento anterior, segundo a forma especificada do modelo.

Esse ajuste pode ser útil porque alunos com conhecimentos prévios diferentes podem estudar quantidades diferentes e também obter notas diferentes. Contudo, incluir um controle não garante que todos os fatores relevantes tenham sido medidos corretamente. Motivação, condições de estudo ou qualidade do ensino, por exemplo, poderiam permanecer fora do modelo. A discussão sobre confundimento e seu controle é parte fundamental do desenho de estudos causais (Greenland; Pearl; Robins, 1999).

Além disso, nem toda variável disponível deve ser incluída automaticamente. Uma característica medida depois do início do estudo pode ser, ela própria, afetada pelas horas estudadas. Controlá-la sem considerar seu papel pode mudar a pergunta respondida ou introduzir distorções. A escolha exige hipóteses sobre como as variáveis se relacionam, não apenas uma lista extensa de colunas na base.

A literatura sobre regressão em estudos observacionais também examina como diferentes ajustes atribuem pesos implícitos às observações e se relacionam a características como equilíbrio entre grupos e representatividade (Chattopadhyay; Zubizarreta, 2022). Assim, um coeficiente ajustado deve ser acompanhado da descrição da população, das variáveis incluídas e das hipóteses relevantes.

## Da descrição à identificação causal

Para formular a pergunta causal, imagine comparar a nota que o mesmo aluno obteria com uma hora adicional à nota que obteria sem ela, mantendo pertinente o restante da intervenção. Na prática, só se observa um desses resultados para a mesma situação. É necessário construir uma comparação capaz de informar o resultado ausente.

Um experimento com atribuição aleatória de tempo adicional, quando viável e bem executado, pode ajudar a criar grupos comparáveis. Em dados observacionais, a identificação depende de outras hipóteses e de um desenho adequado à pergunta. Em qualquer caso, a interpretação causal é condicional às suposições adotadas; ela não decorre simplesmente da aparência da reta ou da presença de controles (Pearl, 2009).

Também convém examinar resíduos, possíveis valores extremos e a forma da relação antes de confiar no resumo linear. Se a associação variar muito ao longo das horas ou entre grupos, uma única inclinação pode esconder diferenças importantes. Intervalos de confiança podem expressar incerteza estatística sob hipóteses apropriadas, mas não corrigem automaticamente confundimento ou um desenho inadequado.

## Conclusão

O Python permite estimar uma regressão em poucas linhas, mas a interpretação exige mais do que executar o código. No exemplo, a inclinação descreve pontos de nota por hora e muda numericamente quando a unidade muda. Controles podem tornar uma comparação mais informativa, mas não a transformam automaticamente em causal. Para falar em efeito de uma intervenção, é preciso explicitar o contrafactual, justificar o desenho e avaliar as hipóteses que sustentam a comparação.

## Referências

CHATTOPADHYAY, Ambarish; ZUBIZARRETA, José R. On the implied weights of linear regression for causal inference. **Biometrika**, v. 110, n. 3, p. 615-629, 2022. DOI: [10.1093/biomet/asac058](https://doi.org/10.1093/biomet/asac058).

GREENLAND, Sander; PEARL, Judea; ROBINS, James M.. Confounding and Collapsibility in Causal Inference. **Statistical Science**, v. 14, n. 1, p. 29-46, 1999. DOI: [10.1214/ss/1009211805](https://doi.org/10.1214/ss/1009211805).

PEARL, Judea. Causal inference in statistics: An overview. **Statistics Surveys**, v. 3, n. none, p. 96-146, 2009. DOI: [10.1214/09-ss057](https://doi.org/10.1214/09-ss057).

VARIAN, Hal R.. Causal inference in economics and marketing. **Proceedings of the National Academy of Sciences**, v. 113, n. 27, p. 7310-7315, 2016. DOI: [10.1073/pnas.1510479113](https://doi.org/10.1073/pnas.1510479113).

*Texto elaborado com auxílio de IA e verificações automatizadas. Capa ilustrativa. Não constitui recomendação de investimento.*
