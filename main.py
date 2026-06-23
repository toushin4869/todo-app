tasks = []

while True:
    task = input("追加するタスクを入力してください（終了はexit）: ")

    if task == "exit":
        break

    tasks.append(task)

print("\n登録されたタスク")

for i, task in enumerate(tasks, start=1):
    print(f"{i}. {task}")