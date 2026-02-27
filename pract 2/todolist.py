todo_list = []
while True:


  if not todo_list:
    print("Your ToDo list is empty")
  else:
    print("List is not empty")
    index = 1
    for task in todo_list:
      print(f"{index}. {task}")
      index += 1

  print("Options")
  print("1) Add Task")
  print("2) Remove Task")
  print("3) quit")
  choice = input("Enter your choice(1/2/3): ")
  if choice == "1":
    print("Adding task")
    new_task = input("Enter task: ")
    todo_list.append(new_task)
    print(f"Task '{new_task}' added to ToDo list")
  elif choice == "2":
    if not todo_list:
      print("It's empty")
    else:
      todo_list.pop()
  elif choice == "3":
    print("Quitting")
    break
