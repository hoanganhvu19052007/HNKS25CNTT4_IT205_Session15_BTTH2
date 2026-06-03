atm_vault_balance = 50000000 
user_account_balance = 10000000

# Hàm in ra số dư tài khoản
def display_balances():
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")

# Hàm nạp tiền vào tài khoản
def deposit_money(amount): 
    global atm_vault_balance, user_account_balance
    print("--- NẠP TIỀN ---")
    amount = int(input("Nhập số tiền muốn nạp: "))

    # Bẫy 2 — Không cho phép nhập số âm hoặc bằng 0
    if amount <= 0:
        print("Số tiền không hợp lệ.")
        return False

    atm_vault_balance += amount
    user_account_balance += amount

    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND")
    return True

# Hàm kiểm tra điều kiện rút tiền
def check_withdrawal_rules(amount, user_balance, atm_balance):
    fee = 1100  
    total_deduction = amount + fee 

    # Kiểm tra bội số 50,000
    if amount % 50000 != 0:
        return "INVALID_MULTIPLE", fee, total_deduction

    # Kiểm tra tài khoản người dùng có đủ tiền không
    if total_deduction > user_balance:
        return "INSUFFICIENT_FUNDS", fee, total_deduction

    # Kiểm tra máy ATM có đủ tiền không
    if amount > atm_balance:
        return "ATM_OUT_OF_CASH", fee, total_deduction

    return "OK", fee, total_deduction

# Hàm xử lý giao dịch rút tiền
def execute_withdrawal(total_deduction, amount_to_dispense):
    global user_account_balance, atm_vault_balance

    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense

    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: {total_deduction - amount_to_dispense:,} VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

# Hàm rút tiền
def withdraw_money():
    print("--- RÚT TIỀN ---")
    amount = int(input("Nhập số tiền cần rút: "))

    # Không cho phép nhập số âm hoặc bằng 0
    if amount <= 0:
        print("Số tiền không hợp lệ.")
        return False

    status, fee, total_deduction = check_withdrawal_rules(
        amount, user_account_balance, atm_vault_balance
    )

    if status == "INVALID_MULTIPLE":
        print("Số tiền rút phải là bội số của 50,000.")
        return False

    if status == "INSUFFICIENT_FUNDS":
        print("Giao dịch thất bại: Số dư tài khoản không đủ.")
        return False

    if status == "ATM_OUT_OF_CASH":
        print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
        return False

    if status == "OK":
        execute_withdrawal(total_deduction, amount)
        return True

def main():
    while True:
        choice = input("""============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Kết thúc giao dịch
=====================================
Vui lòng chọn giao dịch (1-4): """)
        match choice:
            case "1":
                display_balances()
            case "2":
                deposit_money(0)
            case "3":
                withdraw_money()
            case "4":
                print("Cảm ơn quý khách đã sử dụng dịch vụ!")
                break

main()
