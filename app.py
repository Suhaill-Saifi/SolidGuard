from flask import Flask, render_template, request, redirect
from werkzeug.utils import secure_filename
from collections import Counter
from fixes import get_code_fix
from flask import make_response, render_template
# from weasyprint import HTML
import os
import subprocess
import json

app = Flask(__name__)

# 📌 Predefined vulnerability metadata
vulnerability_suggestions = {
    "calls-loop": {
        "severity": "medium",
        "recommendation": "Avoid making external calls inside loops. Use pull-over-push pattern instead.",
        "reference": "https://swcregistry.io/docs/SWC-113"
    },
    "solc-version": {
        "severity": "info",
        "recommendation": "Use a fixed, stable compiler version for consistency and security.",
        "reference": "https://docs.soliditylang.org/en/latest/layout-of-source-files.html#version-pragma"
    },
    "reentrancy-unlimited-gas": {
        "severity": "high",
        "recommendation": "Use reentrancy guards or pull patterns to prevent reentrancy issues.",
        "reference": "https://swcregistry.io/docs/SWC-107"
    },
    "reentrancy-eth": {
        "severity": "high",
        "recommendation": "Avoid modifying state after external calls. Use checks-effects-interactions pattern or reentrancy guard.",
        "reference": "https://swcregistry.io/docs/SWC-107"
    },
    "uninitialized-state-variable": {
        "severity": "high",
        "recommendation": "Ensure state variables are initialized properly in the constructor.",
        "reference": "https://swcregistry.io/docs/SWC-144"
    },
    "unrestricted-write": {
        "severity": "high",
        "recommendation": "Only allow authorized accounts to modify critical state variables.",
        "reference": "https://swcregistry.io/docs/SWC-129"
    },
    "integer-overflow": {
        "severity": "high",
        "recommendation": "Use SafeMath library to prevent overflow and underflow in arithmetic operations.",
        "reference": "https://swcregistry.io/docs/SWC-136"
    },
    "missing-events": {
        "severity": "low",
        "recommendation": "Emit events when important state changes occur to allow external listeners to track changes.",
        "reference": "https://swcregistry.io/docs/SWC-119"
    },
    "block-timestamp-manipulation": {
        "severity": "medium",
        "recommendation": "Avoid relying on block timestamps for critical operations. Use block number instead.",
        "reference": "https://swcregistry.io/docs/SWC-137"
    },
    "access-control": {
        "severity": "high",
        "recommendation": "Ensure access control is properly implemented for sensitive functions, especially for functions that can change critical contract state.",
        "reference": "https://swcregistry.io/docs/SWC-135"
    },
    "denial-of-service": {
        "severity": "high",
        "recommendation": "Implement safeguards against denial-of-service (DOS) attacks, like gas limit exhaustion or blocking critical functions.",
        "reference": "https://swcregistry.io/docs/SWC-136"
    },
    # New vulnerabilities added for your case
    "low-level-calls": {
        "severity": "low",
        "recommendation": "Avoid using low-level calls like `call()`, prefer using `transfer()` or `send()` when sending ether, and ensure proper error handling.",
        "reference": "https://swcregistry.io/docs/SWC-126"
    },
    "external-function": {
        "severity": "info",
        "recommendation": "Ensure functions are declared external where appropriate to save gas, and ensure they are only called externally.",
        "reference": "https://swcregistry.io/docs/SWC-134"
    }
}



# 📁 Upload config
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'sol'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ✅ File extension check
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# 🧠 Slither analysis
def analyze_contract(file_path):
    try:
        output_json_path = file_path.replace('.sol', '_slither_output.json')
        result = subprocess.run(
            ['slither', file_path, '--json', output_json_path],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        if os.path.exists(output_json_path):
            with open(output_json_path, 'r') as f:
                return json.load(f)

        return {
            "output": result.stdout,
            "errors": result.stderr
        }

    except Exception as e:
        return {'error': str(e)}

# 🧾 Extract code snippet by line
def extract_code_snippet(file_path, start_line, end_line, context=3):
    try:
        with open(file_path, 'r') as f:
            lines = f.readlines()
            start = max(start_line - context - 1, 0)
            end = min(end_line + context, len(lines))
            snippet = ''.join(lines[start:end])
            return {
                "snippet": snippet,
                "start_line": start + 1
            }
    except Exception as e:
        return {"snippet": f"Error extracting snippet: {e}", "start_line": 0}
@app.route('/get_fix', methods=['POST'])
def get_fix():
    data = request.get_json()
    snippet = data.get("snippet", "")
    vuln_type = data.get("vuln_type", "")
    fix = get_code_fix(snippet, vuln_type)
    return {"fix": fix}

@app.route('/download_pdf', methods=['POST'])
def download_pdf():
    # Ensure that we are receiving the correct data in the request
    vulns_data = request.json.get('vulns', [])
    filename = request.json.get('filename', 'unknown')

    # Render the content of the report
    rendered = render_template('pdf_template.html', vulns=vulns_data, filename=filename)

    # Convert rendered HTML to PDF using WeasyPrint
    pdf = HTML(string=rendered).write_pdf()

    # Check if PDF was generated successfully
    if not pdf:
        return "Error generating PDF", 500

    # Send the PDF file as response
    response = make_response(pdf)
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = f'attachment; filename="{filename}_report.pdf"'

    # Disable caching to ensure fresh download
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'

    return response
# 🏠 Home page
@app.route('/')
def index():
    return render_template('index.html')

# 📤 Upload and analysis route
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return redirect(request.url)

    file = request.files['file']
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)

        analysis_result = analyze_contract(file_path)
        vulns = []

        # Count vulnerabilities by severity
        severity_counter = {
            "high": 0,
            "medium": 0,
            "low": 0,
            "info": 0
        }

        # Count each vulnerability and categorize by severity
        for detector in analysis_result.get("results", {}).get("detectors", []):
            check = detector.get("check", "unknown")
            check_key = check.lower()

            suggestion = vulnerability_suggestions.get(check_key, {
                "severity": "info",
                "recommendation": "No suggestion available.",
                "reference": None
            })

            snippet = ""
            start_line = 0
            source_mapping = detector.get("source_mapping")
            if source_mapping:
                start = source_mapping.get("lines", [1])[0]
                end = source_mapping.get("lines", [1])[-1]
                code = extract_code_snippet(file_path, start, end)
                snippet = code["snippet"]
                start_line = code["start_line"]

            vulns.append({
                "check": check,
                "impact": detector.get("impact", "Unknown"),
                "confidence": detector.get("confidence", "Unknown"),
                "description": detector.get("description", "").strip(),
                "severity": suggestion["severity"],
                "recommendation": suggestion["recommendation"],
                "reference": suggestion["reference"],
                "filename": detector.get("source_mapping", {}).get("filename_relative") or filename,
                "lines": source_mapping.get("lines", []) if source_mapping else [],
                "code_snippet": snippet,
                "code_start_line": start_line
            })

            # Increment severity counter
            severity = suggestion["severity"].lower()
            if severity in severity_counter:
                severity_counter[severity] += 1

        return render_template(
            'result.html',
            result=analysis_result,
            filename=filename,
            vulns=vulns,
            severity_counter=severity_counter,
            vuln=vulns[0] if vulns else None
        )

    return redirect(request.url)


# 🔁 Start Flask app
if __name__ == '__main__':
    app.run(debug=True)
