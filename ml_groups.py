from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

# College FAQ Database
faq = {

    "admission": {
        "keywords": ["admission", "admissions", "join college", "apply", "application"],
        "answer": """Welcome to our college!

Our admission process includes:

1. Check the eligibility criteria.
2. Obtain the application form.
3. Submit the required documents.
4. Complete the admission procedure.

For admission dates and further details, please contact the admission office."""
    },

    "placement": {
        "keywords": ["placement", "placements", "job", "jobs", "career", "recruitment", "campus interview"],
        "answer": """Our college provides placement support to students.

Placement facilities include:

- Aptitude training
- Technical skill development
- Communication skills training
- Interview preparation
- Campus recruitment opportunities

For more information, contact the placement department."""
    },

    "timing": {
        "keywords": ["timing", "timings", "college hours", "working hours", "college time"],
        "answer": """College Working Hours:

Monday to Friday
9:00 AM to 4:00 PM

Students should follow the regular academic schedule.

For schedule changes, check the college notice board."""
    },

    "fees": {
        "keywords": ["fee", "fees", "fee structure", "tuition", "payment", "college cost"],
        "answer": """College Fee Information

The fee structure depends on the course and admission category.

The main fee categories may include:

- Tuition fees
- Examination fees
- Laboratory fees
- Other academic charges

For exact fee details and payment information, please contact the college accounts department."""
    },

    "library": {
        "keywords": ["library", "books", "reading room", "study materials"],
        "answer": """Library Facilities

Our college library provides learning resources for students.

Facilities include:

- Textbooks
- Reference books
- Journals
- Newspapers
- Study materials
- Reading space

Library Working Hours: 9:00 AM to 5:00 PM."""
    },

    "courses": {
        "keywords": ["course", "courses", "program", "programs", "degree", "department", "study"],
        "answer": """Our college offers undergraduate and postgraduate programmes.

Students can contact the admission department to know more about:

- Available courses
- Course duration
- Eligibility criteria
- Admission requirements
- Academic curriculum

Please contact the college office for the complete course list."""
    },

    "exam": {
        "keywords": ["exam", "exams", "examination", "examinations", "timetable", "hall ticket", "results"],
        "answer": """Examination Information

The examination department provides information about:

- Examination schedules
- Timetables
- Hall tickets
- Results
- Examination notifications

Please check the official college notice board for the latest updates."""
    },

    "holiday": {
        "keywords": ["holiday", "holidays", "vacation", "leave"],
        "answer": """College holidays are announced through official notifications.

Students can check the college notice board for:

- Public holidays
- Festival holidays
- Semester holidays
- Special announcements

Please follow official college notifications."""
    },

    "hostel": {
        "keywords": ["hostel", "accommodation", "rooms", "hostel facilities"],
        "answer": """Hostel Facilities

Students can contact the college hostel office for information about:

- Hostel room availability
- Accommodation facilities
- Hostel fees
- Food facilities
- Hostel rules and regulations

Please contact the hostel administration for further details."""
    },

    "transport": {
        "keywords": ["transport", "bus", "college bus", "bus routes", "bus facility"],
        "answer": """College Transport Facilities

Students can contact the transport department for information about:

- College bus routes
- Pickup and drop locations
- Bus timings
- Transport fees
- Available transport facilities

Please contact the transport department for further details."""
    }
}


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Chatbot Response
@app.route("/ask", methods=["POST"])
def ask():

    data = request.get_json(silent=True) or {}

    question = data.get("question", "")

    if not isinstance(question, str):
        return jsonify({"answer": "Please enter a valid question."})

    question = question.lower().strip()

    if not question:
        return jsonify({
            "answer": "Please enter a question so I can help you!"
        })

    # Remove punctuation
    question = re.sub(r"[^\w\s]", " ", question)
    question = " ".join(question.split())

    # Greeting Responses
    greetings = [
        "hi", "hello", "hey",
        "good morning", "good afternoon",
        "good evening"
    ]

    if question in greetings:
        return jsonify({
            "answer": """Hello! Welcome to College FAQ Assistant.

I'm here to help you with college-related information.

You can ask me about:
- Admissions
- Placements
- Courses
- Fees
- Library
- Examinations
- Hostel
- Transport

How can I help you today?"""
        })

    # Thank You Response
    if question in ["thank you", "thanks", "thankyou"]:
        return jsonify({
            "answer": "You're welcome! I'm happy to help you. Feel free to ask another college-related question."
        })

    # Goodbye Response
    if question in ["bye", "goodbye", "see you"]:
        return jsonify({
            "answer": "Goodbye! Thank you for using College FAQ Assistant. Have a great day!"
        })

    # Search FAQ Keywords
    for category, details in faq.items():

        for keyword in details["keywords"]:

            if re.search(
                r"\b" + re.escape(keyword) + r"\b",
                question
            ):
                return jsonify({
                    "answer": details["answer"]
                })

    # Default Response
    return jsonify({
        "answer": """Sorry, I couldn't understand your question.

You can ask me about:

1. Admission details
2. Placement facilities
3. College timings
4. Fee structure
5. Courses
6. Library facilities
7. Examination details
8. Hostel facilities
9. Transport facilities

Please try asking another question!"""
    })


# Run Flask Application
if __name__ == "__main__":
    app.run(debug=True)