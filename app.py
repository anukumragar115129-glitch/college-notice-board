"""College notice board. Uses SQLite and a local folder unless DB_HOST / S3_BUCKET are set."""
import os, socket, sqlite3, time, uuid
from flask import Flask, abort, redirect, render_template, request, send_from_directory

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024
DB_HOST, BUCKET = os.getenv("DB_HOST"), os.getenv("S3_BUCKET")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")

def s3():
    import boto3
    from botocore.config import Config
    return boto3.client("s3", region_name=os.getenv("AWS_REGION", "us-east-1"),
                        config=Config(signature_version="s3v4"))

def query(sql, args=()):
    if DB_HOST:  # MySQL on RDS
        import pymysql
        con = pymysql.connect(host=DB_HOST, user=os.getenv("DB_USER", "admin"),
                              password=os.environ["DB_PASSWORD"], database="noticeboard")
        sql = sql.replace("?", "%s")
    else:  # local testing
        con = sqlite3.connect("notices.db")
    try:
        cur = con.cursor()
        cur.execute(sql, args)
        rows = cur.fetchall()
        con.commit()
        return rows
    finally:
        con.close()

auto = "AUTO_INCREMENT" if DB_HOST else "AUTOINCREMENT"
query(f"""CREATE TABLE IF NOT EXISTS notices(id INTEGER PRIMARY KEY {auto},
    title VARCHAR(200), body TEXT, file VARCHAR(80), created VARCHAR(20))""")

@app.get("/")
def home():
    notices = query("SELECT id,title,body,file,created FROM notices ORDER BY id DESC LIMIT 50")
    return render_template("index.html", notices=notices, server=socket.gethostname())

@app.post("/notices")
def add():
    if not ADMIN_PASSWORD or request.form.get("password") != ADMIN_PASSWORD:
        abort(403, "Wrong admin password")
    title, body = request.form.get("title", "").strip(), request.form.get("body", "").strip()
    if not title or len(title) > 200:
        abort(400, "Title is required (max 200 characters)")
    name, pdf = None, request.files.get("pdf")
    if pdf and pdf.filename:
        if not pdf.filename.lower().endswith(".pdf") or pdf.stream.read(4) != b"%PDF":
            abort(400, "Only PDF files are allowed")
        pdf.stream.seek(0)
        name = uuid.uuid4().hex + ".pdf"
        if BUCKET:
            s3().upload_fileobj(pdf.stream, BUCKET, name, ExtraArgs={"ContentType": "application/pdf"})
        else:
            os.makedirs("uploads", exist_ok=True)
            pdf.save(os.path.join("uploads", name))
    query("INSERT INTO notices(title,body,file,created) VALUES(?,?,?,?)",
          (title, body, name, time.strftime("%d %b %Y")))
    return redirect("/")

@app.get("/file/<name>")
def file(name):
    if BUCKET:
        return redirect(s3().generate_presigned_url(
            "get_object", Params={"Bucket": BUCKET, "Key": name}, ExpiresIn=300))
    return send_from_directory(os.path.abspath("uploads"), name)

@app.get("/health")
def health():
    return "ok"

@app.get("/load")
def load():
    """Burns CPU for the Auto Scaling demo. Off unless LOAD_TEST=1."""
    if os.getenv("LOAD_TEST") != "1":
        abort(404)
    end = time.time() + 0.2
    while time.time() < end:
        pass
    return socket.gethostname()

if __name__ == "__main__":
    app.run(port=8000)
