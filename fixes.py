import requests

CODEEX_API_KEY = "95455cafc12c659dd2d58cc463e4d9d01c0b42e7"

def get_code_fix(snippet, vuln_type):
    try:
        response = requests.post("https://api.codeex.dev/v1/fix", json={
            "code": snippet,
            "vulnerability": vuln_type
        }, headers={
            "Authorization": f"Bearer {CODEEX_API_KEY}"
        })
        if response.status_code == 200:
            return response.json().get("fix", "No fix suggestion available.")
        return "Error from CodeEx API."
    except Exception as e:
        return f"Error: {e}"
