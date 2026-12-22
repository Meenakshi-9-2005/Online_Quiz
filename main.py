from flask import Flask, render_template, request

app = Flask(__name__)

questions = [
    {
        "question": "1. Which language is used for AI?",
        "options": ["Python", "HTML", "CSS", "SQL"],
        "answer": "Python"
    },
    {
        "question": "2. Which is a cloud platform?",
        "options": ["Google Cloud", "MS Word", "Notepad", "Paint"],
        "answer": "Google Cloud"
    },
    {
        "question": "3. What does CPU stand for?",
        "options": [
            "Central Processing Unit",
            "Computer Personal Unit",
            "Central Program Utility",
            "Control Processing User"
        ],
        "answer": "Central Processing Unit"
    },
    {
        "question": "4. Which database is relational?",
        "options": ["MySQL", "HTML", "CSS", "Python"],
        "answer": "MySQL"
    },
    {
        "question": "5. What does HTML stand for?",
        "options": [
            "Hyper Text Markup Language",
            "High Text Machine Language",
            "Hyper Tool Markup Language",
            "Home Text Markup Language"
        ],
        "answer": "Hyper Text Markup Language"
    }
]


@app.route("/", methods=["GET", "POST"])
def quiz():

    score = None
    feedback = ""

    if request.method == "POST":

        score = 0

        for i, q in enumerate(questions):
            selected = request.form.get(str(i))

            if selected == q["answer"]:
                score += 1

        if score == 5:
            feedback = "Excellent Performance!"
        elif score >= 3:
            feedback = "Good Performance!"
        else:
            feedback = "Keep Practicing!"

    return render_template(
        "index.html",
        questions=questions,
        score=score,
        feedback=feedback
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)