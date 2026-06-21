import sqlite3

from flask import Flask, render_template, request, redirect

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/search-page")
def search_page():
    return render_template("search.html")


@app.route("/search", methods=["POST"])
def search():

    source = request.form["source"].strip()
    destination = request.form["destination"].strip()

    conn = sqlite3.connect("database/bus.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM routes
        WHERE source = ?
        AND destination = ?
        """,
        (source, destination)
    )

    buses = cursor.fetchall()

    conn.close()

    if buses:

        recommended_bus = min(
            buses,
            key=lambda bus: bus[4]
        )

        return render_template(
            "result.html",
            buses=buses,
            recommended_bus=recommended_bus
        )

    else:
        return render_template("no_route.html")

@app.route("/admin")
def admin():

    conn = sqlite3.connect("database/bus.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM routes
        """
    )

    buses = cursor.fetchall()

    conn.close()

    return render_template(
        "admin.html",
        buses=buses
    )


@app.route("/add-bus", methods=["POST"])
def add_bus():

    bus_number = request.form["bus_number"]
    source = request.form["source"]
    destination = request.form["destination"]
    departure_time = request.form["departure_time"]
    arrival_time = request.form["arrival_time"]

    print("ADDING BUS:")
    print(bus_number)
    print(source)
    print(destination)
    print(departure_time)
    print(arrival_time)

    conn = sqlite3.connect("database/bus.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO routes
        (bus_number, source, destination, departure_time, arrival_time)

        VALUES (?, ?, ?, ?, ?)
        """,
        (
            bus_number,
            source,
            destination,
            departure_time,
            arrival_time
        )
    )

    conn.commit()
    conn.close()

    return redirect("/admin")

@app.route("/delete-bus/<int:bus_id>")
def delete_bus(bus_id):

    conn = sqlite3.connect("database/bus.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM routes
        WHERE id = ?
        """,
        (bus_id,)
    )

    conn.commit()

    conn.close()

    return redirect("/admin")

if __name__ == "__main__":
    app.run(debug=True)