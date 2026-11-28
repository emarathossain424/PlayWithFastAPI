from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

notes = [
    {
        "id": 1, 
        "term": "Variable", 
        "definition": "A named storage location in memory", 
        "js_equivalent": "let x = 10;",
        "tags": ["python", "variable", "basics", "programming"],
        "learned": False
    },
    {
        "id": 2, 
        "term": "Function", 
        "definition": "A block of code that performs a specific task", 
        "js_equivalent": "function myFunction() {}",
        "tags": ["python", "function", "basics", "programming"],
        "learned": False
    },
    {
        "id": 3, 
        "term": "Array", 
        "definition": "A collection of items stored in a single variable", 
        "js_equivalent": "let arr = [1, 2, 3];",
        "tags": ["python", "array", "basics", "programming"],
        "learned": False
    }
]

class Note(BaseModel):
    term: str
    definition: str
    js_equivalent: str | None = None
    tags: list[str] = []
    learned: bool = False

# Main endpoint, this is the root of the API
# Returns a welcome message and API version
# @app.get("/") is a decorator that tells FastAPI to call the function below when the / endpoint is accessed
@app.get("/")
def read_root():
    return {
        "message": "Welcome to the Learning Notebook API",
        "version": "1.0.0"
    }


# @app.get("/terms") is a decorator that tells FastAPI to call the function below when the /terms endpoint is accessed
# Terms endpoint, returns all terms
# tag: str | None = None - Optional query parameter for filtering by tag
# q: str | None = None - Optional query parameter for searching terms
# .lower() - Converts the string to lowercase for case-insensitive comparison
# .append() - Adds an item to the end of a list
@app.get("/terms")
def get_terms(tag: str | None = None, q: str | None = None):
    result = []
    for note in notes:
        if tag and tag not in note['tags']:
            continue
        if q and q.lower() not in note['term'].lower():
            continue
        result.append(note)
    return result


# @app.get("/terms/{term_id}") is a decorator that tells FastAPI to call the function below when the /terms/{term_id} endpoint is accessed
# term_id: int - Path parameter for the term ID
@app.get("/terms/{term_id}")
def get_term(term_id: int):
    for note in notes:
        if note['id'] == term_id:
            return note
    return {"error": "Term not found"}


# @app.post("/terms") is a decorator that tells FastAPI to call the function below when the /terms endpoint is accessed with a POST request
# status_code=201 - Returns a 201 Created status code when the term is successfully created
# note: dict - Request body containing the term data
# len(notes) - get the length of the notes list
# .update() - Updates the dictionary with the key-value pairs from another dictionary
@app.post("/terms", status_code=201)
def create_term(note: dict):
    new_note = { "id": len(notes) + 1}
    new_note.update(note)
    notes.append(new_note)
    return notes


# Create a new note using Pydantic model
# note: Note - Request body containing the note data (automatically validated by Pydantic)
# status_code=201 - Returns a 201 Created status code when the note is successfully created
# .model_dump() - converts Pydantic model to dict
@app.post("/note", status_code=201)
def create_note(note: Note):
    new_note = { "id": len(notes) + 1}
    new_note.update(note.model_dump()) 
    notes.append(new_note)
    return notes