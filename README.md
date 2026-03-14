# Smart E-Commerce Checkout Flow (Microservices)

This project demonstrates an **End-to-End Smart E-Commerce Checkout System** using **Microservices Architecture**, **RabbitMQ messaging**, and **MySQL database**.

The system simulates a real-world checkout pipeline similar to Amazon or Flipkart.

---

# Tech Stack

* Python (Flask)
* MySQL
* RabbitMQ
* Docker
* Postman

---

# Microservices

| Service            | Port | Description                |
| ------------------ | ---- | -------------------------- |
| Inventory Service  | 5001 | Manage product inventory   |
| Cart Service       | 5002 | Add products to cart       |
| Discount Service   | 5003 | Apply discount codes       |
| Payment Service    | 5004 | Process payment            |
| Inventory Consumer | —    | Listens to RabbitMQ events |

---

# System Architecture

Postman → Inventory → Cart → Discount → Payment → RabbitMQ → Inventory Consumer → MySQL

---

# Project Structure

```
ecommerce-checkout
│
├ inventory_service.py
├ cart_service.py
├ discount_service.py
├ payment_service.py
├ inventory_consumer.py
├ README.md
└ screenshots
   ├ servie_add.png
   ├ service-view.png
   ├ cart_add.png
   ├ cart_view.png
   ├ add_discount.png
   └ payment_with.discount.png
```

---

# 1 Add Product to Inventory

POST /inventory

```
http://localhost:5001/inventory
```

Body:

```json
{
"name":"Laptop",
"price":50000,
"quantity":10
}
```

### Screenshot

![Add Product](screenshots/servie_add.png)

---

# 2 View Inventory

GET /inventory

```
http://localhost:5001/inventory
```

### Screenshot

![Inventory List](screenshots/service-view.png)

---

# 3 Add Product to Cart

POST /cart

```
http://localhost:5002/cart
```

Body:

```json
{
"product_id":1,
"quantity":2
}
```

### Screenshot

![Cart Add](screenshots/cart_add.png)

---

# 4 View Cart

GET /cart

```
http://localhost:5002/cart
```

### Screenshot

![Cart View](screenshots/cart_view.png)

---

# 5 Apply Discount

POST /discount

```
http://localhost:5003/discount
```

Body:

```json
{
"total":100000,
"code":"NEWYEAR"
}
```

### Screenshot

![Discount](screenshots/add_discount.png)

---

# 6 Process Payment

POST /pay

```
http://localhost:5004/pay
```

Body:

```json
{
"product_id":1,
"quantity":2
}
```

### Screenshot

![Payment](screenshots/payment_with.discount.png)

---

# RabbitMQ Queue

Queue used:

```
payment_processed
```

RabbitMQ Dashboard

```
http://localhost:15672
```

Login

```
guest / guest
```

---

# Run the Project

Start each service in separate terminals.

```
python inventory_service.py
python cart_service.py
python discount_service.py
python payment_service.py
python inventory_consumer.py
```

---

# Author

Muhammed Shan S
MCA Student
