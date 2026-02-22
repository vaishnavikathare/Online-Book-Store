import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import hashlib

# Payment feature
def open_payment_window():
    payment_window = tk.Toplevel(root)
    payment_window.title("Payment")
    payment_window.geometry("400x400")

    tk.Label(payment_window, text="Payment Details", font=("Arial", 20, "bold")).pack(pady=10)

    tk.Label(payment_window, text="Card Number:", font=("Arial", 14)).pack(anchor="w", padx=20, pady=5)
    card_number_entry = tk.Entry(payment_window, width=30, font=("Arial", 12))
    card_number_entry.pack(padx=20)

    tk.Label(payment_window, text="Expiry Date (MM/YY):", font=("Arial", 14)).pack(anchor="w", padx=20, pady=5)
    expiry_date_entry = tk.Entry(payment_window, width=30, font=("Arial", 12))
    expiry_date_entry.pack(padx=20)

    tk.Label(payment_window, text="CVV:", font=("Arial", 14)).pack(anchor="w", padx=20, pady=5)
    cvv_entry = tk.Entry(payment_window, width=30, font=("Arial", 12))
    cvv_entry.pack(padx=20)

    tk.Label(payment_window, text="Billing Address:", font=("Arial", 14)).pack(anchor="w", padx=20, pady=5)
    billing_address_entry = tk.Entry(payment_window, width=30, font=("Arial", 12))
    billing_address_entry.pack(padx=20)

    def process_payment():
        # In a real system, integrate with a payment gateway here
        card_number = card_number_entry.get()
        expiry_date = expiry_date_entry.get()
        cvv = cvv_entry.get()
        billing_address = billing_address_entry.get()

        # Validate if all fields are filled
        if card_number and expiry_date and cvv and billing_address:
            messagebox.showinfo("Payment Successful", f"Payment of ₹{calculate_total_price()} has been processed successfully!")
            clear_cart()  # After payment, clear the cart
            payment_window.destroy()  # Close the payment window
        else:
            messagebox.showerror("Payment Failed", "Please fill all the payment details.")

    tk.Button(payment_window, text="Pay Now", font=("Arial", 14), bg="green", fg="white", command=process_payment).pack(pady=20)

# Calculate the total price of items in the cart
def calculate_total_price():
    return sum(item["price"] * item["quantity"] for item in cart)

# Main window setup
root = tk.Tk()
root.title("Transaction Of Old Books")
root.geometry("1200x800")
root.configure(bg="white")

# Initialize cart
cart = []

# Add a checkout button
def checkout():
    if not cart:
        messagebox.showinfo("Checkout", "Your cart is empty!")
        return
    total_price = calculate_total_price()
    messagebox.showinfo("Checkout", f"Total Amount: ₹{total_price:.2f}\nProceeding to payment...")
    open_payment_window()  # Open payment window when the user clicks checkout

# Catalog frame
catalog_frame = tk.Frame(root, bg="white")
catalog_frame.pack(fill="both", expand=True)

# Example book data (you can expand this)
books = [
    ("JEE Main Mathematics", "images/jee.jpg", 430.00),
    ("MahaBharata", "images/maha.jpg", 600.00),
    ("Chemistry 11th Part 1", "images/chem1.jpg", 140.00),
    ("Oxford Dictionary", "images/dic.jpg", 400.00),
]

# Display books
for book in books:
    book_name, image_path, price = book
    book_display_frame = tk.Frame(catalog_frame, bg="white")
    book_display_frame.pack(side="left", padx=25)
    
    try:
        img = Image.open(image_path)
        img = img.resize((170, 220))
        img = ImageTk.PhotoImage(img)
    except Exception as e:
        print(f"Error loading image {image_path}: {e}")
        img = None

    if img:
        img_label = tk.Label(book_display_frame, image=img, bg="white")
        img_label.image = img
        img_label.pack()
    
    tk.Label(book_display_frame, text=book_name, font=("Arial", 15, "bold"), bg="white").pack()
    tk.Label(book_display_frame, text=f" ₹{price:.2f}", font=("Arial", 12), bg="white").pack()
    
    # Button to add book to cart
    def add_to_cart(book_name, book_price):
        cart.append({"name": book_name, "price": book_price, "quantity": 1})
        messagebox.showinfo("Added to Cart", f"{book_name} has been added to your cart!")

    tk.Button(book_display_frame, text="Add to Cart", command=lambda: add_to_cart(book_name, price)).pack(pady=5)

# Checkout button to view cart and proceed to payment
checkout_button = tk.Button(root, text="Checkout", font=("Arial", 14), bg="green", fg="white", command=checkout)
checkout_button.pack(pady=20)

# Run the application
root.mainloop()
