def task():
    tasks = [] #empty list
    print("-----TASK MANAGEMENT------")

    total_task = int(input("Enter how many task you want to add = "))
    for i in range(1, total_task+1):
        task_name = input(f"Enter task {i} = ")  #enter task 1
        tasks.append(task_name)

    print(f"Today's tasks are\n{tasks}")
    while True:
        opetation = int(input("Enter \n1-Add\n2-Update\n3-Delete\n4-View\n5-Exit/Stop \nChoose the one option: "))
        if opetation == 1:
            add = input("Enter task you want to add = ")
            tasks.append(add)
            print(f"Task {add} has been successfully added...")
            
        elif opetation == 2:
            updated_val = input("Enter the task name you want to update = ")
            if updated_val in tasks:
                up = input("Enter new task = ")
                ind = tasks.index(updated_val)
                tasks[ind] = up
                print(f"Updated task {up}")

        elif opetation == 3:
            del_val = input("Enter the task name you want to delete = ")
            if del_val in tasks:
                ind = tasks.index(del_val)
                del tasks[ind]
                print(f"Task {del_val} has been deleted...")

        elif opetation == 4:
            print(f"Total tasks = {tasks}")

        elif opetation == 5:
            print("Closing the program...")
            break

        else:
            print("Invalid Input")

task()