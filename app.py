'''from flask import Flask, render_template, request
import sqlite3
from datetime import datetime

app = Flask(__name__)

# ---------- DATABASE SETUP ----------
def init_db():
    conn = sqlite3.connect("bp.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT,
            patient_id TEXT,  
            systolic INTEGER,
            diastolic INTEGER,
            status TEXT,
            time TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# ---------- HOME PAGE ----------
@app.route("/")
def home():
    return render_template("index.html")

# ---------- RESULT + SAVE DATA ----------
@app.route("/result", methods=["POST"])
def result():
    name = request.form["name"]
    pid = request.form["pid"]
    systolic = int(request.form["systolic"])
    diastolic = int(request.form["diastolic"])

    if systolic < 120 and diastolic < 80:
        status = "Normal"
    elif systolic < 140 or diastolic < 90:
        status = "High (Stage 1)"
    else:
        status = "High (Stage 2)"

    # SAVE TO DATABASE
    conn = sqlite3.connect("bp.db")
    c = conn.cursor()
    c.execute(
        "INSERT INTO readings (patient_name, patient_id, systolic, diastolic, status, time) VALUES (?, ?, ?, ?, ?, ?)",
        (name,pid,systolic, diastolic, status, datetime.now())
    )
    conn.commit()
    conn.close()

    return f"Saved! Your BP status is: {status}"

# ---------- HISTORY PAGE ----------
@app.route("/history")
def history():
    conn = sqlite3.connect("bp.db")
    c = conn.cursor()
    c.execute("SELECT * FROM readings ORDER BY id ASC")
    data = c.fetchall()
    conn.close()

    return render_template("history.html", data=data)

# ---------- RUN APP ----------
if __name__ == "__main__":
    app.run(debug=True)'''

'''from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)


# ---------- DATABASE SETUP ----------

def get_db():

    conn = sqlite3.connect(
        "bp.db",
        check_same_thread=False
    )

    conn.row_factory = sqlite3.Row

    return conn


conn = get_db()

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS vitals(

id INTEGER PRIMARY KEY AUTOINCREMENT,

patient_name TEXT,

systolic_pressure INTEGER,

diastolic_pressure INTEGER,

updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)

""")

conn.commit()


# ---------- HOME PAGE ----------

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# ---------- GET ALL VITALS ----------

@app.route(
"/api/vitals",
methods=["GET"]
)

def vitals():

    cursor.execute(

    """

    SELECT * FROM vitals

    """

    )

    data = cursor.fetchall()

    result=[]

    for row in data:

        result.append({

        "id":row["id"],

        "patient_name":
        row["patient_name"],

        "systolic_pressure":
        row["systolic_pressure"],

        "diastolic_pressure":
        row["diastolic_pressure"],

        "updated_at":
        row["updated_at"]

        })

    return jsonify(result)



# ---------- SAVE DATA ----------

@app.route(
"/api/vital-update",
methods=["POST"]
)

def save_vitals():

    data=request.json

    patient_name=data[
    "patient_name"
    ]

    systolic=data[
    "systolic_pressure"
    ]

    diastolic=data[
    "diastolic_pressure"
    ]


    cursor.execute(

    """

    INSERT INTO vitals

    (

    patient_name,
    systolic_pressure,
    diastolic_pressure

    )

    VALUES(?,?,?)

    """,

    (

    patient_name,
    systolic,
    diastolic

    )

    )

    conn.commit()

    return jsonify({

    "message":
    "Vitals Saved Successfully"

    })



# ---------- LAST 10 LOGS ----------

@app.route(
"/api/logs",
methods=["GET"]
)

def logs():

    cursor.execute(

    """

    SELECT *

    FROM vitals

    ORDER BY updated_at DESC

    LIMIT 10

    """

    )

    data=cursor.fetchall()

    result=[]

    for row in data:

        result.append({

        "patient_name":
        row["patient_name"],

        "systolic_pressure":
        row["systolic_pressure"],

        "diastolic_pressure":
        row["diastolic_pressure"],

        "updated_at":
        row["updated_at"]

        })

    return jsonify(result)



# ---------- RUN APP ----------

if __name__=="__main__":

    app.run(
    debug=True
    )'''
