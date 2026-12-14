from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>College FAQ Helper</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: Arial, sans-serif;
        }

        body {
            background: #f4f7fc;
            color: #1e293b;
        }

        header {
            background: #172554;
            color: white;
            padding: 25px 8%;
            display: flex;
            justify-content: center;
            align-items: center;
            position: relative;
        }

        header h2 {
            font-size: 27px;
            text-align: center;
        }

        nav {
            position: absolute;
            right: 8%;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin-left: 20px;
            font-size: 16px;
        }

        nav a:hover {
            color: #93c5fd;
        }

        .hero {
            background: linear-gradient(120deg, #1d4ed8, #6366f1);
            color: white;
            text-align: center;
            padding: 85px 20px;
        }

        .hero h1 {
            font-size: 40px;
            margin-bottom: 18px;
        }

        .hero p {
            font-size: 18px;
            margin-bottom: 28px;
        }

        .search-box {
            width: 90%;
            max-width: 600px;
            padding: 17px;
            border: none;
            border-radius: 9px;
            font-size: 16px;
            outline: none;
        }

        .container {
            max-width: 1150px;
            margin: auto;
            padding: 55px 20px;
        }

        .container h2 {
            text-align: center;
            margin-bottom: 35px;
            color: #172554;
            font-size: 28px;
        }

        .faq-list {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 25px;
        }

        .card {
            background: white;
            padding: 28px;
            border-radius: 13px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.07);
            border: 1px solid #e2e8f0;
            transition: 0.3s;
        }

        .card:hover {
            transform: translateY(-5px);
            box-shadow: 0 8px 20px rgba(0,0,0,0.12);
        }

        .card h3 {
            color: #2563eb;
            margin-bottom: 15px;
            font-size: 20px;
        }

        .card p {
            line-height: 1.7;
            color: #64748b;
            font-size: 16px;
        }

        #noResult {
            display: none;
            text-align: center;
            padding: 25px;
            color: #64748b;
        }

        .contact {
            background: #dbeafe;
            text-align: center;
            padding: 45px 20px;
        }

        .contact h2 {
            color: #172554;
            margin-bottom: 15px;
        }

        .contact p {
            color: #475569;
        }

        footer {
            background: #172554;
            color: white;
            text-align: center;
            padding: 22px;
        }

        @media(max-width: 850px) {
            .faq-list {
                grid-template-columns: repeat(2, 1fr);
            }

            header {
                flex-direction: column;
                gap: 18px;
            }

            nav {
                position: static;
            }
        }

        @media(max-width: 550px) {
            .faq-list {
                grid-template-columns: 1fr;
            }

            .hero h1 {
                font-size: 28px;
            }

            header h2 {
                font-size: 23px;
            }

            nav a {
                margin: 8px;
            }
        }
    </style>
</head>

<body>

    <header>
        <h2>🎓 College FAQ Helper</h2>

        <nav>
            <a href="#home">Home</a>
            <a href="#faq">FAQs</a>
            <a href="#contact">Contact</a>
        </nav>
    </header>

    <section class="hero" id="home">

        <h1>Welcome to College FAQ Helper</h1>

        <p>Your simple guide to college-related information.</p>

        <input
            type="text"
            id="search"
            class="search-box"
            placeholder="🔍 Search your question here..."
            oninput="searchFAQ()"
        >

    </section>

    <section class="container" id="faq">

        <h2>Frequently Asked Questions</h2>

        <div class="faq-list">

            <div class="card">
                <h3>📚 Library Timing</h3>
                <p>Library timing: 9:00 AM to 5:00 PM.</p>
            </div>

            <div class="card">
                <h3>🚌 Bus Facilities</h3>
                <p>College bus facilities are available on selected routes.</p>
            </div>

            <div class="card">
                <h3>💻 Computer Lab</h3>
                <p>Computer labs are available for practical sessions.</p>
            </div>

            <div class="card">
                <h3>📝 Examination</h3>
                <p>Examination schedules are announced by the college.</p>
            </div>

            <div class="card">
                <h3>🎓 Admission</h3>
                <p>Contact the admission office for admission details.</p>
            </div>

            <div class="card">
                <h3>🏫 College Timing</h3>
                <p>Refer to the official college timetable for class timings.</p>
            </div>

        </div>

        <p id="noResult">No matching questions found.</p>

    </section>

    <section class="contact" id="contact">

        <h2>Need More Help?</h2>

        <p>Contact your college office for more information.</p>

    </section>

    <footer>
        <p>© 2026 College FAQ Helper | Student Support Portal</p>
    </footer>

    <script>

        function searchFAQ() {

            let input = document.getElementById("search")
                .value.toLowerCase();

            let cards = document.querySelectorAll(".card");

            let found = 0;

            cards.forEach(function(card) {

                let content = card.innerText.toLowerCase();

                if (content.includes(input)) {
                    card.style.display = "block";
                    found++;
                } else {
                    card.style.display = "none";
                }

            });

            document.getElementById("noResult").style.display =
                found === 0 ? "block" : "none";

        }

    </script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )