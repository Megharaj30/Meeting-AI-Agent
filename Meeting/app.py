from flask import Flask, request, jsonify, render_template_string
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  
# 🔴 Replace with your correct production webhook ID
N8N_WEBHOOK = "https://megharaj.app.n8n.cloud/webhook/a34fc1c3-5c59-4fb4-9584-360d24995d12"

# ==============================
#  FRONTEND (HTML SERVED HERE)
# ==============================

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Meeting Intelligence Agent</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, sans-serif;
            background: linear-gradient(135deg, #0f172a, #1e293b);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }

        .card {
            width: 90%;
            max-width: 700px;
            background: #ffffff;
            padding: 35px;
            border-radius: 14px;
            box-shadow: 0 20px 50px rgba(0,0,0,0.25);
        }

        h2 {
            margin: 0;
            font-size: 26px;
        }

        p {
            color: #64748b;
            margin-top: 6px;
        }

        textarea {
            width: 100%;
            height: 160px;
            margin-top: 20px;
            padding: 15px;
            border-radius: 10px;
            border: 1px solid #e2e8f0;
            font-size: 14px;
            resize: none;
        }

        textarea:focus {
            outline: none;
            border-color: #3b82f6;
        }

        button {
            width: 100%;
            padding: 14px;
            margin-top: 20px;
            border-radius: 10px;
            border: none;
            font-size: 16px;
            font-weight: 600;
            color: white;
            background: linear-gradient(90deg, #2563eb, #4f46e5);
            cursor: pointer;
            transition: 0.3s ease;
        }

        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 25px rgba(37,99,235,0.4);
        }

        button:disabled {
            opacity: 0.6;
            cursor: not-allowed;
        }

        .status {
            margin-top: 18px;
            padding: 12px;
            border-radius: 8px;
            display: none;
            font-weight: 500;
        }

        .success {
            background: #dcfce7;
            color: #166534;
        }

        .error {
            background: #fee2e2;
            color: #991b1b;
        }

        .spinner {
            border: 3px solid #f3f3f3;
            border-top: 3px solid #2563eb;
            border-radius: 50%;
            width: 18px;
            height: 18px;
            animation: spin 1s linear infinite;
            display: inline-block;
            margin-left: 8px;
        }

        @keyframes spin {
            100% { transform: rotate(360deg); }
        }
    </style>
</head>
<body>

<div class="card">
    <h2>🧠 Meeting Intelligence Agent</h2>
    <p>Extract tasks & notify owners automatically</p>

    <textarea id="meetingText" placeholder="Paste your meeting transcript here..."></textarea>

    <button id="analyzeBtn" onclick="analyze()">
        Analyze & Execute Workflow
    </button>

    <div id="status" class="status"></div>
</div>

<script>
async function analyze() {
    const text = document.getElementById("meetingText").value.trim();
    const button = document.getElementById("analyzeBtn");
    const statusBox = document.getElementById("status");

    if (!text) {
        statusBox.className = "status error";
        statusBox.innerText = "Please paste meeting notes first.";
        statusBox.style.display = "block";
        return;
    }

    button.disabled = true;
    button.innerHTML = "Processing <span class='spinner'></span>";
    statusBox.style.display = "none";

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ meeting_text: text })
        });

        if (!response.ok) {
            throw new Error("Server error: " + response.status);
        }

        statusBox.className = "status success";
        statusBox.innerText = "✅ Workflow executed successfully. Emails sent.";
        statusBox.style.display = "block";

    } catch (err) {
        statusBox.className = "status error";
        statusBox.innerText = "❌ Error executing workflow: " + err.message;
        statusBox.style.display = "block";
    }

    button.disabled = false;
    button.innerHTML = "Analyze & Execute Workflow";
}
</script>

</body>
</html>
"""
@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        data = request.json

        response = requests.post(
            N8N_WEBHOOK,
            json=data,
            headers={"Content-Type": "application/json"},
            timeout=30
        )

        return jsonify(response.json()), response.status_code

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)