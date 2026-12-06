"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            try:
                count = int(input("Số giao dịch: ").strip())
                if count < 0:
                    raise ValueError("Số giao dịch phải là số nguyên không âm")
                for tx_id, content, amount in latest_first(txs, count):
                    print(f"{tx_id} | {content} | {money(amount)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            content = input("Nội dung: ")
            amount_text = input("Số tiền (âm là tiền ra): ")
            try:
                transaction = add_tx(txs, content, amount_text)
                print(f"Đã ghi {transaction[0]}: {money(transaction[2])}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                count = int(input("Số phần tử (1-100): ").strip())
                if not 1 <= count <= 100:
                    raise ValueError
                print("số phần tử | getsizeof (byte)")
                for length, size in capacity_steps(count):
                    print(f"{length} | {size}")
            except ValueError:
                print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
        elif choice == "4":
            print("n | insert(0) (ms) | đọc từ cuối (ms)")
            for n, slow_ms, fast_ms in benchmark(SIZES):
                print(f"{n} | {slow_ms:.2f} | {fast_ms:.2f}")
        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng MB Bank!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
