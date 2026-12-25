def join(connection, task_id, user_id):
    cursor = connection.execute('''
        INSERT INTO workers(task_id, user_id)
        SELECT id, ? FROM tasks WHERE id = ? AND status = 'open'
        ON CONFLICT(task_id, user_id) DO NOTHING
    ''', (user_id, task_id))
    if cursor.rowcount:
        return True
    if not connection.execute(
        "SELECT 1 FROM tasks WHERE id = ? AND status = 'open'", (task_id,)
    ).fetchone():
        raise ValueError("Task unavailable")
    return False