'''from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

DB_PATH = "bp.db"

# ---------- DATABASE SETUP ----------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vitals(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        systolic_pressure INTEGER,
        diastolic_pressure INTEGER,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()

# Run database initialization once when starting
init_db()

# ---------- HOME PAGE ----------
@app.route("/")
def home():
    return render_template("index.html")

# ---------- GET ALL VITALS ----------
@app.route("/api/vitals", methods=["GET"])
def vitals():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM vitals")
    data = cursor.fetchall()
    
    result = []
    for row in data:
        result.append({
            "id": row["id"],
            "patient_name": row["patient_name"],
            "systolic_pressure": row["systolic_pressure"],
            "diastolic_pressure": row["diastolic_pressure"],
            "updated_at": row["updated_at"]
        })
        
    conn.close()
    return jsonify(result)

# ---------- SAVE DATA ----------
@app.route("/api/vital-update", methods=["POST"])
def save_vitals():
    data = request.json
    patient_name = data.get("patient_name")
    systolic = data.get("systolic_pressure")
    diastolic = data.get("diastolic_pressure")

    if not patient_name or systolic is None or diastolic is None:
        return jsonify({"error": "Missing required fields"}), 400

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO vitals (patient_name, systolic_pressure, diastolic_pressure)
        VALUES (?, ?, ?)
    """, (patient_name, int(systolic), int(diastolic)))
    
    conn.commit()
    conn.close()

    return jsonify({"message": "Vitals Saved Successfully"})

# ---------- LAST 10 LOGS ----------
@app.route("/api/logs", methods=["GET"])
def logs():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT * FROM vitals
        ORDER BY updated_at DESC
        LIMIT 10
    """)
    data = cursor.fetchall()
    
    result = []
    for row in data:
        result.append({
            "patient_name": row["patient_name"],
            "systolic_pressure": row["systolic_pressure"],
            "diastolic_pressure": row["diastolic_pressure"],
            "updated_at": row["updated_at"]
        })
        
    conn.close()
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)'''

'''from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)
DB_PATH = "bp.db"

# ---------- DATABASE SETUP ----------
def init_db():
    # Safely creates the database and table on startup if it doesn't exist
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vitals(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        systolic_pressure INTEGER,
        diastolic_pressure INTEGER,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()

# Run table creation immediately
init_db()

# ---------- HOME PAGE ----------
@app.route("/")
def home():
    return render_template("index.html")

# ---------- GET ALL VITALS ----------
@app.route("/api/vitals", methods=["GET"])
def vitals():
    # Fresh connection per request prevents multi-threading crashes
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM vitals")
    data = cursor.fetchall()
    
    result = []
    for row in data:
        result.append({
            "id": row["id"],
            "patient_name": row["patient_name"],
            "systolic_pressure": row["systolic_pressure"],
            "diastolic_pressure": row["diastolic_pressure"],
            "updated_at": row["updated_at"]
        })
    
    conn.close()
    return jsonify(result)

# ---------- SAVE DATA ----------
@app.route("/api/vital-update", methods=["POST"])
def save_vitals():
    data = request.json
    patient_name = data.get("patient_name")
    systolic = data.get("systolic_pressure")
    diastolic = data.get("diastolic_pressure")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO vitals (patient_name, systolic_pressure, diastolic_pressure) VALUES (?, ?, ?)",
        (patient_name, systolic, diastolic)
    )
    
    conn.commit()
    conn.close()

    return jsonify({"message": "Vitals Saved Successfully"})

# ---------- LAST 10 LOGS ----------
@app.route("/api/logs", methods=["GET"])
def logs():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    # Orders by the most recent timestamp and limits payload to 10 entries
    cursor.execute("SELECT * FROM vitals ORDER BY updated_at DESC LIMIT 10")
    data = cursor.fetchall()
    
    result = []
    for row in data:
        result.append({
            "patient_name": row["patient_name"],
            "systolic_pressure": row["systolic_pressure"],
            "diastolic_pressure": row["diastolic_pressure"],
            "updated_at": row["updated_at"]
        })
        
    conn.close()
    return jsonify(result)

# ---------- RUN APP ----------
if __name__ == "__main__":
    app.run(debug=True , port=5001)'''

