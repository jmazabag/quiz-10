from __future__ import annotations

import json
from datetime import date, datetime
from pathlib import Path

import pandas as pd
import streamlit as st


DATA_FILE = Path(__file__).with_name("todos.json")
PRIORITY_OPTIONS = ["Low", "Medium", "High"]


def load_tasks() -> list[dict]:
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")
        return []

    try:
        raw_data = json.loads(DATA_FILE.read_text(encoding="utf-8") or "[]")
    except json.JSONDecodeError:
        raw_data = []

    tasks: list[dict] = []
    for index, item in enumerate(raw_data):
        if not isinstance(item, dict):
            continue

        due_date = item.get("due_date")
        try:
            normalized_due_date = date.fromisoformat(str(due_date))
        except (TypeError, ValueError):
            normalized_due_date = date.today()

        tasks.append(
            {
                "task": str(item.get("task", "")).strip(),
                "due_date": normalized_due_date.isoformat(),
                "priority": item.get("priority", "Medium")
                if item.get("priority") in PRIORITY_OPTIONS
                else "Medium",
                "done": bool(item.get("done", False)),
                "id": int(item.get("id", index + 1)),
            }
        )

    next_id = max((task["id"] for task in tasks), default=0) + 1
    st.session_state.next_task_id = next_id
    return tasks


def save_tasks(tasks: list[dict]) -> None:
    DATA_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def ensure_session_state() -> None:
    if "tasks" not in st.session_state:
        st.session_state.tasks = load_tasks()
    if "next_task_id" not in st.session_state:
        st.session_state.next_task_id = max(
            (task["id"] for task in st.session_state.tasks), default=0
        ) + 1


def build_filtered_rows(filter_option: str) -> list[tuple[int, dict]]:
    rows = list(enumerate(st.session_state.tasks))
    if filter_option == "Active":
        return [(index, task) for index, task in rows if not task["done"]]
    if filter_option == "Completed":
        return [(index, task) for index, task in rows if task["done"]]
    return rows


def build_editor_dataframe(filtered_rows: list[tuple[int, dict]]) -> pd.DataFrame:
    display_rows = []
    for source_index, task in filtered_rows:
        task_label = f"[Completed] {task['task']}" if task["done"] else task["task"]
        display_rows.append(
            {
                "Task": task_label,
                "Due Date": datetime.fromisoformat(task["due_date"]).date(),
                "Priority": task["priority"],
                "Done": task["done"],
                "_source_index": source_index,
            }
        )

    return pd.DataFrame(display_rows)


def sync_done_updates(editor_df: pd.DataFrame) -> None:
    changed = False
    for _, row in editor_df.iterrows():
        source_index = int(row["_source_index"])
        done_value = bool(row["Done"])
        if st.session_state.tasks[source_index]["done"] != done_value:
            st.session_state.tasks[source_index]["done"] = done_value
            changed = True

    if changed:
        save_tasks(st.session_state.tasks)


def add_task(task_name: str, due_date: date, priority: str) -> None:
    clean_name = task_name.strip()
    if not clean_name:
        return

    st.session_state.tasks.append(
        {
            "task": clean_name,
            "due_date": due_date.isoformat(),
            "priority": priority,
            "done": False,
            "id": st.session_state.next_task_id,
        }
    )
    st.session_state.next_task_id += 1
    save_tasks(st.session_state.tasks)


def delete_task(source_index: int) -> None:
    del st.session_state.tasks[source_index]
    save_tasks(st.session_state.tasks)


def clear_completed_tasks() -> None:
    st.session_state.tasks = [
        task for task in st.session_state.tasks if not task["done"]
    ]
    save_tasks(st.session_state.tasks)


st.set_page_config(page_title="My To-Do List", layout="wide")
st.title("My To-Do List")
ensure_session_state()

col1, col2 = st.columns([7, 3])

with col1:
    filter_option = st.radio(
        "Filter tasks",
        options=["All", "Active", "Completed"],
        horizontal=True,
    )

    filtered_rows = build_filtered_rows(filter_option)
    editor_df = build_editor_dataframe(filtered_rows)

    edited_df = st.data_editor(
        editor_df,
        hide_index=True,
        use_container_width=True,
        disabled=["Task", "Due Date", "Priority", "_source_index"],
        column_config={
            "Task": st.column_config.TextColumn("Task"),
            "Due Date": st.column_config.DateColumn("Due Date", format="YYYY-MM-DD"),
            "Priority": st.column_config.TextColumn("Priority"),
            "Done": st.column_config.CheckboxColumn("Done"),
            "_source_index": None,
        },
        key="todo_editor",
    )

    if not edited_df.empty:
        sync_done_updates(edited_df)

    if filtered_rows:
        for row_number, (source_index, task) in enumerate(filtered_rows, start=1):
            label = f"Delete row {row_number}"
            if st.button(label, key=f"delete_{task['id']}"):
                delete_task(source_index)
                st.rerun()

    if st.button("Clear Completed", use_container_width=True):
        clear_completed_tasks()
        st.rerun()

with col2:
    st.subheader("Add a Task")
    task_name = st.text_input("Task name")
    due_date = st.date_input("Due date", value=date.today())
    priority = st.selectbox("Priority", PRIORITY_OPTIONS)

    if st.button("Add Task", use_container_width=True):
        before_count = len(st.session_state.tasks)
        add_task(task_name, due_date, priority)
        if len(st.session_state.tasks) != before_count:
            st.rerun()
