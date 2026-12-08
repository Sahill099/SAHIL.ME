"""Sahil Arora - Portfolio (Flask app)

Run:
    pip install -r requirements.txt
    python app.py
Then open http://127.0.0.1:5000
"""
from flask import Flask, render_template, jsonify

app = Flask(__name__)

PROFILE = {
    "name": "Sahil Arora",
    "education": "Bachelor of Computer Applications (BCA)",
    "goal": "Cloud computing and DevOps engineer",
    "skills": {
        "cloud": ["AWS EC2", "S3", "IAM", "VPC"],
        "containers": ["Docker", "Kubernetes"],
        "automation": ["Terraform", "Jenkins", "Ansible", "GitHub Actions"],
        "foundations": ["Linux", "Bash", "Python", "Git", "Networking"],
    },
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/profile")
def profile():
    return jsonify(PROFILE)


@app.route("/health")
def health():
    # Handy for load balancers and Kubernetes probes
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