'''from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_PATH = "bp.db"

# ---------- DATABASE ----------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vitals(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        systolic_pressure INTEGER,
        diastolic_pressure INTEGER,
        updated_at TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

# ---------- HOME ----------
@app.route("/")
def home():
    return render_template("index.html")

# ---------- SAVE VITALS ----------
@app.route("/api/vital-update", methods=["POST"])
def save_vitals():

    data = request.get_json(force=True)

    patient_name = data.get("patient_name")
    systolic = data.get("systolic_pressure")
    diastolic = data.get("diastolic_pressure")

    # safety check
    if not patient_name or not systolic or not diastolic:
        return jsonify({"message": "Missing data"}), 400

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO vitals (patient_name, systolic_pressure, diastolic_pressure, updated_at)
        VALUES (?, ?, ?, ?)
    """, (patient_name, systolic, diastolic, datetime.now()))

    conn.commit()
    conn.close()

    return jsonify({"message": "Vitals Saved Successfully"})


# ---------- LAST 10 LOGS ----------
@app.route("/api/logs", methods=["GET"])
def logs():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM vitals
        ORDER BY id DESC
        LIMIT 10
    """)

    data = cursor.fetchall()

    result = []
    for row in data:
        result.append({
            "patient_name": row["patient_name"],
            "systolic_pressure": row["systolic_pressure"],
            "diastolic_pressure": row["diastolic_pressure"],
            "updated_at": row["updated_at"]
        })

    conn.close()
    return jsonify(result)


# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True, port=5001)'''

'''from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_PATH = "bp.db"

# ---------- DB ----------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vitals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        systolic_pressure INTEGER,
        diastolic_pressure INTEGER,
        updated_at TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

# ---------- HOME ----------
@app.route("/")
def home():
    return render_template("index.html")

# ---------- SAVE VITALS ----------
@app.route("/api/vital-update", methods=["POST"])
def save_vitals():

    data = request.get_json()

    print("DEBUG:", data)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO vitals (patient_name, systolic_pressure, diastolic_pressure, updated_at)
        VALUES (?, ?, ?, ?)
    """, (
        data["patient_name"],
        data["systolic_pressure"],
        data["diastolic_pressure"],
        datetime.now()
    ))

    conn.commit()
    conn.close()

    return jsonify({"message": "Vitals Saved Successfully"})


# ---------- ALL VITALS ----------
@app.route("/api/vitals")
def vitals():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM vitals ORDER BY id DESC")
    rows = cursor.fetchall()

    conn.close()

    return jsonify([
        {
            "patient_name": r["patient_name"],
            "systolic_pressure": r["systolic_pressure"],
            "diastolic_pressure": r["diastolic_pressure"],
            "updated_at": r["updated_at"]
        }
        for r in rows
    ])


# ---------- LAST 10 LOGS ----------
@app.route("/api/logs")
def logs():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM vitals ORDER BY id DESC LIMIT 10")
    rows = cursor.fetchall()

    conn.close()

    return jsonify([
        {
            "patient_name": r["patient_name"],
            "systolic_pressure": r["systolic_pressure"],
            "diastolic_pressure": r["diastolic_pressure"],
            "updated_at": r["updated_at"]
        }
        for r in rows
    ])


# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True, port=5001)'''


