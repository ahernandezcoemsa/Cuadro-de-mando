import json
import matplotlib.pyplot as plt
import pandas as pd
import requests

# Opción A: leer directamente desde tu Apps Script (doGet) si es accesible
APPS_SCRIPT_URL = "https://script.google.com/a/macros/coemsa.com/s/AKfycbwSLgXpfFtsyF-g7EcwyVS9SDL-PWutRtqK3I-30qEdjUWu2sn7zJOFerBQ9AhLrU0IQQ/exec"
resp = requests.get(APPS_SCRIPT_URL, timeout=30)
payload = resp.json()

D = payload["data"]
rows = [
    {
        "Mes": r[0],
        "CentroCosto": D["cc"][r[1]],
        "Departamento": D["dp"][r[2]],
        "Mayor": D["my"][r[3]],
        "Cuenta": D["ac"][r[4]],
        "Monto": r[5],
    }
    for r in D["rows"]
]
df = pd.DataFrame(rows)

# Filtrar por ejemplo 'Ingresos' y agrupar por mes
df_ing = (
    df[df["Mayor"] == "Ingresos"]
    .groupby("Mes", as_index=False)["Monto"]
    .sum()
    .sort_values("Mes")
)

df_ing["variacion_pct"] = df_ing["Monto"].pct_change() * 100
promedio = df_ing["Monto"].mean()
total = df_ing["Monto"].sum()

print(f"Total Ingresos: {total:,.2f} | Promedio mensual: {promedio:,.2f}")
print(df_ing.to_string(index=False))

plt.figure(figsize=(8, 4.5))
plt.plot(df_ing["Mes"], df_ing["Monto"], marker="o", linewidth=2, label="Ingresos")
plt.axhline(promedio, linestyle="--", color="gray", label=f"Promedio ({promedio:,.1f})")
plt.title("Ingresos mensuales desde Google Sheets")
plt.xlabel("Mes")
plt.ylabel("Pesos ($)")
plt.legend()
plt.grid(True, linestyle=":", alpha=0.6)
plt.tight_layout()
plt.savefig("grafica_ingresos.png", dpi=150)