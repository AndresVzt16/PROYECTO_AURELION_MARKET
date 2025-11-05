# TITLE
    Tienda Aurelion es un minimarket dedicado a la venta de una amplia gama de productos, principalmente artículos de limpieza y alimentos de primera necesidad.
    El sistema desarrollado permite registrar ventas, gestionar el inventario y almacenar información básica de los clientes, contribuyendo a una administración más eficiente y organizada del negocio.

# Problema
    La documentación técnica del sistema aún no ha sido elaborada, por lo que no se dispone de descripciones detalladas sobre la arquitectura, el diseño, los procesos implementados ni las especificaciones técnicas del proyecto.

# Solucion
    Proponer el desarrollo de un chatbot que facilite el acceso estructurado a los recursos y servicios ofrecidos por el minimarket, permitiendo a los usuarios obtener información de manera clara y eficiente.



# Caracteristicas
    1. Fuente: archivos csv: clientes, productos, 
    2. Definicion
    3. Estructura
    4. Tipos 
    5. Escala

# Pasos
    1. Ejecutar programa
    2. Mostrar mensaje de bienvenida
    3. Mostrar menú de opciones
    4. Ingresar una opción
    5. Mostrar la información relacionada a la opción elegida 
    6. Mostrar opción de seguir consultando o salir
    7. Mostrar menú de opciones o mensaje de despedida, según opción seleccionada

# Diagrama de flujo
    Para ver nuestro flujo ingresa al siguiente enlace: 
    1. Ingresa a la siguiente URL de FIGMA:(Link)[https://www.figma.com/board/jKD8fuNsruCBHHw4MVu94S/Sin-t%C3%ADtulo?node-id=0-1&t=c5kfrMF97oxmZ4Ih-1]



# Pseudocodigo
    INICIO

        CREAR bot ← nuevo objeto Bot("")
        CREAR user ← nuevo objeto User("")

        LLAMAR bot.welcome_message()

        LLAMAR bot.read_readme()
        LLAMAR bot.getSections()
        LLAMAR bot.send_sections_menu()

        MIENTRAS VERDADERO HACER
            ESCRIBIR "> "
            LEER user_input

            SI user_input = "salir" O user_input = "exit" O user_input = "quit" ENTONCES
                ESCRIBIR "Saliendo del chat. ¡Hasta luego!"
                SALIR DEL BUCLE
            FIN SI

            LLAMAR user.send_message(user_input)
            bot_response ← bot.get_response(user_input)
            ESCRIBIR bot_response

            bot_continue ← bot.sendContinueQuestion()

            SI bot_continue = "no" O bot_continue = "n" ENTONCES
                ESCRIBIR "¡Gracias por usar el bot! ¡Hasta luego!"
                SALIR DEL BUCLE
            FIN SI

            LLAMAR bot.send_sections_menu()
        FIN MIENTRAS

    FIN


# Ejecucion del programa
    1. Iniciar el programa a traves del archivo (index.js)
    2. Al momento que se inicia el programa se inicia el Prompt, el cual mostrara las opciones disponibles.
    3. Seleccionar una opcion disponible.
    4. Para Finalizar el Chat escriba "Salir".
    