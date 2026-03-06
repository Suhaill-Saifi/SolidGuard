from flask import Flask, render_template, request, make_response
from werkzeug.utils import secure_filename
from fixes import get_code_fix
from weasyprint import HTML
import os
import subprocess
import json

app = Flask(__name__)

# ✅ Basic test PDF generation
def generate_test_pdf():
    test_vulns = [{
        "check": "reentrancy-eth",
        "impact": "High",
        "confidence": "Medium",
        "description": "Reentrancy in VulnerableBank.withdraw()",
        "filename": "test2.sol",
        "lines": [11, 20],
        "recommendation": "Use reentrancy guards or checks-effects-interactions pattern.",
    }]
    test_filename = "test_file"

    try:
        html = render_template("pdf_template.html", vulns=test_vulns, filename=test_filename)
        pdf_bytes = HTML(string=html).write_pdf()
        with open("test_report.pdf", "wb") as f:
            f.write(pdf_bytes)
        print("✅ PDF generated and saved as 'test_report.pdf'.")
    except Exception as e:
        print(f"❌ PDF generation failed: {e}")

# 🧪 Web route to test PDF download
@app.route('/test_pdf')
def test_pdf():
    generate_test_pdf()
    return "✅ Test PDF generated. Check your project directory."

if __name__ == '__main__':
    app.run(debug=True)















<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Smart Contract Vulnerability Detection</title>
    <link
      href="https://fonts.googleapis.com/css2?family=Underdog&display=swap"
      rel="stylesheet"
    />
    <link
      href="{{ url_for('static', filename='css/index-style.css') }}"
      rel="stylesheet"
    />
    <link
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css"
      rel="stylesheet"
    />
    <link
      href="{{ url_for('static', filename='css/style.css') }}"
      rel="stylesheet"
    />
  </head>
  <body>
    <h1 class="heading">Smart Contract Vulnerability Detection</h1>
    <div class="container">
      <h1 class="mt-5">Upload Solidity Contract</h1>
      <form action="/upload" method="post" enctype="multipart/form-data">
        <div class="mb-3">
          <label for="file" class="form-label">Select .sol file</label>
          <input
            type="file"
            class="form-control"
            id="file"
            name="file"
            required
          />
        </div>

        <button type="submit" class="btn btn-primary">Analyze</button>
      </form>
    </div>
    <script src="{{ url_for('static', filename='js/script.js') }}"></script>
  </body>
</html>
