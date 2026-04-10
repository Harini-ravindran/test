def to_do():
    tasks=[];
    while True:
        print("\n1.Add Tasks")
        print("2.Remove Tasks")
        print("3.Show task")
        choice=input("enter choice:")
        if choice=="1":
            task=input("enter task:")
            tasks.append(task)
            print("task added")
        elif choice=="2":
            task=input("enter task to remove:")
            if task in tasks:
                tasks.remove(task)
                print("task removed")
        elif choice=="3":
            print("your tasks:",tasks)
            for t in tasks:
                print("-",t)
        else:
            print("invalid choice")
to_do()
    