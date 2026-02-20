Mini Amazon Console Application

How to Run the Program

1.  Make sure Python 3 is installed on your computer.
2.  Open PowerShell or the VS Code terminal.
3.  Navigate to the project folder: cd Amazon
4.  Run the program: python main.py
5.  Use the menu options to register, log in, browse products, manage
    your cart, and checkout.

------------------------------------------------------------------------

Features Implemented

User System - User registration with unique username validation -
Password minimum length validation - Password hashing using hashlib -
Login authentication - Persistent user storage

Product Catalog - List all available products - Search products by
name - View product details - Stock validation before adding to cart

Cart System - Add items with quantity validation - Prevent adding more
than available stock - Remove items completely or reduce quantity -
Display subtotal and total cart value - Persistent cart storage per user

Checkout System - Re-validates stock before purchase - Deducts purchased
quantity from product stock - Generates order receipt with ID and
timestamp - Saves order history - Clears cart after checkout

Order History - View all previous orders for the logged-in user

------------------------------------------------------------------------

How Data is Stored

The application uses JSON files for persistent storage.

users.json Stores usernames and hashed passwords.

products.json Stores product ID, name, price, and stock quantity.

carts.json Stores cart data mapped to each user.

orders.json Stores order ID, username, purchased items, total cost, and
timestamp.

All data remains saved even after restarting the program.

------------------------------------------------------------------------

Known Limitations

-   Console-based interface only
-   No graphical user interface
-   JSON files are used instead of a database
-   No admin panel for managing products
