from fastapi import FastAPI

app = FastAPI()

# GET
@app.get("/get")
def get_data():
    return {"message": "GET API working"}

# POST
@app.post("/post")
def post_data():
    return {"message": "POST API working"}

# PUT
@app.put("/put")
def put_data():
    return {"message": "PUT API working"}

# DELETE
@app.delete("/delete")
def delete_data():
    return {"message": "DELETE API working"}
