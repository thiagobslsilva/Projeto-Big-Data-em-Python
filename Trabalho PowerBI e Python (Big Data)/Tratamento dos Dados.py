import pandas as pd
import math
 
# LÊ ARQUIVO EXCEL
df = pd.read_excel('PIB dos Municípios - base de dados 2010-2023.xlsx')
 
# EXCLUI COLUNAS DESNECESSÁRIAS
df = df.drop(columns=['Código da Grande Região', 'Código da Unidade da Federação', 'Sigla da Unidade da Federação', 'Código do Município', 'Região Metropolitana', 'Código da Mesorregião', 'Nome da Mesorregião', 'Código da Microrregião',
                      'Nome da Microrregião', 'Código da Região Geográfica Imediata', 'Nome da Região Geográfica Imediata', 'Município da Região Geográfica Imediata', 'Código da Região Geográfica Intermediária',
                      'Nome da Região Geográfica Intermediária', 'Município da Região Geográfica Intermediária', 'Código Concentração Urbana', 'Nome Concentração Urbana', 'Tipo Concentração Urbana',
                      'Código Arranjo Populacional', 'Nome Arranjo Populacional', 'Hierarquia Urbana', 'Hierarquia Urbana (principais categorias)', 'Código da Região Rural', 'Nome da Região Rural',
                      'Região rural (segundo classificação do núcleo)', 'Amazônia Legal', 'Semiárido', 'Cidade-Região de São Paulo', 'Atividade com maior valor adicionado bruto',
                      'Atividade com segundo maior valor adicionado bruto', 'Atividade com terceiro maior valor adicionado bruto'])
 
# RENOMEIA COLUNAS QUE SERÃO UTILIZADAS
df = df.rename(columns={
    'Nome da Grande Região':    'Região',
    'Nome da Unidade da Federação':     'Estado',
    'Nome do Município':    'Município',
    'Produto Interno Bruto, \na preços correntes\n(R$ 1.000)':  'PIB_Total',
    'Produto Interno Bruto per capita, \na preços correntes\n(R$ 1,00)':    'PIB_Percapita',
    'Valor adicionado bruto da Agropecuária, \na preços correntes\n(R$ 1.000)':     'Valor da Agropecuária',
    'Valor adicionado bruto da Indústria,\na preços correntes\n(R$ 1.000)':     'Valor da Indústria',
    'Valor adicionado bruto dos Serviços,\na preços correntes \n- exceto Administração, defesa, educação e saúde públicas e seguridade social\n(R$ 1.000)':     'Valor dos Serviços Privados',
    'Valor adicionado bruto da Administração, defesa, educação e saúde públicas e seguridade social, \na preços correntes\n(R$ 1.000)':     'Valor dos Serviços Públicos',
    'Valor adicionado bruto total, \na preços correntes\n(R$ 1.000)':   'Valor bruto total',
    'Impostos, líquidos de subsídios, sobre produtos, \na preços correntes\n(R$ 1.000)':    'Impostos'})
 

# ALTERA VALOR ORIGINAL DE COLUNAS PARA DEMONSTRAÇÃO DE VALOR REAL
df['Valor da Agropecuária'] = df['Valor da Agropecuária'] * 1000
df['Valor da Indústria'] = df['Valor da Indústria'] * 1000
df['Valor dos Serviços Privados'] = df['Valor dos Serviços Privados'] * 1000
df['Valor dos Serviços Públicos'] = df['Valor dos Serviços Públicos'] * 1000
df['Valor bruto total'] = df['Valor bruto total'] * 1000
df['Impostos'] = df['Impostos'] * 1000
df['PIB_Total'] = df['PIB_Total'] * 1000

# FORMATAÇÃO DA TABELA
df = df.dropna()
df = df.drop_duplicates()
df = df.reset_index(drop=True)

# ARREDONDA OS VALORES DA TABELA
df['PIB_Percapita'] = df['PIB_Percapita'].round(2)
df['PIB_Total'] = df['PIB_Total'].round(2)
df['Valor da Agropecuária'] = df['Valor da Agropecuária'].round(2)
df['Valor da Indústria'] = df['Valor da Indústria'].round(2)
df['Valor dos Serviços Privados'] = df['Valor dos Serviços Privados'].round(2)
df['Valor dos Serviços Públicos'] = df['Valor dos Serviços Públicos'].round(2)
df['Valor bruto total'] = df['Valor bruto total'].round(2)
df['Impostos'] = df['Impostos'].round(2)
 
# MARCA DADOS ORIGINAIS COMO NÃO SIMULADOS
df['Simulado'] = 'Não'
 
# SIMULAÇÃO DO PIB DE 2022 PARA SÃO PAULO
colunas_numericas = [
    'Valor da Agropecuária', 'Valor da Indústria', 'Valor dos Serviços Privados',
    'Valor dos Serviços Públicos', 'Valor bruto total', 'Impostos', 'PIB_Total', 'PIB_Percapita'
]
 
# CALCULA TAXA MÉDIA DE CRESCIMENTO HISTÓRICA DE SP (DO PRIMEIRO AO ÚLTIMO ANO)
sp_anual = df[df['Estado'] == 'São Paulo'].groupby('Ano')['PIB_Total'].sum().reset_index()
sp_anual['Taxa_Crescimento'] = sp_anual['PIB_Total'].pct_change()
taxa_media_sp = sp_anual['Taxa_Crescimento'].mean()
 
# REPLICA OS MUNICÍPIOS DE SP DO ÚLTIMO ANO E APLICA A TAXA MÉDIA
ultimo_ano = df['Ano'].max()
sp_simulado = df[(df['Estado'] == 'São Paulo') & (df['Ano'] == ultimo_ano)].copy()
sp_simulado['Ano'] = ultimo_ano + 1
for col in colunas_numericas:
    sp_simulado[col] = (sp_simulado[col] * (1 + taxa_media_sp)).apply(lambda x: round(x, 2))
sp_simulado['Simulado'] = 'Sim'
 
# CONCATENA OS DADOS SIMULADOS AO DATAFRAME ORIGINAL
df = pd.concat([df, sp_simulado], ignore_index=True)
 
# CRIA/EDITA A TABELA TRATADA
df.to_excel('PIB_Tratado_PowerBI.xlsx', index=False)