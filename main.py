# class Student:
#     def __init__(self): # Parametrli Constructor,
#         print('del')

#     def salam(self)        Default Constructor,
#         print('salom')


#     def __int__(self, name, age): Parametrli Constructor,
#         self.name = name
#         self.age = age
# #
# s2 = Student()


# class Car:
#     a = 4
#     b = 5
#
#     @classmethod
#     def summa(cls):
#         return cls.a + cls.b
#
# c1 = Car()
# print(c1.summa())

#
# class Math:
#     @staticmethod
#     def add(a,b):
#         return a +b
#
#     @staticmethod
#     def summ(a: list):
#         return sum(a)
#
# ab = Math()



class Product:
    def __init__(self, title, price, year):
        self.title = title
        self.price = price
        self.year = year
        self.type = ''

class Shop:
    def __init__(self, title, phone):
        self.title = title
        self.phone = phone
        self.baza = []


    def add_water(self):
        title = input("title ")
        price = input("price ")
        year = input("year ")
        p1 = Product(title,price,year)
        p1.type = 'water'
        self.baza.append(p1)


    def add_food(self):
        title = input("title ")
        price = input("price ")
        year = input("year ")
        p1 = Product(title,price,year)
        p1.type = 'food'
        self.baza.append(p1)

    def update_shop(baza):
        if not baza:
            print("Bo'sh")
            return

        print("=== Tahrirlash uchun Telefon Raqam Kiriting ===")
        phone1 = input("Telefon Raqam kiriting: ")

        for i in baza:
            if i.phone == phone1:
                yangi_title = input("New title ")
                yangi_phone = int(input("New title "))

        baza.title = yangi_title
        baza.phone = yangi_phone

        print("Shop Tahrirlandi")

    def delete_shop(baza: list):
        if not baza:
            print("Bo'sh")
            return

        print("=== O'chirish uchun Telefon Raqam Kiriting ===")
        phone1 = input("Telefon Raqam kiriting: ")

        for i in baza:
            if i.phone == phone1:
                baza.remove(i)
                break
            print("Mufaqiyatli O'chirildi")

    def water(self):
        for item in self.baza:
            if item.type == 'water':
                print(f"title {item.title} price {item.price} type {item.type}")

    def food(self):
        for item in self.baza:
            if item.type == 'food':
                print(f"title {item.title} price {item.price} type {item.type}")

    def view_all(self):
        for item in self.baza:
            print(f"title {item.title} price {item.price} type {item.type}")

shop1 = Shop('shopp', 4456455)
shop2 = Shop('uzum', 99999)
shop3 = Shop('yandex', 87990)

baza = [shop1,shop2,shop3]

def shop_manager(shop:Shop):
    while True:
        kod = input("1. add water \n 2. add food \n 3. view all  \n 4. Update  \n 5. Delete \n 6. view Water \n 7. view Food \n 8. Exit  : " )
        if kod == "1":
            shop.add_water()
        elif kod == "2":
            shop.add_food()
        elif kod == "3":
            shop.view_all()
        elif kod == "4":
            shop.update_shop()
        elif kod == "5":
            shop.delete_shop()
        elif kod == "6":
            shop.water()
        elif kod == "7":
            shop.food()
        elif kod == "8":
            print("Siz Dasturdan chiqdingiz ")
            break
        else:
            print("Faqat (1-8) Tanlang ")


shop_manager(shop1)