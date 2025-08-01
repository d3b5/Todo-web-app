FILENAME = "todo_list.txt"

def read_todos(filepath=FILENAME):
    with open(filepath, "r") as file:
        todos = file.readlines()
    return todos
def write_todos(todos, filepath=FILENAME):
    with open(filepath, "w") as file:
        file.writelines(todos)