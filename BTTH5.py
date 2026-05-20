is_check = True
customer = 1
total_amount = 0
count_order = 0
large_bill=0
while is_check : 
    print(f"Khách hàng {customer}")
    order_value = float(input("Gía trị hóa đơn  : "))
    total_amount+= order_value 
    count_order +=1
    if order_value >= 1000000 : 
        large_bill +=1

    want_to_continue= input("Bạn có muốn tiếp tục không ? (C/K): ").strip().lower()
    while want_to_continue != "k" and want_to_continue!="c":
        print("Lựa chọn không hợp lệ!!!")
        want_to_continue= input("Bạn có muốn tiếp tục không ? (C/K): ").strip().lower()

    if want_to_continue =="c" : 
        is_check = True 
        customer += 1
    else :
        print("\n--- Báo cáo doanh thu cuối ngày ----")
        print(f"Tổng hóa đơn đã xử lí : {count_order}")
        print(f"Tổng doanh thu ngày hôm nay : {total_amount}")
        print(f"Tổng hóa đơn lớn (>= 1000000) : {large_bill}")
        print(f"Tỷ lệ hóa đơn lớn đạt : {(large_bill/count_order)*100} %")
        is_check = False
