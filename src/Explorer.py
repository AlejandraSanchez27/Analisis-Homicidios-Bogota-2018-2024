import pandas as pd
import json

#Carga de archivo
with open ("./Data/DAILoc.geojson", "r", encoding="utf-8") as f:
    data = json.load(f)

#Conversion a Dataframe
df = pd.json_normalize(data["features"])
# Homicidios por año por localidad
homicidios = df[[
    "properties.CMNOMLOCAL",
    "properties.CMH18CONT",
    "properties.CMH19CONT",
    "properties.CMH20CONT",
    "properties.CMH21CONT",
    "properties.CMH22CONT",
    "properties.CMH23CONT",
    "properties.CMH24CONT",
]].copy()

# Renombrar para que sea legible
homicidios.columns = ["localidad", 2018, 2019, 2020, 2021, 2022, 2023, 2024]

homicidios["total_periodo"] = homicidios[
    [2018, 2019, 2020, 2021, 2022, 2023, 2024]
].sum(axis=1)

print(
    homicidios.sort_values(
        "total_periodo",
        ascending=False
    )
)