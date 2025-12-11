import os
import pandas as pd
import teradatasql  # Conexão com Teradata
# ---------------------------------------------------------
# CONEXÃO COM TERADATA
# ---------------------------------------------------------
con = teradatasql.connect(
    host="seuhost",
    user="seuusuario",
    password="senha",
    logmech="LDAP",
    encryptdata="true",
    tmode="ANSI"
)
# ---------------------------------------------------------
# BUSCA DADOS
# ---------------------------------------------------------
query = """
SELECT *
FROM DL_DBAP.LISTAGEM_SIGPBF_SITUACAO_CADASTRAL
WHERE SITUACAO_CADASTRAL_CAD NOT IN ('ATUALIZADO', 'NÃO_CADASTRADO')
"""
df = pd.read_sql(query, con)
# ---------------------------------------------------------
# FILTRAGEM (EXCLUI 10/2025)
# ---------------------------------------------------------
df = df[df['MES_ANO_REFERENCIA'] != '10/2025']
# ---------------------------------------------------------
# DEFINIÇÃO FIXA DO SUFIXO DOS ARQUIVOS
# ---------------------------------------------------------
sufixo = "NOV2025"
ano_full = "2025"
# ---------------------------------------------------------
# CRIAÇÃO DE SUBPASTAS ANO/MÊS
# ---------------------------------------------------------
base_path = r"C:\muni"
path_mes = os.path.join(base_path, ano_full, sufixo)
path_municipios = os.path.join(path_mes, "municipios")
path_uf = os.path.join(path_mes, "uf")

os.makedirs(path_municipios, exist_ok=True)
os.makedirs(path_uf, exist_ok=True)

# ---------------------------------------------------------
# EXPORTAÇÃO POR MUNICÍPIO
# ---------------------------------------------------------
for _, row in df[['NO_SG_UF', 'NO_MUNICIPIO', 'CO_IBGE7']].drop_duplicates().iterrows():
    uf = row['NO_SG_UF']
    muni = row['NO_MUNICIPIO']
    ibge7 = str(row['CO_IBGE7'])

    df_m = df[df['CO_IBGE7'] == ibge7]

    # Remove apenas os espaços do nome do município
    nome_limpo = muni.upper().replace(" ", "")

    nome_arquivo = f"{uf}_{nome_limpo}_{ibge7}_SITUACAO_CADASTRAL_BPC_{sufixo}.csv"

    df_m.to_csv(
        os.path.join(path_municipios, nome_arquivo),
        index=False,
        sep=";",
        encoding="utf-8-sig"
    )

# ---------------------------------------------------------
# EXPORTAÇÃO POR UF
# ---------------------------------------------------------
ufs = df['NO_SG_UF'].unique()

for uf in ufs:
    df_uf = df[df['NO_SG_UF'] == uf]
    cod_ibge_uf = str(df_uf['CO_IBGE7'].astype(str).str[:2].iloc[0])
    nome_arquivo_uf = f"{uf}_{cod_ibge_uf}_SITUACAO_CADASTRAL_BPC_{sufixo}.csv"

    df_uf.to_csv(
        os.path.join(path_uf, nome_arquivo_uf),
        index=False,
        sep=";",
        encoding="utf-8-sig"
    )

print(f"Arquivos gerados com sucesso em {path_mes}!")