'''from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_PATH = "bp.db"

# ---------- DB ----------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vitals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        systolic_pressure INTEGER,
        diastolic_pressure INTEGER,
        updated_at TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

# ---------- HOME ----------
@app.route("/")
def home():
    return render_template("index.html")

# ---------- SAVE ----------
@app.route("/api/vital-update", methods=["POST"])
def save_vitals():

    data = request.get_json()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO vitals (patient_name, systolic_pressure, diastolic_pressure, updated_at)
        VALUES (?, ?, ?, ?)
    """, (
        data["patient_name"],
        data["systolic_pressure"],
        data["diastolic_pressure"],
        datetime.now()
    ))

    conn.commit()
    conn.close()

    return jsonify({"message": "Saved Successfully"})


# ---------- ALL DATA ----------
@app.route("/api/vitals")
def vitals():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM vitals ORDER BY id DESC")
    rows = cursor.fetchall()

    conn.close()

    return jsonify([
        {
            "patient_name": r["patient_name"],
            "systolic_pressure": r["systolic_pressure"],
            "diastolic_pressure": r["diastolic_pressure"],
            "updated_at": r["updated_at"]
        }
        for r in rows
    ])


# ---------- LAST 10 ----------
@app.route("/api/logs")
def logs():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM vitals ORDER BY id DESC LIMIT 10")
    rows = cursor.fetchall()

    conn.close()

    return jsonify([
        {
            "patient_name": r["patient_name"],
            "systolic_pressure": r["systolic_pressure"],
            "diastolic_pressure": r["diastolic_pressure"],
            "updated_at": r["updated_at"]
        }
        for r in rows
    ])


if __name__ == "__main__":
    app.run(debug=True, port=5001) '''
'''from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_PATH = "bp.db"

# ---------- DB INIT ----------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vitals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        systolic_pressure INTEGER,
        diastolic_pressure INTEGER,
        updated_at TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

# ---------- HOME ----------
@app.route("/")
def home():
    return render_template("index.html")

# ---------- SAVE ----------
@app.route("/api/vital-update", methods=["POST"])
def save_vitals():

    data = request.get_json()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO vitals (patient_name, systolic_pressure, diastolic_pressure, updated_at)
        VALUES (?, ?, ?, ?)
    """, (
        data["patient_name"],
        data["systolic_pressure"],
        data["diastolic_pressure"],
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()

    return jsonify({"message": "Saved Successfully"})


# ---------- ALL VITALS ----------
@app.route("/api/vitals")
def vitals():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM vitals ORDER BY id DESC")
    rows = cursor.fetchall()

    conn.close()

    return jsonify([
        {
            "patient_name": r["patient_name"],
            "systolic_pressure": r["systolic_pressure"],
            "diastolic_pressure": r["diastolic_pressure"],
            "updated_at": r["updated_at"]
        }
        for r in rows
    ])


# ---------- LAST 10 LOGS ----------
@app.route("/api/logs")
def logs():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT patient_name, systolic_pressure, diastolic_pressure, updated_at
        FROM vitals
        ORDER BY id DESC
        LIMIT 20
    """)

    rows = cursor.fetchall()
    conn.close()

    return jsonify([
        {
            "patient_name": r["patient_name"],
            "systolic_pressure": r["systolic_pressure"],
            "diastolic_pressure": r["diastolic_pressure"],
            "updated_at": r["updated_at"]
        }
        for r in rows
    ])


if __name__ == "__main__":
    app.run(debug=True, port=5001)'''

