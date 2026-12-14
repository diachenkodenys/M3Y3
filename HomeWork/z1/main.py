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
        print("\n 6.Середній чек замовлення")
        print("\n 7.Найбільш популярна категорія товарів")
        print("\n 8.Загальна кількість товарів кожної категорії")
        print("\n 9.Оновлення цін")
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
        elif choice ==6:
            #product_id = input("ІД продукту")
            #cursor.execute("""
            #SELECT * FROM orders
            #WHERE orders.order_id=product_id
            #""")
            pass
        elif choice==7:
            cursor.execute("""
            SELECT orders.product_id,products.name,products.category
            FROM orders 
            INNER JOIN products ON
            orders.product_id=products.product_id
          """)
            res=cursor.fetchall()
            category_dict={}
            for obj in res:
                if obj[2] not in category_dict:
                    category_dict[obj[2]]=1
                else:
                    category_dict[obj[2]]+=1

            popular=None
            n=0
            tied=[0]
            for obj in category_dict:
                if category_dict[obj]>n:
                    popular=obj
                    n=category_dict[obj]
                    tied=[n]
                if category_dict[obj]==n:
                    tied.append(obj)
            tied.pop(0)
            if tied==[0]:print("Найпопулярніша категорія це:",popular)

            else :print("Найпопулярніша категорія це:",str(tied).replace("[","").replace("]","").replace("\'"," ").replace(",","і"))
        elif choice==8:
            cursor.execute("""
                        SELECT orders.product_id,products.name,products.category
                        FROM orders 
                        INNER JOIN products ON
                        orders.product_id=products.product_id
                      """)
            res = cursor.fetchall()

            number_dict = {}
            for obj in res:
                if obj[2] not in number_dict:
                    number_dict[obj[2]] = 1
                else:
                    number_dict[obj[2]] += 1

            for i in number_dict:
                print(i,":",number_dict[i],"Товарів")
        elif choice == 9:
            category = input("Введіть категорію товарів: ")

            percent = float(input(
                "На скільки відсотків змінити ціну? "
                "(для збільшення введіть позитивне число, "
                "для зменшення - від'ємне): "
            ))

            coefficient = 1 + percent / 100

            cursor.execute("""
                        UPDATE products
                        SET price = price * ?
                        WHERE category = ?
                    """, (coefficient, category))

            conn.commit()

            print(
                f"Ціни в категорії '{category}' "
                f"успішно змінено на {percent}%"
            )
        elif choice==10:
            break
    cursor.close()

main()