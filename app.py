from flask import Flask,render_template,request
from google import genai
from dotenv import load_dotenv
load_dotenv()
import os

app=Flask(__name__)
client=genai.Client(api_key=os.getenv("api"))

@app.route("/",methods=['GET','POST'])
def index():
    quotes = []
    if request.method == 'POST':
        topic=request.form['topic']
        prompt=f"Generate a quote about {topic}"
        response=client.models.generate_content(
            model = "models/gemini-2.5-flash",
            contents=prompt
        )
        # converts text into list
        quotes = response.text.strip().split("\n")
    return render_template("index.html",quotes=quotes)


if __name__=="__main__":
    app.run(debug=True)