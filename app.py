from flask import Flask, jsonify
import time

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Статическая страница (должна кэшироваться)</h1>"

@app.route('/api/time')
def dynamic_time():
    # Имитируем медленную обработку на сервере (1 секунда)
    time.sleep(1) 
    return jsonify({
        "current_time": "2023-12-09T12:00:00",
        "data": "Это динамический ответ с задержкой"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
