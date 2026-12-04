# Fatores associados aos preços de automóveis na Tabela FIPE

**Autor:** Matheus Henrique Rocha Torres Pereira dos Anjos  
**Curso:** Programação em Python para Data Science — SENAI

## 1. Introdução e objetivo

A Tabela FIPE apresenta valores de referência de veículos no mercado brasileiro. Este trabalho tem como objetivo analisar como os preços dos automóveis se relacionam com a marca, o combustível, a idade e o período de referência.

## 2. Metodologia

Foi utilizada a base aberta fipeX, com registros de automóveis em janeiro e julho de 2021 a 2025. A seleção de dois meses por ano reduziu o volume de dados para análise. Foram removidos registros duplicados, preços inválidos e registros sem informações essenciais. Os preços foram convertidos de centavos para reais e a idade aproximada foi calculada pela diferença entre o ano de referência e o ano-modelo.

A análise utilizou Python, Pandas e NumPy, com medidas de tendência central, dispersão e correlação. Os gráficos foram produzidos com Matplotlib e Seaborn. Também foi desenvolvido um dashboard com Dash e Plotly, com filtros por ano de referência, marca e combustível.

## 3. Resultados

### Estatística descritiva

A base tratada utilizada na análise contém 275.667 registros. A média dos preços foi de R$ 130.264,09, a mediana foi de R$ 44.961,00 e a moda foi de R$ 69.990,00. O desvio padrão foi de R$ 371.583,89. Os preços variaram de R$ 1.642,00 a R$ 9.359.025,00.

A diferença entre a média e a mediana indica uma distribuição assimétrica, com valores muito elevados que influenciam a média. A mediana é uma medida mais adequada para representar o centro dessa distribuição.

### Marca e combustível

Entre as dez marcas com mais registros, Mercedes-Benz apresentou a maior mediana (R$ 116.525,00), enquanto Peugeot apresentou a menor (R$ 22.680,50).

Os automóveis híbridos apresentaram mediana de R$ 386.920,00 e os elétricos, R$ 274.739,00. Os veículos a gasolina apresentaram mediana de R$ 31.150,00, e os a álcool, R$ 10.498,00. Essas diferenças podem estar relacionadas também à idade, ao modelo e à composição das categorias.

### Idade dos veículos

A correlação entre idade e preço dos usados de 0 a 20 anos foi de aproximadamente -0,25, indicando uma relação linear negativa fraca. Em geral, os preços medianos diminuíram conforme a idade aumentou. A mediana dos veículos zero quilômetro foi de R$ 238.533,50, e a dos usados de todas as idades foi de R$ 42.816,00.

### Evolução dos preços

O preço mediano passou de R$ 33.925,00 em janeiro de 2021 para R$ 52.265,50 em julho de 2025, uma elevação nominal de aproximadamente 54,06%. Essa mudança também pode refletir diferenças nos modelos disponíveis em cada período.

Para comparar veículos equivalentes, foram selecionados usados com o mesmo código FIPE, ano-modelo e combustível em janeiro de 2021 e julho de 2025, excluindo chaves repetidas em cada período. Das 24.802 combinações comparáveis, 21.365 (86,14%) valorizaram, 3.436 (13,85%) desvalorizaram e uma manteve o mesmo valor. A variação percentual mediana foi de 19,86%.

![Painel de gráficos](painel.png)

## 4. Conclusão

Os resultados apoiam as três hipóteses do trabalho: os usados mais antigos tendem a apresentar preços menores, existem diferenças entre marcas e combustíveis, e os preços de referência variaram ao longo do período analisado.

A idade apresenta associação negativa com o preço, mas não explica sozinha as diferenças observadas. O dashboard permite explorar os dados e comparar grupos de veículos de acordo com os filtros selecionados.

A análise considera apenas janeiro e julho de cada ano. Os valores não foram corrigidos pela inflação, não representam vendas realizadas e não consideram características individuais, como conservação e quilometragem. As associações encontradas não comprovam relações de causa e efeito.

## 5. Fonte

[fipeX — Veículos Brasil](https://huggingface.co/datasets/alanwgt/fipex-veiculos-brasil)
