from fastapi import FastAPI

app = FastAPI()

notes = [
    {
        "id": 1, 
        "term": "Variable", 
        "definition": "A named storage location in memory", 
        "js_equivalent": "let x = 10;",
        "tags": ["javascript", "basics"],
        "learned": False
    },
    {
        "id": 2, 
        "term": "Function", 
        "definition": "A block of code that performs a specific task", 
        "js_equivalent": "function myFunction() {}",
        "tags": ["javascript", "basics"],
        "learned": False
    },
    {
        "id": 3, 
        "term": "Array", 
        "definition": "A collection of items stored in a single variable", 
        "js_equivalent": "let arr = [1, 2, 3];",
        "tags": ["javascript", "basics"],
        "learned": False
    }
]

@app.get("/")
def read_root():
    return {
        "message": "Welcome to the Learning Notebook API",
        "version": "1.0.0"
    }

@app.get("/terms")
def get_terms():
    return notes

@app.get("/terms/{term_id}")
def get_term(term_id: int):
    
    for note in notes:
        if note['id'] == term_id:
            return note
    return {"error": "Term not found"}
