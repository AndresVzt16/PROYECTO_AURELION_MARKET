# controllers/Chat.py

from controllers.Products import show_all_products, search_product, show_products_by_category
from views.Menu import render_main_menu

def handle_message(message: str):
    msg = message.lower().strip()

    if msg in ["hola", "menu"]:
        return render_main_menu()

    elif "productos" in msg:
        return show_all_products()

    elif "buscar" in msg:
        name = msg.replace("buscar", "").strip()
        return search_product(name)

    elif "categoria" in msg:
        category = msg.replace("categoria", "").strip()
        return show_products_by_category(category)

    return "🤖 No entendí bien. Puedes decir 'ver productos' o 'buscar zapatillas'."
