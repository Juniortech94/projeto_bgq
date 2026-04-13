import pandas as pd

# Caminho do arquivo
arquivo = "condominio_atualizado_com_novas_features.csv"

# Leitura do CSV
df = pd.read_csv(arquivo)

print("="*50)
print("📊 INFORMAÇÕES GERAIS DO DATASET")
print("="*50)

# Quantidade de linhas e colunas
print(f"Quantidade de linhas: {df.shape[0]}")
print(f"Quantidade de colunas: {df.shape[1]}")

print("\n" + "="*50)
print("📌 NOMES DAS COLUNAS")
print("="*50)

print(df.columns.tolist())

print("\n" + "="*50)
print("📌 TIPOS DE DADOS")
print("="*50)

print(df.dtypes)

print("\n" + "="*50)
print("📌 VALORES NULOS POR COLUNA")
print("="*50)

print(df.isnull().sum())

print("\n" + "="*50)
print("📌 ESTATÍSTICAS DESCRITIVAS")
print("="*50)

print(df.describe())

print("\n" + "="*50)
print("📌 PRIMEIRAS 5 LINHAS")
print("="*50)

print(df.head())

print("\n" + "="*50)
print("📌 VALORES ÚNICOS (COLUNAS CATEGÓRICAS)")
print("="*50)

for col in df.select_dtypes(include='object').columns:
    print(f"\nColuna: {col}")
    print(df[col].unique()[:10])  # mostra até 10 valores únicos