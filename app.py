
from flask import Flask, request
from detector import analyze_url
from html import escape
from database import init_db, save_scan, get_history
from ml_predictor import predict_url

app = Flask(__name__)
init_db()


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    ml_result = None
    entered_url = ""

    if request.method == "POST":
        entered_url = request.form.get("url", "").strip()
        result = analyze_url(entered_url)
        if result["valid"]:
         ml_result = predict_url(entered_url)
        
        if result["valid"]:
            save_scan(
                entered_url,
                result["risk_score"],
                result["risk_level"]
            )


    safe_url = escape(entered_url, quote=True)

    result_html = ""

    if result:
        score = result["risk_score"]
        level = result["risk_level"]

        if level == "High":
            color = "#ff4d6d"
        elif level == "Medium":
            color = "#ffb703"
        elif level == "Low":
            color = "#00d68f"
        else:
            color = "#aab4c8"

        findings_html = ""

        for finding in result["findings"]:
            findings_html += f"""
            <div class="finding">
                <span class="dot"></span>
                <span>{escape(finding)}</span>
            </div>
            """

        result_html = f"""
        <div class="result-card">
            <div class="section-label">ANALYSIS RESULTS</div>

            <div class="score-box">
                <div class="score-number" style="color:{color}">
                    {score}<span>/100</span>
                </div>
                <div class="risk-badge"
                     style="color:{color};border-color:{color}">
                    {escape(level.upper())} RISK
                </div>
            </div>

            <div class="progress">
                <div class="progress-fill"
                     style="width:{score}%;background:{color}">
                </div>
            </div>

            <h3>Security Indicators</h3>
            {findings_html}
        </div>
    """
    ml_html = ""

    if ml_result:
        ml_prediction = ml_result["prediction"]
        ml_confidence = ml_result["confidence"]

        ml_color = (
            "#ff4d6d"
            if ml_prediction == "Phishing"
            else "#00d68f"
        )

        ml_html = f"""
        <div class="result-card">
            <div class="section-label">MACHINE LEARNING RESULTS</div>
            <h3 style="color:{ml_color}">{escape(ml_prediction)}</h3>
            <p>Model Confidence: <strong>{ml_confidence:.2f}%</strong></p>
            <p style="color:#8997b2;font-size:13px">
                Model confidence is not a guarantee that a website is safe.
            </p>
        </div>
        """

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>PhishGuard | URL Security Scanner</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">

        <style>
            * {{
                box-sizing: border-box;
            }}

            body {{
                margin: 0;
                background: #080d18;
                color: #e8eefc;
                font-family: "Segoe UI", Arial, sans-serif;
            }}

            .navbar {{
                padding: 20px 8%;
                border-bottom: 1px solid #1b263b;
                display: flex;
                align-items: center;
                gap: 12px;
            }}

            .logo {{
                font-size: 22px;
                font-weight: bold;
                color: #42d9ff;
            }}

            .logo-icon {{
                background: #102c43;
                padding: 9px;
                border-radius: 8px;
            }}

            .main {{
                max-width: 850px;
                margin: 65px auto;
                padding: 20px;
            }}

            .tag {{
                color: #42d9ff;
                letter-spacing: 3px;
                font-size: 12px;
                font-weight: bold;
                text-align: center;
            }}

            h1 {{
                text-align: center;
                font-size: 42px;
                margin: 18px 0;
            }}

            .subtitle {{
                color: #8997b2;
                text-align: center;
                line-height: 1.7;
                margin-bottom: 40px;
            }}

            .scan-card, .result-card {{
                background: #111a2b;
                border: 1px solid #243149;
                border-radius: 16px;
                padding: 28px;
                margin-top: 25px;
            }}

            label {{
                display: block;
                margin-bottom: 14px;
                color: #c5d2e8;
                font-size: 14px;
            }}

            .url-input {{
                width: 100%;
                padding: 16px;
                background: #080d18;
                border: 1px solid #2a3953;
                border-radius: 9px;
                color: white;
                font-size: 15px;
                outline: none;
            }}

            .url-input:focus {{
                border-color: #42d9ff;
            }}

            button {{
                width: 100%;
                margin-top: 18px;
                padding: 15px;
                border: none;
                border-radius: 9px;
                background: #087ea4;
                color: white;
                font-size: 16px;
                font-weight: bold;
                cursor: pointer;
                transition: 0.2s;
            }}

            button:hover {{
                background: #109ec9;
            }}

            .section-label {{
                color: #42d9ff;
                font-size: 12px;
                letter-spacing: 2px;
                font-weight: bold;
            }}

            .score-box {{
                text-align: center;
                padding: 28px 0;
            }}

            .score-number {{
                font-size: 65px;
                font-weight: bold;
            }}

            .score-number span {{
                font-size: 20px;
                color: #71809b;
            }}

            .risk-badge {{
                display: inline-block;
                margin-top: 10px;
                border: 1px solid;
                padding: 7px 15px;
                border-radius: 30px;
                font-size: 12px;
                font-weight: bold;
            }}

            .progress {{
                height: 8px;
                background: #253149;
                border-radius: 10px;
                overflow: hidden;
                margin-bottom: 30px;
            }}

            .progress-fill {{
                height: 100%;
                border-radius: 10px;
            }}

            h3 {{
                font-size: 17px;
                margin-bottom: 20px;
            }}

            .finding {{
                display: flex;
                align-items: flex-start;
                gap: 12px;
                background: #0b1322;
                border: 1px solid #202c42;
                padding: 14px;
                border-radius: 8px;
                margin: 10px 0;
                color: #b8c6df;
                font-size: 14px;
                line-height: 1.5;
            }}

            .dot {{
                width: 7px;
                height: 7px;
                background: #42d9ff;
                border-radius: 50%;
                margin-top: 6px;
                flex-shrink: 0;
            }}

            footer {{
                text-align: center;
                color: #66748e;
                font-size: 12px;
                margin-top: 40px;
                line-height: 1.8;
            }}

            @media(max-width:600px) {{
                h1 {{font-size: 30px;}}
                .main {{margin: 30px auto;}}
                .scan-card, .result-card {{padding: 20px;}}
            }}
        </style>
    </head>

    <body>

        <div class="navbar">
            <span class="logo-icon">🛡️</span>
            <span class="logo">PhishGuard</span>
        </div>

        <div class="main">

            <div class="tag">CYBERSECURITY TOOL</div>

            <h1>Phishing URL Detector</h1>

            <p class="subtitle">
                Analyze website URLs and identify suspicious security indicators
                using a lightweight Python detection engine.
            </p>

            <div class="scan-card">
                 <form method="POST">
                    <label>Enter website URL</label>

                    <input
                        class="url-input"
                        type="text"
                        name="url"
                        placeholder="https://example.com"
                        value="{safe_url}"
                        required
                    >

                    <button type="submit">
                        🔍 Analyze URL
                    </button>
                </form>
            </div>

            {result_html}
            {ml_html}

            <footer>
                PhishGuard | Student Cybersecurity Project<br>
                Educational prototype — Risk score is heuristic, not proof of safety.
            </footer>

        </div>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
