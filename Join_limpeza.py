import pandas as pd

# --- BLOCO 1: CARREGAMENTO ---
print("Carregando arquivos...")
# Usando latin1 pois os dados da PRF geralmente vêm com acentuação nesse formato
df_oc = pd.read_csv('datatran2025.csv', sep=';', encoding='latin1')
df_ps = pd.read_csv('acidentes2025.csv', sep=';', encoding='latin1')
df_ca = pd.read_csv('acidentes2025_todas_causas_tipos.csv', sep=';', encoding='latin1')

# --- BLOCO 2: CRUZAMENTO (JOIN) ---
print("Cruzando tabelas...")
df_merged = pd.merge(df_oc, df_ps, on='id', how='inner')
df_final = pd.merge(df_merged, df_ca, on='id', how='inner')

# Seleção de colunas para evitar o lixo de duplicatas (_x, _y)
colunas_interesse = [
    'id', 'data_inversa', 'dia_semana', 'horario', 'uf', 'br', 'km', 
    'municipio', 'causa_acidente', 'tipo_acidente', 'classificacao_acidente', 
    'fase_dia', 'condicao_metereologica', 'tipo_veiculo_y', 'marca_y', 'idade_y', 'sexo_y'
]
df_clean = df_final[colunas_interesse].copy()

# Renomeando para nomes amigáveis
df_clean = df_clean.rename(columns={
    'tipo_veiculo_y': 'tipo_veiculo', 
    'marca_y': 'marca', 
    'idade_y': 'idade', 
    'sexo_y': 'sexo'
})

# --- BLOCO 3: LIMPEZA E PADRONIZAÇÃO (FOCO NO LOOKER) ---
print("Iniciando limpeza fina e padronização...")

# 1. Removendo duplicatas absolutas
df_clean = df_clean.drop_duplicates()

# 2. TRATAMENTO DE DATA (Ajuste crucial para o Looker reconhecer automaticamente)
print("Formatando datas...")
df_clean['data_inversa'] = pd.to_datetime(df_clean['data_inversa'], dayfirst=True, errors='coerce')
df_clean['data_inversa'] = df_clean['data_inversa'].dt.strftime('%Y-%m-%d')

# 3. Padronização de strings (Removendo espaços e colocando em caixa alta)
colunas_texto = ['municipio', 'uf', 'causa_acidente', 'tipo_veiculo', 'marca']
for col in colunas_texto:
    df_clean[col] = df_clean[col].astype(str).str.upper().str.strip()

# 4. Tratamento de Valores Nulos e Tipagem
df_clean['idade'] = pd.to_numeric(df_clean['idade'], errors='coerce')
df_clean['idade'] = df_clean['idade'].fillna(df_clean['idade'].median())
df_clean['sexo'] = df_clean['sexo'].fillna('NÃO INFORMADO')

# 5. Filtro de sanidade
df_clean = df_clean[(df_clean['idade'] >= 0) & (df_clean['idade'] <= 100)]

# --- BLOCO 4: FEATURE ENGINEERING ---
print("Criando colunas para o Dashboard...")

# Coluna 1: Final de Semana
df_clean['dia_semana_low'] = df_clean['dia_semana'].str.lower()
df_clean['is_fds'] = df_clean['dia_semana_low'].isin(['sábado', 'domingo']).astype(int)
df_clean = df_clean.drop(columns=['dia_semana_low'])

# Coluna 2: Nível de Severidade
mapeamento_severidade = {
    'SEM VÍTIMAS': 1,
    'COM VÍTIMAS FERIDAS': 2,
    'COM VÍTIMAS FATAIS': 3
}
df_clean['nivel_severidade'] = df_clean['classificacao_acidente'].str.upper().map(mapeamento_severidade).fillna(1)

# --- BLOCO 5: SALVAMENTO E AMOSTRAGEM ---
print("Finalizando arquivos...")

# Salvando a base full (Backup, caso queira revisar ou usar para análises offline)

# Criando a amostra otimizada para o Looker (300.000 linhas costumam ficar abaixo de 100MB)
df_looker = df_clean.sample(n=300000, random_state=42)

# Salvando a versão para o Looker
df_looker.to_csv('projeto_final_pronto_looker.csv', index=False, encoding='utf-8')

# Feedback final
print("-" * 30)
print("PROCESSO CONCLUÍDO COM SUCESSO!")
print("Arquivo pronto para o Looker: projeto_final_pronto_looker.csv")
print("-" * 30)