from flask import Flask, request, render_template_string, send_file
import requests

app = Flask(__name__)

@app.route('/greet')
def greet_user():
    # DANGEROUS: Reflected Cross-Site Scripting (XSS)
    # Untrusted user input is directly rendered into the HTML response
    user_name = request.args.get('name', 'Guest')
    template = f"<h1>Hello, {user_name}!</h1>"
    return render_template_string(template)

@app.route('/fetch_url')
def fetch_url():
    # DANGEROUS: Server-Side Request Forgery (SSRF)
    # The server fetches a URL provided by the user without validation
    target_url = request.args.get('url')
    if target_url:
        response = requests.get(target_url)
        return response.text
    return "Please provide a 'url' parameter."

@app.route('/download')
def download_file():
    # DANGEROUS: Path Traversal
    # Allows a user to access arbitrary files on the system
    filename = request.args.get('file')
    if filename:
        return send_file(f"/var/www/uploads/{filename}")
    return "Please provide a 'file' parameter."

if __name__ == '__main__':
    # DANGEROUS: Running Flask in debug mode on all interfaces
    app.run(host='0.0.0.0', port=5000, debug=True)
