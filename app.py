from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Jenkins CI/CD Demo Reloaded</title>
        </head>
        <body style="font-family: Arial; text-align: center; padding: 80px;">
            <h1>My First Jenkins CI/CD Pipeline</h1>
            <h2>Application Version 3.0</h2>
            <p>Successfully deployed on AWS EC2 using Jenkins!</p>
        </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}, 200
