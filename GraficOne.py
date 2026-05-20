import pandas as pd
import json
import matplotlib.pyplot as plt

with open("DAILoc.geojson", "r", encoding="utf-8") as f:
    data = json.load(f)

df = pd.json_normalize(data["features"])

homicidios = df[[
    "properties.CMNOMLOCAL",
    "properties.CMH18CONT", "properties.CMH19CONT",
    "properties.CMH20CONT", "properties.CMH21CONT",
    "properties.CMH22CONT", "properties.CMH23CONT",
    "properties.CMH24CONT",
]].copy()

homicidios.columns = ["localidad", 2018, 2019, 2020, 2021, 2022, 2023, 2024]

# Excluir "Sin Localización"
homicidios = homicidios[homicidios["localidad"] != "Sin Localización"]

# Top 5 localidades con más homicidios en 2024
top5 = homicidios.sort_values(2024, ascending=False).head(5)

# --- Gráfica ---
años = [2018, 2019, 2020, 2021, 2022, 2023, 2024]

plt.figure(figsize=(10, 5))

for _, fila in top5.iterrows():
    plt.plot(años, fila[años], marker="o", label=fila["localidad"])

plt.title("Homicidios en Bogotá — Top 5 localidades (2018–2024)")
plt.xlabel("Año")
plt.ylabel("Número de homicidios")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("homicidios_top5.png")
plt.show()

print("Gráfica guardada como homicidios_top5.png")