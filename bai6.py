while True:
    staff = int(input('số lượng nhân viên là'))
    if staff < 0:
        print('vui lòng nhập đúng')
        continue
    for i in range(staff):
        while True:
            name_staff = input(f'tên nhân viên {i+1} là').strip()
            day = int(input(f'số ngày đi làm của {name_staff} là'))
            if name_staff == '':
                print('vui lòng nhập tên')
                continue
            elif day < 0 or day > 31:
                print('số ngày từ 0-31, vui lòng nhập lại')
                continue
            break
        print(f'họ tên: ', name_staff)
        print(f'số ngày công: ', day)
        print(f'{name_staff}: ', end='')
        for j in range(day):
            print('*', end='')
        print('')
        if day == 0:
            print('nhân viên nghỉ cả tháng')
        elif day < 21:
            print('nhân viên đi làm ít')
        else:
            print('quá tốt')

    while True:
        choice = input('bạn con muốn nhập không y/n ')
        if choice in ['y', 'n']:
            break

    if choice == 'y':
        continue
    break