'''from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_PATH = "bp.db"


# ---------- DB INIT ----------

def init_db():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS vitals (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        patient_name TEXT,
        systolic_pressure INTEGER,
        diastolic_pressure INTEGER,
        updated_at TEXT

    )

    """)

    conn.commit()
    conn.close()


init_db()


# ---------- HOME ----------

@app.route("/")
def home():

    return render_template("index.html")


# ---------- SAVE VITALS ----------

@app.route("/api/vital-update", methods=["POST"])
def save_vitals():

    data = request.get_json()

    patient_name = data["patient_name"]
    systolic = data["systolic_pressure"]
    diastolic = data["diastolic_pressure"]

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""

    INSERT INTO vitals
    (patient_name,systolic_pressure,diastolic_pressure,updated_at)

    VALUES(?,?,?,?)

    """,

    (
        patient_name,
        systolic,
        diastolic,
        current_time
    ))

    conn.commit()
    conn.close()

    return jsonify({
        "message":"Saved Successfully"
    })


# ---------- ALL VITALS ----------

@app.route("/api/vitals")
def vitals():

    conn = sqlite3.connect(DB_PATH)

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""

    SELECT *
    FROM vitals
    ORDER BY id DESC

    """)

    rows = cursor.fetchall()

    conn.close()

    return jsonify([

        {

        "patient_name":r["patient_name"],
        "systolic_pressure":r["systolic_pressure"],
        "diastolic_pressure":r["diastolic_pressure"],
        "updated_at":r["updated_at"]

        }

        for r in rows

    ])



# ---------- LAST 20 LOGS ----------

@app.route("/api/logs")
def logs():

    conn = sqlite3.connect(DB_PATH)

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""

    SELECT
    patient_name,
    systolic_pressure,
    diastolic_pressure,
    updated_at

    FROM vitals

    ORDER BY id DESC

    LIMIT 20

    """)

    rows = cursor.fetchall()

    conn.close()

    return jsonify([

        {

        "patient_name":r["patient_name"],
        "systolic_pressure":r["systolic_pressure"],
        "diastolic_pressure":r["diastolic_pressure"],
        "updated_at":r["updated_at"]

        }

        for r in rows

    ])



if __name__ == "__main__":

    app.run(debug=True, port=5001)'''



'''from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_PATH = "bp.db"


# ---------- DB INIT ----------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vitals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        systolic_pressure INTEGER,
        diastolic_pressure INTEGER,
        updated_at TEXT
    )
    """)

    conn.commit()
    conn.close()


init_db()


# ---------- HOME ----------
@app.route("/")
def home():
    return render_template("index.html")


# ---------- SAVE VITALS (ONLY KEEP LATEST 1) ----------
@app.route("/api/vital-update", methods=["POST"])
def save_vitals():

    data = request.get_json()

    patient_name = data["patient_name"]
    systolic = data["systolic_pressure"]
    diastolic = data["diastolic_pressure"]

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 1. INSERT NEW DATA
    cursor.execute("""
        INSERT INTO vitals (patient_name, systolic_pressure, diastolic_pressure, updated_at)
        VALUES (?, ?, ?, ?)
    """, (patient_name, systolic, diastolic, current_time))

    conn.commit()

    # 2. DELETE OLD DATA (KEEP ONLY LATEST 1)
    cursor.execute("""
        DELETE FROM vitals
        WHERE id NOT IN (
            SELECT id FROM vitals
            ORDER BY id DESC
            LIMIT 1
        )
    """)

    conn.commit()
    conn.close()

    return jsonify({"message": "Saved Successfully"})


# ---------- CURRENT / PRESENT DATA ----------
@app.route("/api/vitals")
def vitals():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM vitals
        ORDER BY id DESC
        LIMIT 1
    """)

    row = cursor.fetchone()
    conn.close()

    if row:
        return jsonify({
            "patient_name": row["patient_name"],
            "systolic_pressure": row["systolic_pressure"],
            "diastolic_pressure": row["diastolic_pressure"],
            "updated_at": row["updated_at"]
        })

    return jsonify({})


# ---------- LOGS (optional - SAME AS CURRENT BECAUSE ONLY 1 DATA EXISTS) ----------
@app.route("/api/logs")
def logs():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM vitals
        ORDER BY id DESC
        LIMIT 1
    """)

    rows = cursor.fetchall()
    conn.close()

    return jsonify([
        {
            "patient_name": r["patient_name"],
            "systolic_pressure": r["systolic_pressure"],
            "diastolic_pressure": r["diastolic_pressure"],
            "updated_at": r["updated_at"]
        }
        for r in rows
    ])


if __name__ == "__main__":
    app.run(debug=True, port=5001)'''





