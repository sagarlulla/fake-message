from fastapi import FastAPI
from pydantic import BaseModel
# import uvicorn
# import similarity predicter
 
app = FastAPI()
 
class Sentence(BaseModel):
    sent: str
 
@app.get('/')
def home():
    return {'key':'value'}
 
@app.post('/sentence')
def get_accuracy(sent: Sentence):
    print(sent.dict())
 
    # function call
 
    return sent
