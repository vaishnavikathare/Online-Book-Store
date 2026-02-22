import tkinter as tk
from tkinter import messagebox

# Initialize the cart as an empty list
cart = []

def add_to_cart(book_name, book_price):
    # Check if the book already exists in the cart
    for item in cart:
        if item['name'] == book_name:
            item['quantity'] += 1  # Update quantity if the book is already in the cart
            messagebox.showinfo("Updated Cart", f"Another copy of {book_name} has been added to your cart!")
            return

    # Add new book to cart if not already present
    cart.append({"name": book_name, "price": book_price, "quantity": 1})
    messagebox.showinfo("Added to Cart", f"{book_name} has been added to your cart!")

# Create the main window
root = tk.Tk()

# Create a frame for displaying book details (replace with your actual book display setup)
book_display_frame = tk.Frame(root)
book_display_frame.pack()

# Example book details
book_name = "The Great Gatsby"
price = 10.99

# Add button to frame that calls add_to_cart when clicked
tk.Button(book_display_frame, text="Add to Cart", command=lambda: add_to_cart(book_name, price)).pack(pady=5)

# Run the GUI loop
root.mainloop()
