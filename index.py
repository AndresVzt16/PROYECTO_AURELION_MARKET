from Entregable.models.Bot.Bot import Bot
from Entregable.models.Users.User import User

def main():
    bot = Bot("")
    user = User("")

    bot.welcome_message()

    # Leer README
    bot.read_readme()

    # Obtener secciones
    bot.getSections()

    # Mostrar las secciones como menú
    bot.send_sections_menu()
    
    while True:
        user_input = input("> ")  # Entrada del usuario

        if user_input.lower() in ["salir", "exit", "quit"]:
            print("Saliendo del chat. ¡Hasta luego!")
            break

        user.send_message(user_input)
        bot_response = bot.get_response(user_input)
        print(bot_response)  # Mostrar la respuesta del bot

        # Preguntar si desea continuar
        bot_continue = bot.sendContinueQuestion()
        if bot_continue.lower() in ["no", "n"]:
            print("¡Gracias por usar el bot! ¡Hasta luego!")
            break
        bot.send_sections_menu()

if __name__ == "__main__":
    main()
