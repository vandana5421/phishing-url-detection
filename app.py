from flask import Flask, render_template,request,redirect,url_for
from detector import analyze_url
from database import create_database, save_history, get_history, get_statistics,delete_history

app = Flask(__name__)

# Create database when application starts
create_database()


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    url = ""

    if request.method == "POST":

        url = request.form.get("url", "").strip()

        if url:
            result = analyze_url(url)

            # Save analysis in database
            save_history(
                url,
                result["score"],
                result["result"],
                result["warnings"]
            )

    return render_template(
        "index.html",
        result=result,
        url=url
    )


# History page
@app.route("/history")
def history():

    records = get_history()

    return render_template(
        "history.html",
        records=records
    )
@app.route("/dashboard")
def dashboard():

    stats = get_statistics()

    return render_template(
        "dashboard.html",
        stats=stats
    )

@app.route("/delete-history", methods=["POST"])
def clear_history():

    delete_history()

    return redirect(url_for("history"))

if __name__ == "__main__":
    app.run(debug=True)