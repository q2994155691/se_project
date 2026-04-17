from flask import Flask, jsonify, render_template, request

from storage import TaskStore


def create_app(data_path: str = "tasks.json") -> Flask:
    app = Flask(__name__)
    store = TaskStore(data_path)

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/api/tasks")
    def list_tasks():
        return jsonify(store.list_tasks())

    @app.post("/api/tasks")
    def create_task():
        payload = request.get_json(silent=True) or {}
        try:
            task = store.add(
                title=payload.get("title", ""),
                due_date=payload.get("due_date"),
            )
        except ValueError as e:
            return jsonify({"error": str(e)}), 400
        return jsonify(task), 201

    @app.patch("/api/tasks/<int:task_id>")
    def update_task(task_id: int):
        payload = request.get_json(silent=True) or {}
        try:
            task = store.update(task_id, **payload)
        except KeyError:
            return jsonify({"error": "not found"}), 404
        return jsonify(task)

    @app.delete("/api/tasks/<int:task_id>")
    def delete_task(task_id: int):
        try:
            store.delete(task_id)
        except KeyError:
            return jsonify({"error": "not found"}), 404
        return "", 204

    return app


if __name__ == "__main__":
    create_app().run(debug=True, host="127.0.0.1", port=5000)
