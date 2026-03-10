from flask import Flask, request, render_template
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="nusrath07",
    database="coffeehubdata"
)

@app.route('/')
def home():
    return render_template("coffee.html")

@app.route('/contact', methods=['POST'])
def contact():
    print("form submitted")

    name = request.form['name']
    email = request.form['email']
    message = request.form['message']

    cursor = db.cursor()

    sql = "INSERT INTO contact(name,email,message) VALUES(%s,%s,%s)"
    val = (name,email,message)

    cursor.execute(sql,val)
    db.commit()

    return "Message saved"

app.run(debug=True)