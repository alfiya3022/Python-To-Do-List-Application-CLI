'''to do list
1. add
2 .delete 
3. view
4.update
'''

print("Alfiya's TODO List")
file_name = "task.txt"
task_list = []

def show_menu():
    print("==Main Menu==")
    print("1.Add Task")
    print("2.View Task")
    print("3.Delete Task")
    print("4.Mark as done Task")
    print("5.Exit")
    print()
    
def return_to_menu():
    print()
    print("1.Do you want to return to the Main Menu?")
    print("2.Do you want to Exit?")
    print()
    my_choice = int(input("Enter you choice: "))
    
    if my_choice == 1:
        return
    if my_choice == 2:
        print("Thank you!")
        exit()
        
def save_task():
    with open(file_name,"w") as f:
        for task in task_list:
            f.write(task + "\n")
            
def load_tasks():
        with open(file_name, "r") as f:
            for line in f:
                task_list.append(line.strip())
        
def add():
    task = input("Add your To do : ")
    task_list.append(task)
    save_task()
    print(f"You've added : {task}, successfully to your TO DO List")
    return_to_menu()

def view():
    for number,task in enumerate (task_list,start = 1):
        print(f"{number} . {task}")
    return_to_menu()
    
def delete():
    for number, task in enumerate(task_list, start=1):
        print(f"{number}. {task}")
    value_index = int(input(f"Which task do you want to delete?  [1-{len(task_list)}]: ")
            ) - 1
    if value_index in range(len(task_list)):
        deleted_task = task_list.pop(value_index)
        save_task()
        print(f"Your task, {deleted_task} is deleted.")
    return_to_menu()

def mark():
    for number, task in enumerate(task_list, start=1):
        print(f"{number}. {task}")
    value_index = int(input(f" Task Completed?! :  [1-{len(task_list)}]: ")
    ) - 1 
    if task_list[value_index].endswith(" (DONE) "):
        print("==Task already completed==")
    else:
        task_list[value_index] = (
            f"{task_list[value_index]} (DONE) "
        )
        save_task()
        print("==Task marked as complete!!==")
    return_to_menu()

load_tasks()
running = True
while running:
    show_menu()
    choice = int(input("What do you want to do?"))
    print(f"You've selected : {choice}")
    
    if choice == 1:
        add()      
    elif choice == 2:
        view()
    elif choice == 3:
        delete()
    elif choice == 4:
        mark()
    elif choice == 5:
        print("Thank You!")
        exit()
    else:
        print("invalid choice")


