from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from simchecker import cosine_distance_countvectorizer_method
app = FastAPI()

origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

 
class Sentence(BaseModel):
    sent: str
 
@app.get('/')
def home():
    return {'key':'value'}
 
@app.post('/sentence')
def get_accuracy(sent: Sentence):
    sent = sent.dict()
    probability = cosine_distance_countvectorizer_method(s2=sent['sent'])
 
    return probability
