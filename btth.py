branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]
while True:
    choice = input('''
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4): ''')
    if choice == '1':
        total_revenues = 0
        print('--- BÁO CÁO DOANH THU TỔNG HỢP ---')
        print('Tên cơ sở               | Doanh Thu    | Trạng Thái')
        print('----------------------------------------------------')
        for i, branch in enumerate(branch_names):
            print(f'{branch:<24}| {daily_revenues[i]:<13}| {'Đạt' if target_achieved[i] else 'Không Đạt'}')
            total_revenues += daily_revenues[i]
        print(f'=> TỔNG DOANH THU TOÀN VÙNG: {total_revenues} VND')
    elif choice == '2':
        highest_revernue = daily_revenues[0]
        highest_branch = 0
        lowest_revernue = daily_revenues[0]
        lowest_branch = 0
        for i, revernue in enumerate(daily_revenues):
            if revernue > highest_revernue:
                highest_revernue = revernue
                highest_branch = i
            elif revernue < lowest_revernue:
                lowest_revernue = revernue
                lowest_branch = i
        print('--- THỐNG KÊ CƠ SỞ NỔI BẬT ---')
        print(f'Cơ sở có doanh thu CAO NHẤT: {branch_names[highest_branch]} ({highest_revernue} VND)')
        print(f'Cơ sở có doanh thu THẤP NHẤT: {branch_names[lowest_branch]} ({lowest_revernue} VND)')
    elif choice == '3':
        failed_branches = []
        for i, branch in enumerate(branch_names):
            if not(target_achieved[i]):
                failed_branches.append(branch)
        print('--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---')
        print(failed_branches)
    elif choice == '4':
        print('Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!')
        break
    else:
        print('[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại từ số 1 đến 4!')