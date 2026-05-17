from pathlib import Path

from flask import Flask, Response, flash, redirect, render_template, request, send_from_directory, url_for
from werkzeug.utils import secure_filename

from skills import JOB_ROLES
from utils import (
    all_role_names,
    analyze_resume,
    extract_text_from_pdf,
    interview_as_text,
    load_report,
    report_as_text,
    roadmap_as_text,
    save_report,
    text_to_simple_pdf,
)


BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
REPORT_DIR = BASE_DIR / "data" / "reports"
ALLOWED_EXTENSIONS = {"pdf"}


app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-secret-key-for-production"
app.config["UPLOAD_FOLDER"] = UPLOAD_DIR
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024

UPLOAD_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def home():
    return render_template("index.html", roles=JOB_ROLES.keys())


@app.route("/upload")
def upload_page():
    return render_template("upload.html", roles=JOB_ROLES.keys(), role_suggestions=all_role_names())


@app.route("/analyze", methods=["POST"])
def analyze():
    custom_role = (request.form.get("custom_role") or "").strip()
    selected_role = custom_role or request.form.get("job_role", "Data Scientist")
    resume = request.files.get("resume")

    if not resume or resume.filename == "":
        flash("Please upload a PDF resume.")
        return redirect(url_for("upload_page"))

    if not allowed_file(resume.filename):
        flash("Only PDF files are supported.")
        return redirect(url_for("upload_page"))

    safe_name = secure_filename(resume.filename)
    role_slug = secure_filename(selected_role.replace(" ", "_")) or "custom_role"
    unique_name = f"{Path(safe_name).stem}_{role_slug}.pdf"
    saved_path = UPLOAD_DIR / unique_name
    resume.save(saved_path)

    text = extract_text_from_pdf(saved_path)
    if len(text.strip()) < 40:
        flash("Could not extract enough text from this PDF. Try a text-based resume PDF.")
        return redirect(url_for("upload_page"))

    analysis = analyze_resume(text, selected_role)
    save_report(REPORT_DIR, analysis, safe_name)

    return render_template(
        "dashboard.html",
        analysis=analysis,
        filename=safe_name,
        roles=JOB_ROLES.keys(),
        role_suggestions=all_role_names(),
        uploaded_file=unique_name,
    )


@app.route("/about")
def about():
    return render_template("about.html", roles=JOB_ROLES.keys())


@app.route("/download-report/<report_id>")
def download_report(report_id):
    payload = load_report(REPORT_DIR, report_id)
    if payload is None:
        flash("Report not found.")
        return redirect(url_for("upload_page"))

    text = report_as_text(payload)
    filename = f"resume-analysis-{report_id[:8]}.txt"
    return Response(
        text,
        mimetype="text/plain",
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )


@app.route("/download-report-pdf/<report_id>")
def download_report_pdf(report_id):
    payload = load_report(REPORT_DIR, report_id)
    if payload is None:
        flash("Report not found.")
        return redirect(url_for("upload_page"))

    text = report_as_text(payload)
    pdf = text_to_simple_pdf("Smart Resume Analyzer Report", text)
    filename = f"resume-analysis-{report_id[:8]}.pdf"
    return Response(
        pdf,
        mimetype="application/pdf",
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )


@app.route("/download-roadmap/<report_id>")
def download_roadmap(report_id):
    payload = load_report(REPORT_DIR, report_id)
    if payload is None:
        flash("Report not found.")
        return redirect(url_for("upload_page"))

    text = roadmap_as_text(payload)
    filename = f"skill-roadmap-{report_id[:8]}.txt"
    return Response(
        text,
        mimetype="text/plain",
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )


@app.route("/download-interview/<report_id>")
def download_interview(report_id):
    payload = load_report(REPORT_DIR, report_id)
    if payload is None:
        flash("Report not found.")
        return redirect(url_for("upload_page"))

    text = interview_as_text(payload)
    filename = f"interview-questions-{report_id[:8]}.txt"
    return Response(
        text,
        mimetype="text/plain",
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )


@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(UPLOAD_DIR, filename)


@app.errorhandler(413)
def too_large(_error):
    flash("File is too large. Please upload a PDF under 8 MB.")
    return redirect(url_for("upload_page"))


@app.errorhandler(500)
def server_error(_error):
    return render_template("error.html", message="Something went wrong while analyzing the resume."), 500


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
