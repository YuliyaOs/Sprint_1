new_tasks = ['task_001', 'task_011', 'task_007', 'task_015', 'task_005']
completed_tasks = ['task_002', 'task_012', 'task_006']

# 1. Перенос задачи task_005 из new_tasks в completed_tasks
i = new_tasks.index('task_005')
completed_tasks.append(new_tasks.pop(i))

# 2. Удаление task_007 из new_tasks
new_tasks.remove('task_007')

# 3. Вывод на экран последней задачи из списка new_tasks
print(new_tasks[-1])
