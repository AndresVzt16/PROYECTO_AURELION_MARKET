from controllers.Products.ProductController import get_all_products
from views.Menu.Menu import render_main_menu

def handle_message(message: str):
    msg = message.lower().strip()

    if msg in ["hola", "menu"]:
        return render_main_menu()

    if "productos" in msg:
        return get_all_products()

    return "🤖 No entendí bien. Puedes decir 'ver productos' o 'buscar zapatillas'."
