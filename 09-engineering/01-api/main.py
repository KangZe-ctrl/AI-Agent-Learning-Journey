from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field
app=FastAPI()
class Query(BaseModel):
    text:str=Field(min_length=1,max_length=500)
@app.post("/search")
def search(q:Query):
    return {"query":q.text,"results":[],"status":"demo_no_index"}
if __name__=="__main__":
    c=TestClient(app)
    assert c.post("/search",json={"text":"GCN"}).status_code==200
    assert c.post("/search",json={"text":""}).status_code==422
    print("API schema tests passed. Serve: uvicorn main:app")