'''from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_PATH = "bp.db"


# ---------- DB INIT ----------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vitals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        systolic_pressure INTEGER,
        diastolic_pressure INTEGER,
        updated_at TEXT
    )
    """)

    conn.commit()
    conn.close()


init_db()


# ---------- HOME ----------
@app.route("/")
def home():
    return render_template("index.html")


# ---------- SAVE DATA ----------
@app.route("/api/vital-update", methods=["POST"])
def save_vitals():

    data = request.get_json()

    patient_name = data["patient_name"]
    systolic = data["systolic_pressure"]
    diastolic = data["diastolic_pressure"]

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO vitals (patient_name, systolic_pressure, diastolic_pressure, updated_at)
        VALUES (?, ?, ?, ?)
    """, (patient_name, systolic, diastolic, current_time))

    conn.commit()
    conn.close()

    return jsonify({"message": "Saved Successfully"})


# ---------- DASHBOARD (LATEST 1) ----------
@app.route("/api/dashboard")
def dashboard():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM vitals
        ORDER BY id DESC
        LIMIT 1
    """)

    row = cursor.fetchone()
    conn.close()

    if row:
        return jsonify({
            "patient_name": row["patient_name"],
            "systolic_pressure": row["systolic_pressure"],
            "diastolic_pressure": row["diastolic_pressure"],
            "updated_at": row["updated_at"]
        })

    return jsonify({})


# ---------- LOGS (LAST 20) ----------
@app.route("/api/logs")
def logs():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT patient_name, systolic_pressure, diastolic_pressure, updated_at
        FROM vitals
        ORDER BY id DESC
        LIMIT 20
    """)

    rows = cursor.fetchall()
    conn.close()

    return jsonify([
        {
            "patient_name": r["patient_name"],
            "systolic_pressure": r["systolic_pressure"],
            "diastolic_pressure": r["diastolic_pressure"],
            "updated_at": r["updated_at"]
        }
        for r in rows
    ])


# ---------- RUN SERVER ----------
if __name__ == "__main__":
    app.run(debug=True, port=8000)'''



'''from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_PATH = "bp.db"


# ---------- DB INIT ----------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vitals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        systolic_pressure INTEGER,
        diastolic_pressure INTEGER,
        updated_at TEXT
    )
    """)

    conn.commit()
    conn.close()


init_db()


# ---------- HOME ----------
@app.route("/")
def home():
    return render_template("index.html")


# ---------- SAVE DATA (VALIDATION + REJECT INVALID) ----------
@app.route("/api/vital-update", methods=["POST"])
def save_vitals():

    data = request.get_json()

    patient_name = data.get("patient_name")
    systolic = data.get("systolic_pressure")
    diastolic = data.get("diastolic_pressure")

    # ---------------- VALIDATION START ----------------

    # 1. Name must be string
    if not isinstance(patient_name, str) or patient_name.strip() == "":
        return jsonify({"error": "Invalid name"}), 400

    # 2. Name cannot contain numbers
    if any(char.isdigit() for char in patient_name):
        return jsonify({"error": "Name cannot contain numbers"}), 400

    # 3. BP must be integer
    if not isinstance(systolic, int) or not isinstance(diastolic, int):
        return jsonify({"error": "BP must be integers"}), 400

    # optional extra safety (range check)
    if systolic <= 0 or diastolic <= 0:
        return jsonify({"error": "BP must be positive values"}), 400

    # ---------------- VALIDATION END ----------------

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO vitals (patient_name, systolic_pressure, diastolic_pressure, updated_at)
        VALUES (?, ?, ?, ?)
    """, (patient_name, systolic, diastolic, current_time))

    conn.commit()
    conn.close()

    return jsonify({"message": "Saved Successfully"})


# ---------- DASHBOARD (LATEST 1) ----------
@app.route("/api/dashboard")
def dashboard():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM vitals
        ORDER BY id DESC
        LIMIT 1
    """)

    row = cursor.fetchone()
    conn.close()

    if row:
        return jsonify({
            "patient_name": row["patient_name"],
            "systolic_pressure": row["systolic_pressure"],
            "diastolic_pressure": row["diastolic_pressure"],
            "updated_at": row["updated_at"]
        })

    return jsonify({})


# ---------- LOGS (LAST 20) ----------
@app.route("/api/logs")
def logs():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT patient_name, systolic_pressure, diastolic_pressure, updated_at
        FROM vitals
        ORDER BY id DESC
        LIMIT 20
    """)

    rows = cursor.fetchall()
    conn.close()

    return jsonify([
        {
            "patient_name": r["patient_name"],
            "systolic_pressure": r["systolic_pressure"],
            "diastolic_pressure": r["diastolic_pressure"],
            "updated_at": r["updated_at"]
        }
        for r in rows
    ])


# ---------- RUN SERVER ----------
if __name__ == "__main__":
    app.run(debug=True, port=8000)'''


