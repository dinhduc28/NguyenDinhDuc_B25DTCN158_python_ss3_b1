total_budget=0
for emloyee_number in range(1,4):
    print('đang sử lý nhân viên số:',emloyee_number)
    salary=int(input('lương: '))

    total_budget=total_budget+salary

    print("tổng ngân sách:",total_budget)