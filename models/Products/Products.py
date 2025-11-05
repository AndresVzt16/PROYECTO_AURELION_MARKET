from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)

products = pd.read_excel("db/productos.xlsx")

@app.route("/products")
def get_all_products():
    # Convertimos a lista de diccionarios y forzamos tipos nativos
    data = products.to_dict(orient='records')
    
    # Convertimos numpy types a Python nativos
    for d in data:
        for k, v in d.items():
            if pd.isna(v):
                d[k] = None
            elif isinstance(v, (pd.Timestamp, pd.Timedelta)):
                d[k] = str(v)
            elif hasattr(v, 'item'):  # numpy types
                d[k] = v.item()
    
    return jsonify(data)
