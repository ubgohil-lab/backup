from pymongo import MongoClient

#connect to mongodb
client = MongoClient("mongodb://localhost:27017")

print("connected")

db = client['CP']
collection = db['Div12']

collection.insert_one({"name": "abc", "age": 20})

for student in collection.find():
        print(student)