from flask import Flask, render_template, request
from openai import OpenAI
from dotenv import load_dotenv
import os

# Carrega variáveis do .env
load_dotenv()

app = Flask(__name__)

# Cliente OpenAI
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

@app.route("/", methods=["GET", "POST"])
def index():

    resposta = ""

    if request.method == "POST":

        pergunta = request.form["pergunta"]

        completion = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "user",
                    "content": pergunta
                }
            ]
        )

        resposta = completion.choices[0].message.content

    return render_template(
        "index.html",
        resposta=resposta
    )

if __name__ == "__main__":
    app.run(debug=True)