from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_PATH = "bp.db"


# ---------- DB INIT ----------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vitals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        systolic_pressure INTEGER,
        diastolic_pressure INTEGER,
        updated_at TEXT
    )
    """)

    conn.commit()
    conn.close()


init_db()


# ---------- HOME ----------
@app.route("/")
def home():
    return render_template("index.html")


# ---------- SAVE DATA (FULL VALIDATION) ----------
@app.route("/api/vital-update", methods=["POST"])
def save_vitals():

    data = request.get_json()

    patient_name = data.get("patient_name")
    systolic = data.get("systolic_pressure")
    diastolic = data.get("diastolic_pressure")

    # ---------------- NULL / EMPTY CHECK (IMPORTANT) ----------------
    if patient_name is None or systolic is None or diastolic is None:
        return jsonify({"error": "All fields are required"}), 400

    if str(patient_name).strip() == "" or str(systolic).strip() == "" or str(diastolic).strip() == "":
        return jsonify({"error": "Fields cannot be empty"}), 400

    # ---------------- NAME VALIDATION ----------------
    if not isinstance(patient_name, str):
        return jsonify({"error": "Name must be string"}), 400

    if any(char.isdigit() for char in patient_name):
        return jsonify({"error": "Name cannot contain numbers"}), 400

    # ---------------- INTEGER VALIDATION ----------------
    try:
        systolic = int(systolic)
        diastolic = int(diastolic)
    except:
        return jsonify({"error": "BP must be integers"}), 400

    # ---------------- RANGE CHECK ----------------
    if systolic <= 0 or diastolic <= 0:
        return jsonify({"error": "BP must be positive"}), 400

    # ---------------- SAVE DATA ----------------
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO vitals (patient_name, systolic_pressure, diastolic_pressure, updated_at)
        VALUES (?, ?, ?, ?)
    """, (patient_name, systolic, diastolic, current_time))

    conn.commit()
    conn.close()

    return jsonify({"message": "Saved Successfully"})


# ---------- DASHBOARD (LATEST 1) ----------
@app.route("/api/dashboard")
def dashboard():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM vitals
        ORDER BY id DESC
        LIMIT 1
    """)

    row = cursor.fetchone()
    conn.close()

    if row:
        return jsonify({
            "patient_name": row["patient_name"],
            "systolic_pressure": row["systolic_pressure"],
            "diastolic_pressure": row["diastolic_pressure"],
            "updated_at": row["updated_at"]
        })

    return jsonify({})


# ---------- LOGS (LAST 20) ----------
@app.route("/api/logs")
def logs():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT patient_name, systolic_pressure, diastolic_pressure, updated_at
        FROM vitals
        ORDER BY id DESC
        LIMIT 20
    """)

    rows = cursor.fetchall()
    conn.close()

    return jsonify([
        {
            "patient_name": r["patient_name"],
            "systolic_pressure": r["systolic_pressure"],
            "diastolic_pressure": r["diastolic_pressure"],
            "updated_at": r["updated_at"]
        }
        for r in rows
    ])


# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True, port=8000)

