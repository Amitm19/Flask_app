from flask import Flask,request,jsonify
from datetime import datetime
from dotenv import load_dotenv
import os
import pymongo

load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")
client= pymongo.MongoClient(MONGO_URI)
db= client.test
collection= db['flask_tutorials']

app= Flask(__name__)

@app.route('/submit' , methods=['POST'])
def submit():
    form_data=dict(request.json)
    collection.insert_one(form_data)
    return 'Data Submited successfuly'
@app.route('/view')
def view():
    data=collection.find()
    data=list(data)
    for item in data:
        print(item)
        del item['_id']
    data={
        'data':data
    }
    return jsonify(data)

    return data
if __name__ == '__main__':
    app.run(host='127.0.0.1',port=9000,debug=True)
