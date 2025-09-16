from flask import Flask, request, render_template_string
from transformers import pipeline

# Force Transformers to use PyTorch
summarizer = pipeline("summarization", model="facebook/bart-large-cnn", framework="pt")

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Text Summarizer</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #6dd5ed, #2193b0);
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: flex-start;
            min-height: 100vh;
        }
        .container {
            width: 85%;
            max-width: 850px;
            background: #ffffff;
            margin-top: 60px;
            padding: 35px;
            border-radius: 16px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.2);
            animation: fadeIn 1s ease-in-out;
        }
        h2 {
            text-align: center;
            color: #2193b0;
            margin-bottom: 25px;
            font-size: 26px;
        }
        textarea {
            width: 100%;
            height: 220px;
            margin-bottom: 20px;
            padding: 15px;
            border-radius: 10px;
            border: 2px solid #2193b0;
            font-size: 15px;
            resize: vertical;
            outline: none;
            transition: all 0.3s ease;
        }
        textarea:focus {
            border-color: #6dd5ed;
            box-shadow: 0 0 8px rgba(33,147,176,0.6);
        }
        button {
            display: block;
            width: 100%;
            padding: 14px;
            font-size: 17px;
            font-weight: bold;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            background: linear-gradient(90deg, #2193b0, #6dd5ed);
            color: white;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        button:hover {
            transform: scale(1.03);
            box-shadow: 0 6px 18px rgba(0,0,0,0.2);
        }
        .result {
            margin-top: 25px;
            padding: 20px;
            border-radius: 12px;
            background: #f0faff;
            border-left: 8px solid #2193b0;
            font-size: 16px;
            line-height: 1.7;
            color: #333;
            animation: slideIn 0.8s ease-in-out;
        }
        .result h3 {
            margin-top: 0;
            color: #2193b0;
        }
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        @keyframes slideIn {
            from { opacity: 0; transform: translateX(-20px); }
            to { opacity: 1; transform: translateX(0); }
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>✨ AI Text Summarization Tool ✨</h2>
        <form method="post">
            <textarea name="text" placeholder="Paste or type your text here..."></textarea><br>
            <button type="submit">Summarize 🚀</button>
        </form>
        {% if summary %}
        <div class="result">
            <h3>📌 Summary:</h3>
            <p>{{ summary }}</p>
        </div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    summary = ""
    if request.method == "POST":
        text = request.form["text"]
        if text.strip():
            result = summarizer(text, max_length=120, min_length=30, do_sample=False)
            summary = result[0]['summary_text']
    return render_template_string(HTML_TEMPLATE, summary=summary)

if __name__ == "__main__":
    app.run(debug=True)
