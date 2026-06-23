class MovieTicket:
    def __init__(self, id, customer_name, movie_name, ticket_price, quantity, discount):
        self.id = id
        self.customer_name = customer_name
        self.movie_name = movie_name
        self.ticket_price = ticket_price
        self.quantity = quantity
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ''

        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        self.total_revenue = self.ticket_price * self.quantity - self.discount

        if self.total_revenue < 0:
            self.total_revenue = 0

    def classify_revenue(self):
        if self.total_revenue < 200000:
            self.revenue_type = 'Thấp'
        elif self.total_revenue < 500000:
            self.revenue_type = 'Trung bình'
        elif self.total_revenue < 1000000:
            self.revenue_type = 'Cao'
        else:
            self.revenue_type = 'Rất cao'


class MovieTicketManager:
    def __init__(self):
        self.tickets = []

    def find_by_id(self, id):
        for ticket in self.tickets:
            if ticket.id == id:
                return ticket
        return None

    def show_all(self):
        if not self.tickets:
            print("Danh sách vé xem phim đang rỗng!")
            return

        print(
            f'{"Mã vé":<10}'
            f'{"Khách hàng":<20}'
            f'{"Tên phim":<20}'
            f'{"Giá vé":<15}'
            f'{"SL":<10}'
            f'{"Giảm giá":<15}'
            f'{"Doanh thu":<15}'
            f'{"Phân loại"}'
        )

        for t in self.tickets:
            print(
                f'{t.id:<10}'
                f'{t.customer_name:<20}'
                f'{t.movie_name:<20}'
                f'{t.ticket_price:<15,.0f}'
                f'{t.quantity:<10}'
                f'{t.discount:<15,.0f}'
                f'{t.total_revenue:<15,.0f}'
                f'{t.revenue_type}'
            )

    def add_ticket(self):
        print("\n===== THÊM VÉ MỚI =====")

        while True:
            id = input("Nhập mã vé: ").strip()

            if id == "":
                print("Mã vé không được để trống!")
                continue

            if self.find_by_id(id):
                print("Mã vé đã tồn tại!")
                continue

            break

        customer_name = input("Nhập tên khách hàng: ").strip()
        movie_name = input("Nhập tên phim: ").strip()

        while True:
            try:
                ticket_price = int(input("Nhập giá vé: "))
                if ticket_price < 0:
                    print("Giá vé phải >= 0!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số!")

        while True:
            try:
                quantity = int(input("Nhập số lượng vé: "))
                if quantity < 1 or quantity > 100:
                    print("Số lượng từ 1 đến 100!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số!")

        while True:
            try:
                discount = int(input("Nhập giảm giá: "))
                if discount < 0:
                    print("Giảm giá phải >= 0!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số!")

        ticket = MovieTicket(
            id,
            customer_name,
            movie_name,
            ticket_price,
            quantity,
            discount
        )

        self.tickets.append(ticket)

        print("Thêm vé thành công!")

    def update_ticket(self):
        id = input("Nhập mã vé cần cập nhật: ").strip()

        ticket = self.find_by_id(id)

        if ticket is None:
            print("Không tìm thấy vé!")
            return

        while True:
            try:
                ticket_price = int(input("Nhập giá vé mới: "))
                if ticket_price < 0:
                    print("Giá vé phải >= 0!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số!")

        while True:
            try:
                quantity = int(input("Nhập số lượng mới: "))
                if quantity < 1 or quantity > 100:
                    print("Số lượng từ 1 đến 100!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số!")

        while True:
            try:
                discount = int(input("Nhập giảm giá mới: "))
                if discount < 0:
                    print("Giảm giá phải >= 0!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số!")

        ticket.ticket_price = ticket_price
        ticket.quantity = quantity
        ticket.discount = discount

        ticket.calculate_revenue()
        ticket.classify_revenue()

        print("Cập nhật vé xem phim thành công!")

    def delete_ticket(self):
        id = input("Nhập mã vé cần xóa: ").strip()

        ticket = self.find_by_id(id)

        if ticket is None:
            print("Không tìm thấy vé!")
            return

        confirm = input("Bạn có chắc muốn xóa? (Y/N): ").strip().upper()

        if confirm == "Y":
            self.tickets.remove(ticket)
            print("Xóa thành công!")
        else:
            print("Đã hủy thao tác!")

    # def search_ticket(self):

def menu():
    print("\n============= MENU ==============")
    print("1. Hiển thị danh sách vé")
    print("2. Thêm vé phim mới")
    print("3. Cập nhật vé xem phim")
    print("4. Xóa vé xem phim")
    print("5. Tìm kiếm vé xem phim")
    print("6. Thoát")
    print("===================================")

def main():
    manager = MovieTicketManager()

    while True:
        menu()

        choice = input("Nhập lựa chọn: ")

        match choice:
            case "1":
                manager.show_all()

            case "2":
                manager.add_ticket()

            case "3":
                manager.update_ticket()

            case "4":
                manager.delete_ticket()

            case "5":
                print('')
                
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé xem phim!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()

 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 

 
 
 
 
 
 
 
 
 
    