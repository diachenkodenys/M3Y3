import  sqlite3 as sql
from itertools import product
from random import choice

from unicodedata import category


def main():
    conn=sql.connect("online-shop.db")
    cursor= conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL
);
""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers ( 
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE );
""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders ( 
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    order_date DATE NOT NULL, 
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id), 
    FOREIGN KEY (product_id) REFERENCES products(product_id) );
    """)
    while True:
        print("\n 1.Додати товар")
        print("\n 2.Додати Клієнта")
        print("\n 3.Додати Замовлення")
        print("\n 4.Сумарний обсяг продажів")
        print("\n 5.Кількість замовлень на кожного клієнта:")
        print("\n 10.Вийти")

        choice=int(input("Обиріть число для виконання дії:"))
        if choice ==1:
            name=input("Назва товару: ")
            category = input("Категорія :")
            price = input("Ціна: ")


            cursor.execute(
                "INSERT INTO products (name,category,price) VALUES (?,?,?) ",
                (name,category,price)
                           )
            print("Товар додано успішно")
            conn.commit()
        elif choice==2:
            first_name = input("Ім´я клієнта: ")
            last_name = input("Призвіще клієнта: ")
            email = input("Email клієнта: ")

            cursor.execute("INSERT INTO customers (first_name,last_name,email) VALUES (?,?,?)",(first_name,last_name,email))

            conn.commit()
            print("Клієнта успішно додано")
        elif choice==3:
            customer_id=input("ІД клієнту")
            product_id=input("ІД продукту")
            quantity =input("Кількість")
            order_date=input("Дата замовлення (YYYY-MM-DD)")

            cursor.execute("INSERT INTO orders (customer_id,product_id,quantity,order_date) VALUES (?,?,?,?)",
                           (customer_id,product_id,quantity,order_date))
            conn.commit()
            print("Замовлення успішно додано")
        elif choice==4:
            cursor.execute("""
                SELECT SUM(orders.quantity * products.price)
                FROM orders
                INNER JOIN products
                ON orders.product_id = products.product_id
            """)
            res=cursor.fetchall()
            print(f"Сумарний обсяг продажів ",res[0][0])
        elif choice==5:
            cursor.execute("""
            SELECT customers.first_name,customers.last_name ,SUM(orders.quantity)
            FROM customers
            INNER JOIN orders ON
            customers.customer_id =orders.customer_id
            GROUP BY customers.customer_id
            """)
            res = cursor.fetchall()
            print(f"Кількість замовлень на кожного клієнта:")
            for obj in res:
                print(obj[0], obj[1], obj[2])
        elif choice==10:
            break
    cursor.close()

main()