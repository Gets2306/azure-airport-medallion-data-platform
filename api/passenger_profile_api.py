from flask import Flask,jsonify
import sqlite3

app=Flask(__name__)

@app.route("/passenger/<id>")
def get_passenger(id):

    conn=sqlite3.connect("passenger_profiles.db")
    cursor=conn.cursor()

    cursor.execute("SELECT * FROM passenger_profiles WHERE passenger_id=?",(id,))

    row=cursor.fetchone()

    return jsonify(row)

if __name__=="__main__":
    app.run()from flask import Flask,jsonify
import sqlite3

app=Flask(__name__)

@app.route("/passenger/<id>")
def get_passenger(id):

    conn=sqlite3.connect("passenger_profiles.db")
    cursor=conn.cursor()

    cursor.execute("SELECT * FROM passenger_profiles WHERE passenger_id=?",(id,))

    row=cursor.fetchone()

    return jsonify(row)

if __name__=="__main__":
    app.run()