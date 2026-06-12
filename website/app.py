from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>БАЧИШ ПАПО ЦЕ БУЛО ЛЕГКО!!! (ПАПА ЮРІЙ ПРОХНЕНКО)</h1><p>Це мій перший сайт на Python.</p>"

while True:
    if __name__ == "__main__":
        app.run(debug=True)