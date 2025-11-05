from views.Products.ProductsView import render_products_view
from models.Products.Products import get_all_products as model_get_all_products

def get_all_products():
    products = model_get_all_products()  # llamamos al modelo
    return render_products_view(products)
