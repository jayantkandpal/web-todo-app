import streamlit as st
import todoFunctions

todos = todoFunctions.get_todos()

def add_todo():
    new_todo = st.session_state["new_todo"] + '\n'
    if len(new_todo) > 0 and not new_todo.isspace():
        todos.append(new_todo)
        todoFunctions.write_todos(todos)

st.title("todo-app")
st.subheader("This is a todo app")
st.write("List your todos here")

for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        todoFunctions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="Todo", placeholder='Add new todo...',
              on_change=add_todo, key='new_todo')
