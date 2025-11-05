from models.Messages import Messages
class User:
    def __init__(self, name):
        self.name = name
        self.icon = "🙂"
        self.emisor = "user"
        
    def send_message(self, message):
        messages = Messages(message, self.emisor)
        messages.send_message()
        return message