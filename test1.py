class Product:
    def __init__(self, name, price, category, stock, brand):
        self.name = name
        self.price = price
        self.category = category
        self.stock = stock
        self.brand = brand

    products = []

    def add_product(name, price, category, stock, brand):
        products.append(Product(name, price, category, stock, brand))
        print("محصول اضافه شد")

    def remove_product(name):
        for p in products:
            if p.name == name:
                products.remove(p)
                print("محصول حذف شد")
                return
        print("محصول پیدا نشد")

    def show_products():
        if len(products) == 0:
            print("هیچ محصولی وجود ندارد")
        for p in products:
            print(p.name, p.price, p.category, p.stock, p.brand)

s1 = Product("yalda",100,"person","yes","yoi")
s1.add_product(name, price, category, stock, brand)