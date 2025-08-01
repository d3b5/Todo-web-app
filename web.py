import streamlit as st
import functions

todos = functions.read_todos()

def add_todo():
    todo = st.session_state["new_task"]+"\n"
    todos.append(todo)
    functions.write_todos(todos)

st.title("Debu's Todo Web App")
st.subheader("Tips:")
st.write("1. Write your tasks and enter them in the input box.")
st.write("2. Click on a completed task to remove it.")

for index,todo in enumerate(todos):
    checkbox = st.checkbox(todo,key=todo)
    if checkbox:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="Enter task:",placeholder="What would you like to do today?",key="new_task",on_change=add_todo)