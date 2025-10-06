import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt
from geobr import read_state

# Carregar estados do Brasil
estados = read_state()

# Dados de ocorrência
data = {
    "Estado": ["Acre (AC)", "Alagoas (AL)", "Amapá (AP)", "Amazonas (AM)", "Bahia (BA)", "Ceará (CE)",
               "Distrito Federal (DF)", "Espírito Santo (ES)", "Goiás (GO)", "Maranhão (MA)", "Mato Grosso (MT)",
               "Mato Grosso do Sul (MS)", "Minas Gerais (MG)", "Pará (PA)", "Paraíba (PB)", "Paraná (PR)",
               "Pernambuco (PE)", "Piauí (PI)", "Rio de Janeiro (RJ)", "Rio Grande do Norte (RN)",
               "Rio Grande do Sul (RS)", "Rondônia (RO)", "Roraima (RR)", "Santa Catarina (SC)",
               "São Paulo (SP)", "Sergipe (SE)", "Tocantins (TO)"],
    "Ocorrências": [0, 0, 0, 0, 2, 0, 1, 1, 0, 0, 0, 0, 61, 0, 0, 0, 0, 0, 9, 0, 0, 0, 0, 1, 5, 0, 0],
    "UF": ["AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", "MT", "MS", "MG", "PA", "PB", "PR", "PE", "PI", "RJ",
           "RN", "RS", "RO", "RR", "SC", "SP", "SE", "TO"]
}

# Total de questionários
total_questionarios = 80
df = pd.DataFrame(data)
df["Porcentagem"] = (df["Ocorrências"] / total_questionarios) * 100

# Mesclar dados com geometria
estados_dados = estados.merge(df, left_on="abbrev_state", right_on="UF", how="left")

# Remover geometria do DF para evitar sobreposição
estados_dados = estados_dados[estados_dados["abbrev_state"] != "DF"]

# Dimensões ajustadas (em polegadas) para o PowerPoint
largura_cm = 14.95
altura_cm = 12.63
largura_in = largura_cm / 2.54
altura_in = altura_cm / 2.54

# Criar figura com dimensões especificadas e DPI alto
fig, ax = plt.subplots(1, 1, figsize=(largura_in, altura_in), dpi=300)

# Plotar mapa com preenchimento proporcional
estados_dados.plot(
    column="Porcentagem",
    ax=ax,
    cmap="Blues",
    edgecolor='black',
    linewidth=0.4,
    missing_kwds={"color": "lightgrey"}
)

# Adicionar texto para cada estado (exceto DF, que será tratado manualmente)
for idx, row in estados_dados.iterrows():
    if pd.notna(row["Porcentagem"]) and row["Porcentagem"] > 0:
        point = row["geometry"].representative_point()
        ax.text(point.x, point.y, f"{row['Porcentagem']:.1f}%", fontsize=5.5, ha='center', va='center', color='black')

# Adicionar texto manual para o DF (evitando o quadrado)
df_porcentagem_df = df[df["UF"] == "DF"]["Porcentagem"].values[0]
ax.text(-47.9, -15.8, f"{df_porcentagem_df:.1f}%", fontsize=5.5, ha='center', va='center', color='black')

# Layout final
plt.title("Distribuição Percentual das Ocorrências por Estado", fontsize=8)
plt.axis("off")
plt.tight_layout()

# Salvar imagem ajustada
plt.savefig("mapa_ocorrencias_ajustado.png", dpi=300)
plt.show()
