import pandas as pd
import json

#Carga de archivo
with open ("DAILoc.geojson", "r", encoding="utf-8") as f:
    data = json.load(f)

#Conversion a Dataframe
df = pd.json_normalize(data["features"])

print(df.shape)
print(df.columns.tolist())
print(df.head(55))