---
published_at: '2026-12-21T17:02:10.193097-03:00'
title: Como transformar uma pergunta econômica em uma análise reproduzível com Python
summary: Uma análise reproduzível liga pergunta, dados, limpeza e resultados em um
  fluxo documentado. Um exemplo hipotético mostra como escolhas sobre frequência e
  valores ausentes alteram a interpretação.
date: '2026-12-21'
category: IA e Dados
image: 2026-12-21-como-transformar-uma-pergunta-economica-em-uma-analise-reproduzivel-com-python.webp
featured: true
draft: false
automated: true
topic_id: python
angle: 'Explicar como transformar uma pergunta econômica em uma análise quantitativa
  reproduzível com Python: organizar os dados, verificar unidades e frequências, documentar
  decisões de limpeza e produzir tabelas ou gráficos que possam ser refeitos. Usar
  um exemplo hipotético para mostrar por que código re'
visual: 'Assunto obrigatório: Como transformar uma pergunta econômica em uma análise
  reproduzível com Python. Subtítulo: Uma análise reproduzível liga pergunta, dados,
  limpeza e resultados em um fluxo documentado. Um exemplo hipotético mostra como
  escolhas sobre frequência e valores ausentes alteram a interpretação.. Descrição
  visual: Ilustração científica editorial horizontal, profissional e sóbria, sobre
  transformar uma pergunta econômica em uma análise reproduzível com Python. Mostrar
  um fluxo visual da esquerda para a direita: dados estruturados em pequenos blocos
  abstratos, uma etapa de organização e verificação representada por formas ordenadas
  e ausências visualmente distinguíveis, código simbolizado por linhas de caracteres
  não legíveis e, por fim, uma saída analítica esquemática em gráfico simples. Conectar
  as etapas com linhas discretas para comunicar um processo documentado e passível
  de execução novamente, sem sugerir que o código valide automaticamente as escolhas
  ou prove uma explicação econômica. Elementos gráficos meramente ilustrativos, sem
  representar resultados empíricos. Fundo claro, paleta econômica discreta e composição
  limpa, com hierarquia visual clara. Não incluir pessoas, mãos, rostos, silhuetas,
  reflexos humanos, números, escalas, equações, palavras legíveis, rótulos, marcas,
  texto sobrepo'
aviso_editorial: nenhum
capa_ilustrativa: true
---

Uma cidade vendeu mais produtos no segundo mês do que no primeiro? A pergunta parece simples, mas respondê-la exige definir o que será contado, conferir se os períodos são comparáveis e decidir como tratar registros ausentes. Python pode organizar essas etapas em uma sequência que outra pessoa consiga examinar e executar novamente.

Reproduzir uma análise computacional significa obter os mesmos resultados a partir dos mesmos dados, código e ambiente de software. Isso não é o mesmo que comprovar uma explicação econômica ou repetir um estudo com novos dados. O código pode executar corretamente uma escolha inadequada. Por isso, a transparência precisa alcançar também as decisões que antecedem o cálculo.

Na pesquisa econômica empírica, organizar arquivos, escrever código compreensível e automatizar as etapas são princípios complementares para ligar dados, programas e resultados (Orozco et al., 2020). O objetivo não é apenas facilitar a execução. É permitir que alguém identifique o que foi feito e avalie se o procedimento responde à pergunta.

## Da pergunta à medida

Considere um exemplo inteiramente hipotético: uma equipe quer comparar a quantidade mensal de unidades vendidas por uma loja em janeiro e fevereiro. Cada registro representa um dia de operação e informa uma data e a quantidade de unidades vendidas. Não há preços, receitas ou dados de outras lojas.

A medida escolhida é a soma das unidades registradas em cada mês. Ela responde à pergunta sobre quantidade vendida, não sobre faturamento. Também não indica, por si só, se a loja vendeu mais por dia de operação, pois os meses podem ter números diferentes de dias registrados.

Antes de calcular, é necessário registrar a unidade de medida, o período coberto e o significado de cada linha. Se uma base registrar vendas diárias e outra trouxer totais mensais, somar todos os valores sem distingui-los contaria parte das vendas duas vezes. Da mesma forma, comparar unidades com milhares de unidades sem conversão produziria um resultado enganoso.

A frequência também afeta a interpretação. Um total mensal é apropriado para comparar o volume acumulado no mês. Uma média diária responde a outra pergunta e depende de quais dias entram no denominador. Não existe uma transformação universalmente correta: ela precisa corresponder ao conceito definido no início.

## Um exemplo que pode ser refeito

Suponha que a base hipotética contenha quatro registros. Em janeiro, há vendas de 10 e 15 unidades em dois dias. Em fevereiro, há um registro de 20 unidades e outro cujo valor está ausente. A ausência não significa necessariamente venda zero. Pode representar uma falha de registro ou informação ainda não disponível.

O trecho abaixo cria esses dados em memória e calcula a soma dos valores disponíveis por mês. A coluna de ausências mantém visível o que o total, sozinho, esconderia. Para executá-lo, é necessário ter Python e a biblioteca pandas instalados.

