from flask import Flask, render_template, request, jsonify

app = Flask(name)

@app.route("/") def home(): return render_template("index.html")

@app.route("/chat", methods=["POST"]) def chat(): data = request.get_json() question = data.get("question", "")

if not question.strip():
    return jsonify({"answer": "Please enter a question."})

return jsonify({
    "answer": "Your question is: " + question +
    ". AI integration will be added soon!"
})


if name == "main": app.run(debug=True)
