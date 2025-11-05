from flask import Flask, request, jsonify
from controllers.Chat.ChatControllers import handle_message
from routes.routesChat import routesChat
app = Flask(__name__)
app.register_blueprint(routesChat, url_prefix='/chat')
@app.route('/chat/message', methods=['POST'])
def chat_message()