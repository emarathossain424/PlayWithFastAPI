print("Hello from Python!")

term = "variable"
print(f"Today : {term}")

learned = False
definition = None

if learned:
    print(f"Definition: {definition}")
else:
    print("Still learning")


tags = ["python", "fastapi", "tutorial"]
tags.append("learning")

print(f"Number of tags: {len(tags)}")
print("learning" in tags)

note = {
    "title": "My Note",
    "content": "This is my note",
    "tags": tags
}

print(note["title"])