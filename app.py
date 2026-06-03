from flask import Flask, request
import mysql.connector

app = Flask(__name__)

# Kobling til MariaDB
db = mysql.connector.connect(
    host="localhost",
    user="flaskuser",
    password="1234",
    database="frisor"
)

# Motta booking fra frontend
@app.route("/", methods=["POST"])
def bestill():

    navn = request.form.get("navn")
    telefon = request.form.get("telefon")
    dato = request.form.get("dato")
    tid = request.form.get("tid")
    behandling = request.form.get("behandling")

    cursor = db.cursor()

    sql = """
    INSERT INTO bookinger
    (navn, telefon, dato, tid, behandling)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (navn, telefon, dato, tid, behandling)

    cursor.execute(sql, values)
    db.commit()

    return """
<html>
<head>
<title>Bestilling lagret</title>

        <style>
            body {
                font-family: Arial;
                max-width: 900px;
                margin: 40px auto;
                background: #f5f5f5;
                
            }
            
            
            
        </style>
</head>
<body>
<h1>Bestilling lagret!</h1>
<p>Timen din er registrert i systemet.</p>

</body>
</html>
"""

# Vis alle bookinger
@app.route("/bookinger")
def vis_bookinger():

    cursor = db.cursor(dictionary=True)

    cursor.execute("""SELECT *FROM bookinger ORDER BY dato, tid """)

    resultater = cursor.fetchall()

    html = """
    <html>
    <head>
        <title>Bookinger</title>

        <style>
            body {
                font-family: Arial;
                max-width: 900px;
                margin: 40px auto;
                background: #f5f5f5;
            }

            table {
                width: 100%;
                border-collapse: collapse;
                background: white;
            }

            th, td {
                border: 1px solid #ddd;
                padding: 12px;
            }

            th {
                background: #eee;
            }
        </style>
    </head>

    <body>

        <h1>Bookinger</h1>

        <table>

            <tr>
                <th>Navn</th>
                <th>Telefon</th>
                <th>Dato</th>
                <th>Tid</th>
                <th>Behandling</th>
            </tr>
    """

    for b in resultater:

        html += f"""
        <tr>
            <td>{b['navn']}</td>
            <td>{b['telefon']}</td>
            <td>{b['dato']}</td>
            <td>{b['tid']}</td>
            <td>{b['behandling']}</td>
        </tr>
        """

    html += """
        </table>
    </body>
    </html>
    """

    return html


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)