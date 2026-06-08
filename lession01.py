inventory_stock = 100
total_revenue = 0.0


def add_stock(amount):
    """
    Hàm thêm hàng vào kho.

    Parameters:
        amount (int): Số lượng sản phẩm muốn nhập thêm.

    Returns:
        None
    """

    global inventory_stock

    inventory_stock += amount

    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def process_sale(quantity):
    """
    Hàm kiểm tra tồn kho trước khi bán hàng.

    Parameters:
        quantity (int): Số lượng khách muốn mua.

    Returns:
        bool:
            - True nếu đủ hàng
            - False nếu không đủ hàng
    """

    global inventory_stock

    if quantity > inventory_stock:
        print(
            f"Lỗi: Không đủ hàng trong kho. "
            f"Tồn kho hiện tại chỉ còn {inventory_stock}."
        )
        return False

    return True


def calculate_final_price(quantity, price):
    """
    Hàm tính tổng tiền cuối cùng của hóa đơn.

    Parameters:
        quantity (int): Số lượng sản phẩm.
        price (float): Đơn giá sản phẩm.

    Returns:
        tuple:
            subtotal
            discount
            vat
            final_total
    """

    subtotal = quantity * price

    discount = 0

    if subtotal >= 1000:
        discount = subtotal * 0.1

    after_discount = subtotal - discount

    vat = after_discount * 0.08

    final_total = after_discount + vat

    return subtotal, discount, vat, final_total


def print_report():
    """
    Hàm hiển thị báo cáo tổng quan của cửa hàng.
    """

    global inventory_stock
    global total_revenue

    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")


def main():

    global inventory_stock
    global total_revenue

    while True:

        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":

            print("\n--- NHẬP HÀNG ---")

            try:
                amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))

                if amount <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue

                add_stock(amount)

            except ValueError:
                print("Vui lòng nhập đúng kiểu dữ liệu số.")

        elif choice == "2":

            print("\n--- BÁN HÀNG ---")

            try:
                quantity = int(input("Nhập số lượng mua: "))
                price = float(input("Nhập đơn giá ($): "))

                if quantity <= 0 or price <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue

                check_stock = process_sale(quantity)

                if check_stock:

                    subtotal, discount, vat, final_total = (
                        calculate_final_price(quantity, price)
                    )

                    inventory_stock -= quantity

                    total_revenue += final_total

                    print("-> Hóa đơn chi tiết:")
                    print(f"Số lượng: {quantity} | Đơn giá: ${price}")
                    print(f"Tạm tính: ${subtotal}")
                    print(f"Giảm giá (10%): ${discount}")
                    print(f"Thuế VAT (8%): ${vat}")
                    print(f"Tổng thanh toán: ${final_total}")

                    print("Đã bán thành công!")

            except ValueError:
                print("Vui lòng nhập đúng kiểu dữ liệu số.")

        elif choice == "3":

            print_report()

        elif choice == "4":

            print("Đang lưu dữ liệu...")
            print("Thoát chương trình thành công!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1-4.")


main()