```python
import pandas as pd

dados = pd.DataFrame({
    "data": ["2025-01-02", "2025-01-03", "2025-02-03", "2025-02-04"],
    "unidades": [10, 15, 20, None],
})

dados["data"] = pd.to_datetime(dados["data"], errors="raise")
assert not dados["data"].duplicated().any(), "Datas duplicadas"
assert (dados["unidades"].dropna() >= 0).all(), "Valor negativo"

dados["mes"] = dados["data"].dt.to_period("M")
resumo = dados.groupby("mes").agg(
    total_disponivel=("unidades", lambda x: x.sum(min_count=1)),
    registros=("unidades", "size"),
    ausentes=("unidades", lambda x: x.isna().sum()),
)
print(resumo)
```

No exemplo, janeiro soma 25 unidades disponíveis, sem valores ausentes nos dois registros. Fevereiro soma 20 unidades disponíveis, mas um dos dois registros não informa a quantidade. O cálculo mostra que o total observado em fevereiro é menor. Ele não permite concluir que o total efetivamente vendido no mês foi menor, pois a quantidade ausente é desconhecida.

O código também não prova que todos os dias de operação foram incluídos. Os dois registros por mês são apenas os registros da base hipotética. Para avaliar cobertura em uma aplicação real, seria preciso comparar as datas com um calendário de operação confiável. Sem isso, mesmo um mês sem células vazias pode estar incompleto.

A opção `min_count=1` evita que um grupo composto apenas de valores ausentes apareça como soma zero. Já as verificações de datas duplicadas e valores negativos fazem o programa parar se encontrar situações incompatíveis com as regras adotadas. Essas regras pressupõem um registro por dia e quantidades não negativas. Se a base contiver devoluções ou várias transações diárias, seria necessário adaptar as verificações à sua estrutura.

## Limpar não é apagar

Em uma análise real, a limpeza deve preservar o arquivo original e produzir uma versão tratada por meio de etapas registradas. Converter datas, padronizar unidades e identificar duplicidades são operações possíveis. Excluir uma linha, corrigir um valor ou preencher uma lacuna exige uma justificativa específica.

Uma duplicidade aparente, por exemplo, pode ser erro de importação ou duas operações legítimas na mesma data. Antes de removê-la, convém verificar quais colunas identificam uma observação. Se uma correção depender de uma fonte adicional, a origem da informação e a regra aplicada devem acompanhar o projeto.

Também é importante distinguir um valor ausente de zero. No exemplo, preencher a lacuna de fevereiro com zero geraria o mesmo total numérico disponível, mas acrescentaria uma suposição não sustentada: a de que não houve venda naquele registro. Uma apresentação que omitisse essa escolha poderia transmitir uma certeza que os dados não oferecem.

## Do resultado à entrega

Depois de calcular, uma tabela gerada pelo programa pode reunir os totais e os indicadores de cobertura. Um gráfico mensal pode mostrar a evolução dos valores disponíveis, desde que sinalize períodos incompletos. Títulos, unidades e notas devem ser produzidos junto com os resultados ou documentados no fluxo, para que uma atualização não deixe rótulos desatualizados.

O projeto precisa informar como executar o código, onde estão os dados e quais versões de Python e das bibliotecas foram usadas. Também convém registrar a origem e a data de obtenção dos dados e as condições de acesso. Quando houver dados confidenciais, instruções de acesso e, quando possível, dados de teste sem informações sensíveis ajudam a examinar o funcionamento, mas não substituem os dados originais para reproduzir os resultados.

Compartilhar arquivos não garante execução imediata. Em um exercício com artigos de economia aplicada, pesquisadores tentaram reproduzir 152 trabalhos e conseguiram reproduzir integralmente 68. O estudo relata que muitos exigiram mudanças complexas no código, inclusive entre os parcialmente reproduzidos (Herbert et al., 2024). Esse resultado descreve os trabalhos avaliados, não uma taxa universal para toda a pesquisa econômica.

Por fim, executar o mesmo script duas vezes é apenas uma verificação inicial. Outra pessoa deve conseguir seguir as instruções, reconstruir a saída e entender por que cada decisão foi tomada. Se o resultado mudar quando se altera uma regra plausível de limpeza, essa sensibilidade também merece ser apresentada.

Python ajuda a tornar o percurso explícito, mas não escolhe sozinho a medida correta nem recupera informação ausente. A análise reproduzível é aquela em que a pergunta, os limites dos dados e as escolhas de cálculo permanecem visíveis do início à conclusão.

## Referências

HERBERT, Sylvérie; KINGI, Hautahi; STANCHI, Flavio; VILHUBER, Lars. Reproduce to validate: A comprehensive study on the reproducibility of economics research. **Canadian Journal of Economics/Revue canadienne d'économique**, v. 57, n. 3, p. 961-988, 2024. DOI: [10.1111/caje.12728](https://doi.org/10.1111/caje.12728).

OROZCO, Valérie; BONTEMPS, Christophe; MAIGNÉ, Elise; PIGUET, Virginie; HOFSTETTER, Annie; LACROIX, Anne; LEVERT, Fabrice; ROUSSELLE, Jean‐Marc. HOW TO MAKE A PIE: REPRODUCIBLE RESEARCH FOR EMPIRICAL ECONOMICS AND ECONOMETRICS. **Journal of Economic Surveys**, v. 34, n. 5, p. 1134-1169, 2020. DOI: [10.1111/joes.12389](https://doi.org/10.1111/joes.12389).

*Texto elaborado com auxílio de inteligência artificial e submetido a verificações automatizadas. Imagem de capa ilustrativa.*
