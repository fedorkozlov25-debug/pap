from flask import Flask,render_template,request
import mysql.connector

app = Flask(__name__)

def connect():
    cnx = mysql.connector.connect(
        host="185.114.247.43",
        port=3306,
        user="sch688_vvedenie",
        password="Qwerty123")
    return cnx

def close_connect(cnx):
    cnx.close()

@app.route('/user_register', methods=['POST'])
def user_register():
    req = request.get_json()
    cur = connect().cursor()
    cur.execute("""INSERT INTO 'users'(
                column1,column2,column3) 
                VALUES (value1,value2,value3,...)""")

# Get a cursor
cur = cnx.cursor()

# Execute a query
cur.execute("SELECT CURDATE()")

# Fetch one result
row = cur.fetchone()
print("Current date is: {0}".format(row[0]))

# Close connection
cnx.close()

@app.route("/")
def registration():
    return render_template('registration.html')

@app.route("/login")
def login():
    return render_template('login.html')

app.run()