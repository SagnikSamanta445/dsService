from flask import Flask 
from flask import request,jsonify
from service.messageService import MessageService

app = Flask(__name__)
app.config.from_pyfile('config.py')

messageService = MessageService()

@app.route('/v1/ds/message/', methods=['POST'])
def handle_message():
    message = request.json.get('message')
    result = messageService.process_message(message)

    if result is None:
        return jsonify({"error": "Not a bank SMS"}), 400

    return jsonify(result.model_dump())

@app.route('/',methods=['GET'])
def handle_get():
    return 'Hello World'

if __name__ == "__main__":
    app.run(host="localhost",port=8080, debug=True)
