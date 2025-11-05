import shutil

class Messages:
    def __init__(self, message, emisor):
        self.message = message
        self.emisor = emisor
        
    """ posicionar a la derecha cuando es el bot y a la izquierda cuando es el usuario """
    def icon(self):
            return "🤖" if self.emisor == "bot" else ""
    def send_message(self):
        if self.emisor != "bot":
            
            print(f'{self.format_bubble(position="right")}')
        else:
            print(f"{self.icon()}:")
            print(f'{self.format_bubble(position="left")}')


    def format_bubble(self, position="left"):
        width = shutil.get_terminal_size().columns
        max_bubble_width = min(50, width - 10)

        # Dividir por saltos de línea primero
        lines = []
        for paragraph in self.message.split("\n"):
            line = ""
            for word in paragraph.split():
                if len(line) + len(word) + 1 <= max_bubble_width:
                    line += (word + " ")
                else:
                    lines.append(line.strip())
                    line = word + " "
            lines.append(line.strip())

        # Construir la burbuja
        bubble_width = max(len(l) for l in lines)
        bubble_lines = []
        top = "┌" + "─" * (bubble_width + 2) + "┐"
        bottom = "└" + "─" * (bubble_width + 2) + "┘"
        bubble_lines.append(top)
        for l in lines:
            bubble_lines.append(f"│ {l.ljust(bubble_width)} │")
        bubble_lines.append(bottom)

        bubble_text = "\n".join(bubble_lines)

        # Alinear según posición
        if position == "right":
            spaced_lines = [line.rjust(width) for line in bubble_text.split("\n")]
            return "\n".join(spaced_lines)
        else:
            return bubble_text

