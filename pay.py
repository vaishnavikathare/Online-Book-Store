import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import qrcode

# Payment feature
def open_payment_window():
    payment_window = tk.Toplevel(root)
    payment_window.title("Payment")
    payment_window.geometry("400x400")

    tk.Label(payment_window, text="Payment Details", font=("Arial", 20, "bold")).pack(pady=10)

    # Payment options
    payment_option_var = tk.StringVar(value="qr_code")
    
    def show_qr_code_payment():
        qr_code_label.pack_forget()  # Hide Cash on Delivery option
        qr_code_canvas.pack(pady=20)  # Show QR code

    def show_cash_on_delivery():
        qr_code_canvas.pack_forget()  # Hide QR code
        qr_code_label.pack(pady=20)  # Show Cash on Delivery option

    # QR Code Payment option
    def generate_qr_code():
        amount = calculate_total_price()
        data = f"Pay ₹{amount} to this QR code"
        qr_img = qrcode.make(data)
        qr_img = qr_img.resize((200, 200))
        qr_code_img = ImageTk.PhotoImage(qr_img)
        
        return qr_code_img

    # Show QR code
    qr_code_img = generate_qr_code()
    qr_code_canvas = tk.Label(payment_window, image=qr_code_img)
    qr_code_canvas.image = qr_code_img  # Keep a reference to avoid garbage collection

    # Show Cash on Delivery label
    qr_code_label = tk.Label(payment_window, text="Select Cash on Delivery", font=("Arial", 14))

    # Radio buttons for payment options
    tk.Radiobutton(payment_window, text="QR Code", variable=payment_option_var, value="qr_code", command=show_qr_code_payment).pack()
    tk.Radiobutton(payment_window, text="Cash on Delivery", variable=payment_option_var, value="cash_on_delivery", command=show_cash_on_delivery).pack()

    def process_payment():
        if payment_option_var.get() == "qr_code":
            messagebox.showinfo("Payment Successful", f"Payment of ₹{calculate_total_price()} has been processed via QR code!")
        elif payment_option_var.get() == "cash_on_delivery":
            messagebox.showinfo("Payment Option", f"Cash on Delivery has been selected. Please pay ₹{calculate_total_price()} upon delivery.")
        payment_window.destroy()  # Close the payment window

    # Payment Button
    tk.Button(payment_window, text="Confirm Payment", font=("Arial", 14), bg="green", fg="white", command=process_payment).pack(pady=20)

# Calculate the total price of items in the cart
def calculate_total_price():
    return sum(item["price"] * item["quantity"] for item in cart)

# Main window setup
root = tk.Tk()
root.title("Transaction Of Old Books")
root.geometry("1200x800")
root.configure(bg="white")

# Initialize cart
cart =[]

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
