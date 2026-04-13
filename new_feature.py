import pandas as pd

# Leitura
df = pd.read_csv("condominio_atualizado_com_novas_features.csv")

# Limpeza básica
df = df.dropna()

# Criação da variável inadimplente
df['inadimplente'] = ((df['PAGOU'] == False) | (df['DIAS_ATRASO'] > 0)).astype(int)

# Criação da variável peso da renda
df['peso_condominio_renda'] = df['VALOR_COTA'] / df['RENDA_APROXIMADA'].replace(0, None)

# Exportação
df.to_csv("condominios_tratado.csv", index=False)

print("Pipeline executado com sucesso!")
print("Novo arquivo gerado: condominios_tratado.csv")