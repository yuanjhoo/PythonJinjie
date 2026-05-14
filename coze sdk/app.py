import random
from datetime import datetime
from flask_cors import CORS

from flask import Flask, request, jsonify, send_from_directory
from cozepy import Coze, TokenAuth, COZE_CN_BASE_URL, Message, ChatStatus
import os

COZE_API_TOKEN="pat_LhPJ4L4TzEbVOqmRVwG03Fx8TY9DSlrUXktd95m9uKvnm5l5eycn1u8nf8gvme3s"
BOT_ID = "7637362025349251110" #成语接龙
USER_ID = "2417168492011209" #OWNER
WORKSPACE_ID = "7380930982020415539"
COMMON_IDIOMS = ["三心二意","春江潮水","雪月风花"]

app = Flask(__name__)
CORS(app)

class IdiomGame:
    def __init__(self):
        self.api_token = COZE_API_TOKEN
        self.bot_id = BOT_ID
        self.user_id = USER_ID
        self.workspace_id = WORKSPACE_ID
        self.current_idiom = self.get_random_idoiom()
        self.game_history = []

        self.coze = Coze(
            auth = TokenAuth(self.api_token),
            base_url = COZE_CN_BASE_URL
        )

    def get_random_idoiom(self):
        return random.choice(COMMON_IDIOMS)

    def add_history(self,user_idiom,ai_response):
        record = {
            "user": user_idiom,
            "ai": ai_response,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.game_history.insert(0,record)
        if len(self.game_history) > 20:
            self.game_history = self.game_history[:20]

    def get_sdk_response(self,user_input):
        try:
            message = [
                Message(
                    role="user",
                    content=f"成语接龙游戏，上一个成语是：{self.current_idiom}，请接下一个成语",
                    content_type="text",
                    type="question"
                ),
                Message(
                    role="user",
                    content=user_input,
                    content_type="text",
                    type="question"
                )
            ]
            chat = self.coze.chat.create(
                bot_id = self.bot_id,
                user_id = self.user_id,
                additional_messages = message,
                auto_save_history = True
            )

            while chat.status == ChatStatus.IN_PROGRESS:
                chat = self.coze.chat.retrieve(
                    conversation_id=chat.conversation_id,
                    chat_id=chat.id
                )

            if chat.status == ChatStatus.COMPLETED:
                messages = self.coze.chat.messages.list(
                    conversation_id=chat.conversation_id,
                    chat_id=chat.id
                )
            sdk_response = None
            for msg in messages:
                if hasattr(msg, "role") and msg.role == "assistant":
                    sdk_response = msg.content.strip()
                    sdk_response = "".join(filter(lambda x: '\u4e00'<= x <= '\u9fff', sdk_response))
                    break

            if sdk_response and len(sdk_response) == 4:
                self.add_history(user_input,sdk_response)
                self.current_idiom = sdk_response
                return {
                    "success":True,
                    "sdk_response": sdk_response,
                    "current_idiom":self.current_idiom,
                    "history": self.game_history
                }

        except Exception as e:
            return {"error": str(e)}

game = IdiomGame()

@app.route('/')
def index():
    html_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '成语接龙游戏前端界面.html')
    return send_from_directory(os.path.dirname(html_path), os.path.basename(html_path))

@app.route('/init', methods=['GET'])
def init_game():
    return jsonify({
        "success": True,
        "current_idiom": game.current_idiom,
        "history": game.game_history
    })

@app.route('/play',methods=['POST'])
def play_game():
    data = request.get_json()
    user_input = data.get("idiom").strip()
    if len(user_input) != 4:
        return jsonify({"error":"请输入4个字符的成语"})

    result = game.get_sdk_response(user_input)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True,port=5000)


