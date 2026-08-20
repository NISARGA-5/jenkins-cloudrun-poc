from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Jenkins CI/CD PoC</h1>
    <p>Application deployed successfully to Cloud Run(v2).</p>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
