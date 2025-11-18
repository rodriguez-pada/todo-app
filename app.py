# Improved TODO App (to be enhanced further)
# Will add color coding, notifications, edit mode, filters, dark mode, etc.

import streamlit as st
import json
import os
from datetime import datetime, date

DATA_FILE = "/app-data/todos.json"
os.makedirs("/app-data", exist_ok=True)

if os.path.exists(DATA_FILE):
    with open(DATA_FILE, "r") as f:
        todos = json.load(f)
else:
    todos = []

st.set_page_config(page_title="Enhanced TODO App", page_icon="📝", layout="centered")

st.markdown("""
    <style>
    .todo-card {
        padding: 15px;
        border-radius: 10px;
        background-color: #f7f7f9;
        margin-bottom: 10px;
        border: 1px solid #ddd;
    }
    .todo-title {
        font-size: 18px;
        font-weight: 600;
    }
    .todo-dates {
        font-size: 13px;
        color: #666;
    }
    </style>
""", unsafe_allow_html=True)

st.title("📝 Enhanced TODO App v2")

with st.form("add_todo_form"):
    st.subheader("Add a new TODO")
    title = st.text_input("Title", placeholder="Enter a task...")
    due_date = st.date_input("Due date", value=date.today())
    submitted = st.form_submit_button("Add")

    if submitted:
        if title.strip():
            todos.append({
                "title": title,
                "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "due": str(due_date),
                "done": False
            })
            with open(DATA_FILE, "w") as f:
                json.dump(todos, f, indent=4)
            st.rerun()
        else:
            st.warning("Please enter a task title.")

st.subheader("📌 Your TODOs")

if len(todos) == 0:
    st.info("No TODOs yet. Add one above! 😊")

for index, todo in enumerate(todos):
    with st.container():
        st.markdown(f"""
            <div class="todo-card">
                <div class="todo-title">{todo['title']}</div>
                <div class="todo-dates">
                    <b>Created:</b> {todo['created']}  <br>
                    <b>Due:</b> {todo['due']}
                </div>
            </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns([1, 6])

        if col1.button("🗑️", key=f"delete_{index}"):
            todos.pop(index)
            with open(DATA_FILE, "w") as f:
                json.dump(todos, f, indent=4)
            st.rerun()
