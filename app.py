from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


@app.route("/")
def landing():
    """Public marketing homepage."""
    return render_template("pages/landing.html")


@app.route("/app")
def index():
    """Logged-in home / overview screen."""
    return render_template("pages/index.html")


@app.route("/dashboard")
def dashboard():
    """Dataset analysis dashboard."""
    return render_template("pages/dashboard.html")


@app.route("/upload", methods=["GET", "POST"])
def upload():
    """Dataset upload screen."""
    if request.method == "POST":
        dataset = request.files.get("dataset")
        if not dataset or not dataset.filename.strip():
            return render_template(
                "pages/upload.html",
                upload_error="Choose a dataset before starting analysis.",
            ), 400

        # Backend integration point: save the dataset and queue it for cleaning/analysis.
        return redirect(url_for("dashboard"))
    return render_template("pages/upload.html")


@app.route("/reports")
def reports():
    """Reports overview screen."""
    return render_template("pages/reports.html")


@app.route("/assistant")
def assistant():
    """Natural language assistant screen."""
    return render_template("pages/assistant.html")


@app.route("/settings")
def settings():
    """Workspace settings screen."""
    return render_template("pages/settings.html")


@app.route("/documentation")
def documentation():
    """Product documentation screen."""
    return render_template("pages/documentation.html")


@app.route("/privacy")
def privacy():
    """Privacy information."""
    return render_template("pages/legal.html", legal_page="privacy")


@app.route("/terms")
def terms():
    """Terms information."""
    return render_template("pages/legal.html", legal_page="terms")


if __name__ == "__main__":
    app.run(debug=True)
