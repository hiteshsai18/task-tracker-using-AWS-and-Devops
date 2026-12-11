from flask import Flask, jsonify, request

app = Flask(__name__)
tasks = []

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/tasks")
def list_tasks():
    return jsonify(tasks)

@app.post("/tasks")
def add_task():
    task = {"id": len(tasks) + 1, "title": request.json["title"]}
    tasks.append(task)
    return jsonify(task), 201

if __name__ == "__main__":
    app.run(debug=True)