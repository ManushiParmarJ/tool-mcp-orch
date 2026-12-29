from mcp.server.fastmcp import FastMCP
from app.database.db import get_connection,initialize_db

mcp=FastMCP("mcp server started heeehh")

initialize_db()

@mcp.tool()
def add_task(title : str)-> str:
    """Add a new task to the task manager"""
    with get_connection() as conn:

        conn.execute("INSERT INTO tasks (title) VALUES (?)",
            (title,))
    return f"Task added: {title}"

@mcp.tool()
def list_tasks(status: str = "all") -> list:
    """List tasks by status: pending, completed or all."""

    if status not in ("pending", "completed", "all"):
        raise ValueError("Invalid task status")

    with get_connection() as conn:

        if status == "all":
            rows = conn.execute(
                "SELECT id, title, status FROM tasks"
            ).fetchall()

        else:
            rows = conn.execute(
                "SELECT id, title, status FROM tasks WHERE status=?",
                (status,)
            ).fetchall()

    return [
        {"id": r[0], "title": r[1], "status": r[2]}
        for r in rows
    ]


@mcp.tool()
def complete_task(task_id: int) -> str:
    """Mark a task as completed using its ID."""

    with get_connection() as conn:

        cursor = conn.execute(
            "UPDATE tasks SET status='completed' WHERE id=?",
            (task_id,)
        )

        if cursor.rowcount == 0:
            return "Task not found."

    return f"Task {task_id} completed."


@mcp.tool()
def add_note(title: str, content: str) -> str:
    """Save a note with its title and content."""

    with get_connection() as conn:

        conn.execute(
            "INSERT INTO notes (title, content) VALUES (?, ?)",
            (title, content)
        )

    return f"Note saved: {title}"


@mcp.tool()
def search_notes(keyword: str) -> list:
    """Search saved notes using a keyword."""

    with get_connection() as conn:

        rows = conn.execute(
            """
            SELECT id, title, content
            FROM notes
            WHERE title LIKE ? OR content LIKE ?
            """,
            (f"%{keyword}%", f"%{keyword}%")
        ).fetchall()

    return [
        {"id": r[0], "title": r[1], "content": r[2]}
        for r in rows
    ]

@mcp.tool()
def delete_task(task_id: int) -> str:
    """Delete a task permanently using its ID."""

    with get_connection() as conn:

        cursor = conn.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )

        if cursor.rowcount == 0:
            return f"Task with ID {task_id} not found."

    return f"Task {task_id} deleted successfully."

if __name__ == "__main__":
    mcp.run(transport="stdio")