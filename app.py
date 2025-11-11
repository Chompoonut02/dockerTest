from flask import Flask
from pymongo import MongoClient
app = Flask(__name__)

#setting db
client = MongoClient("mongodb://db:27017")
db = client["mydb"] #db
collection = db["users"] #collection

@app.route('/')
def home():
   return "<h1>Hello Docker<h1>"

@app.route('/about')
def about():
   return "<h1>เกี่ยวกับฉัน<h1>"

@app.route('/data')
def get_data():
    users = collection.find()
    return "<br>".join([f"ชื่อ : {user['name']} , อายุ {user['age']} ปี <hr>" for user in users])

def init_data():
   if collection.count_documents({}) == 0:
      collection.insert_one({"name": "ชมพูนุท", "age": 22})
      print("บันทึกข้อมูลเรียบร้อย")

if __name__ == '__main__':
   init_data() #เพิ่มข้อมูล
   app.run(host="0.0.0.0", port=5000)