import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px

# Carregamento da base tratada
df = pd.read_parquet('data/processed/veiculos_tratados.parquet')

anos = ['Todos'] + sorted(df['ano_referencia'].unique().tolist())
marcas = ['Todas'] + sorted(df['nome_marca'].unique().tolist())
combustiveis = ['Todos'] + sorted(df['nome_combustivel'].unique().tolist())

app = Dash(__name__)
app.title = 'Auto Analytics'

# Organização do dashboard
app.layout = html.Div([
    html.H1('Auto Analytics', style={'color': '#24557a'}),
    html.P('Análise de preços de automóveis — SENAI'),
    html.P('Janeiro e julho de 2021 a 2025 | Preços de referência da FIPE'),
    html.Div([
        html.Div([html.Label('Ano de referência'), dcc.Dropdown(anos, 'Todos', id='ano', clearable=False)]),
        html.Div([html.Label('Marca'), dcc.Dropdown(marcas, 'Todas', id='marca', clearable=False)]),
        html.Div([html.Label('Combustível'), dcc.Dropdown(combustiveis, 'Todos', id='combustivel', clearable=False)])
    ], style={'display': 'grid', 'gridTemplateColumns': 'repeat(auto-fit, minmax(200px, 1fr))', 'gap': '15px'}),
    html.H3('Resumo estatístico'),
    html.Div(id='resumo', style={'backgroundColor': '#eaf1f6', 'padding': '15px', 'lineHeight': '1.8'}),
    html.Div([
        dcc.Graph(id='grafico_marca'),
        dcc.Graph(id='grafico_combustivel'),
        dcc.Graph(id='grafico_idade'),
        dcc.Graph(id='grafico_periodo')
    ], style={'display': 'grid', 'gridTemplateColumns': 'repeat(auto-fit, minmax(min(100%, 450px), 1fr))', 'gap': '15px'}),
    html.P('As linhas ligam os períodos observados: janeiro e julho de cada ano.'),
    html.P('Os resultados mostram associações, não causas. Valores sem ajuste pela inflação.'),
    html.A('Fonte: fipeX — Veículos Brasil', href='https://huggingface.co/datasets/alanwgt/fipex-veiculos-brasil')
], style={'maxWidth': '1200px', 'margin': 'auto', 'padding': '20px', 'fontFamily': 'Arial'})

# Formatação dos preços em reais
def formatar_reais(valor):
    return 'R$ ' + f'{valor:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')

# Atualização dos gráficos conforme os filtros
@app.callback(
    Output('resumo', 'children'),
    Output('grafico_marca', 'figure'),
    Output('grafico_combustivel', 'figure'),
    Output('grafico_idade', 'figure'),
    Output('grafico_periodo', 'figure'),
    Input('ano', 'value'), Input('marca', 'value'), Input('combustivel', 'value')
)
def atualizar_graficos(ano, marca, combustivel):
    dados = df
    if ano != 'Todos':
        dados = dados[dados['ano_referencia'] == ano]
    if marca != 'Todas':
        dados = dados[dados['nome_marca'] == marca]
    if combustivel != 'Todos':
        dados = dados[dados['nome_combustivel'] == combustivel]

    if len(dados) == 0:
        vazio = px.bar(title='Nenhum registro encontrado', template='plotly_white')
        return 'Nenhum registro para os filtros selecionados.', vazio, vazio, vazio, vazio

    # Resumo estatístico
    media = dados['valor_reais'].mean()
    mediana = dados['valor_reais'].median()
    quantidade = f'{len(dados):,}'.replace(',', '.')
    resumo = f'Registros: {quantidade} | Preço médio: {formatar_reais(media)} | Preço mediano: {formatar_reais(mediana)}'

    # Preço por marca
    principais_marcas = dados['nome_marca'].value_counts().head(10).index
    dados_marca = dados[dados['nome_marca'].isin(principais_marcas)]
    preco_marca = dados_marca.groupby('nome_marca')['valor_reais'].median().sort_values().reset_index()
    grafico_marca = px.bar(preco_marca, x='valor_reais', y='nome_marca', orientation='h',
                           title='Preço mediano por marca (até 10)',
                           labels={'nome_marca': 'Marca', 'valor_reais': 'Preço (R$)'})

    # Preço por combustível
    preco_combustivel = dados.groupby('nome_combustivel')['valor_reais'].median().sort_values().reset_index()
    grafico_combustivel = px.bar(preco_combustivel, x='valor_reais', y='nome_combustivel', orientation='h',
                                 title='Preço mediano por combustível',
                                 labels={'nome_combustivel': 'Combustível', 'valor_reais': 'Preço (R$)'})

    # Preço por idade e correlação
    usados = dados[(dados['zero_km'] == False) & (dados['idade_veiculo'] >= 0) & (dados['idade_veiculo'] <= 20)]
    preco_idade = usados.groupby('idade_veiculo')['valor_reais'].median().reset_index()
    correlacao = None
    if len(usados) > 1:
        correlacao = usados['idade_veiculo'].corr(usados['valor_reais'])
    if pd.notna(correlacao):
        resumo += ' | Correlação (usados): ' + f'{correlacao:.2f}'.replace('.', ',')
    else:
        resumo += ' | Correlação (usados): não disponível'
    grafico_idade = px.line(preco_idade, x='idade_veiculo', y='valor_reais', markers=True,
                           title='Preço mediano por idade (usados de 0 a 20 anos)',
                           labels={'idade_veiculo': 'Idade (anos)', 'valor_reais': 'Preço (R$)'})
    if len(usados) == 0:
        grafico_idade.update_layout(title='Nenhum usado de 0 a 20 anos no recorte')

    # Evolução dos preços
    preco_periodo = dados.groupby('data_referencia')['valor_reais'].median().reset_index()
    grafico_periodo = px.line(preco_periodo, x='data_referencia', y='valor_reais', markers=True,
                             title='Evolução do preço mediano',
                             labels={'data_referencia': 'Data de referência', 'valor_reais': 'Preço (R$)'})
    grafico_periodo.update_xaxes(tickvals=preco_periodo['data_referencia'], tickformat='%m/%Y', tickangle=-45)

    for grafico in [grafico_marca, grafico_combustivel, grafico_idade, grafico_periodo]:
        grafico.update_layout(template='plotly_white', height=360, separators=',.', title_font_size=15)
        grafico.update_traces(marker_color='#3976a8')

    return resumo, grafico_marca, grafico_combustivel, grafico_idade, grafico_periodo

if __name__ == '__main__':
    app.run(debug=False)
