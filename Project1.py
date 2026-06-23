tasks = []
while True:
    print("\n --- To-Do List ---")
    print("1. Add Task")
    print("2. View Task")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Pick an Option  ")
    if choice == "1":
        task = input("Enter new task:  ")
        tasks.append(task)
        print(f"Added: {task}")

    elif choice == "2":
        print("\nYour tasks:  ")
        if not tasks:
            print("No tasks yet")
        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")

    elif choice == "3":
        if not tasks:
            print("No Tasks yet")
    
        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {tasks}")
            try:
                task_num = int(input("Enter task number to remove: "))    
                if 1 <= task_num <= len(tasks):
                    removed = tasks.pop(task_num -1)
                    print(f"Removed: {removed}")
                else:
                    print("invalid task number.") 
            except ValueError:
                print("Enter a number.")

    elif choice == "4":
        print("GOODBYE!!!!")
        break
    else:
        print("Choose options 1,2,3 or 4")


        


