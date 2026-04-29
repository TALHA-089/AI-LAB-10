"""
Smart Billing System with AI-Based Decision Rules
Tkinter GUI Application with:
- Automatic discount rules
- Product recommendations
- Tax calculation
- Receipt saving
"""

import re
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from tkinter import font as tkfont
from datetime import datetime


WINDOW_WIDTH = 920
WINDOW_HEIGHT = 900

PALETTE = {
    "bg_top": "#F4E7D1",
    "bg_bottom": "#EAD7BF",
    "card_bg": "#FFF7ED",
    "card_border": "#D9C3A7",
    "text": "#2B1B0E",
    "muted": "#6E4B37",
    "accent": "#B45A2A",
    "accent_dark": "#8F401D",
    "success": "#3E7C4E",
    "neutral": "#8A6B52",
    "danger": "#B44A3F",
    "input_bg": "#FFF1E1",
    "receipt_bg": "#FFFDF8",
    "blob_1": "#F2D7B5",
    "blob_2": "#EBD4B5",
    "blob_3": "#E1C3A3",
    "header_bg": "#3B2416",
    "header_text": "#FBEEDB",
}


def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i:i + 2], 16) for i in (0, 2, 4))


def draw_gradient(canvas, width, height, top_color, bottom_color):
    r1, g1, b1 = hex_to_rgb(top_color)
    r2, g2, b2 = hex_to_rgb(bottom_color)
    steps = max(height, 1)

    for i in range(steps):
        ratio = i / (steps - 1) if steps > 1 else 0
        r = int(r1 + (r2 - r1) * ratio)
        g = int(g1 + (g2 - g1) * ratio)
        b = int(b1 + (b2 - b1) * ratio)
        color = f"#{r:02x}{g:02x}{b:02x}"
        canvas.create_line(0, i, width, i, fill=color)


def draw_decor(canvas, width, height):
    canvas.create_oval(-120, -80, 240, 260,
                       fill=PALETTE["blob_1"], outline="")
    canvas.create_oval(width - 260, -140, width + 140, 220,
                       fill=PALETTE["blob_2"], outline="")
    canvas.create_oval(-160, height - 200, 220, height + 140,
                       fill=PALETTE["blob_3"], outline="")


# ---------------------------------------------------------
# Main Window
# ---------------------------------------------------------
root = tk.Tk()
root.title("Smart Billing System")
root.tk.call("tk", "scaling", 1.0)

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
window_width = min(
    max(WINDOW_WIDTH, int(screen_width * 0.88)),
    max(screen_width - 40, 320),
)
window_height = min(
    max(WINDOW_HEIGHT, int(screen_height * 0.88)),
    max(screen_height - 80, 320),
)

root.geometry(f"{window_width}x{window_height}")
root.minsize(min(860, window_width), min(720, window_height))
root.resizable(True, True)
root.configure(bg=PALETTE["bg_top"])


def pick_font(preferred, fallback):
    available = set(tkfont.families())
    for name in preferred:
        if name in available:
            return name
    return fallback


ui_family = pick_font(
    ["Georgia", "Garamond", "Times New Roman"], "Helvetica"
)
display_family = pick_font(
    ["Georgia", "Garamond", "Times New Roman"], ui_family
)
mono_family = pick_font(["Courier New", "Menlo", "Consolas"], "Courier")

FONTS = {
    "title": (display_family, 22, "bold"),
    "subtitle": (ui_family, 11),
    "section": (ui_family, 11, "bold"),
    "label": (ui_family, 10, "bold"),
    "input": (ui_family, 11),
    "button": (ui_family, 11, "bold"),
    "receipt": (mono_family, 10),
}

ENTRY_STYLE = {
    "bg": PALETTE["input_bg"],
    "fg": PALETTE["text"],
    "insertbackground": PALETTE["text"],
    "relief": "flat",
    "highlightthickness": 1,
    "highlightbackground": PALETTE["card_border"],
    "highlightcolor": PALETTE["accent"],
}

CARD_STYLE = {
    "bg": PALETTE["card_bg"],
    "highlightthickness": 1,
    "highlightbackground": PALETTE["card_border"],
    "bd": 0,
}

style = ttk.Style(root)
style.theme_use("clam")
style.configure(
    "Modern.TCombobox",
    fieldbackground=PALETTE["input_bg"],
    background=PALETTE["input_bg"],
    foreground=PALETTE["text"],
    bordercolor=PALETTE["card_border"],
    lightcolor=PALETTE["card_border"],
    darkcolor=PALETTE["card_border"],
    arrowcolor=PALETTE["text"],
    padding=(6, 4),
)
style.map(
    "Modern.TCombobox",
    fieldbackground=[("readonly", PALETTE["input_bg"])],
    foreground=[("readonly", PALETTE["text"])],
    bordercolor=[("focus", PALETTE["accent"])],
    lightcolor=[("focus", PALETTE["accent"])],
    darkcolor=[("focus", PALETTE["accent"])],
)
style.configure(
    "Primary.TButton",
    font=FONTS["button"],
    foreground="white",
    background=PALETTE["accent"],
    padding=(18, 8),
    borderwidth=0,
)
style.map(
    "Primary.TButton",
    background=[("active", PALETTE["accent_dark"])],
)
style.configure(
    "Success.TButton",
    font=FONTS["button"],
    foreground="white",
    background=PALETTE["success"],
    padding=(16, 8),
    borderwidth=0,
)
style.map(
    "Success.TButton",
    background=[("active", "#059669")],
)
style.configure(
    "Neutral.TButton",
    font=FONTS["button"],
    foreground="white",
    background=PALETTE["neutral"],
    padding=(14, 8),
    borderwidth=0,
)
style.map(
    "Neutral.TButton",
    background=[("active", "#475569")],
)
style.configure(
    "Danger.TButton",
    font=FONTS["button"],
    foreground="white",
    background=PALETTE["danger"],
    padding=(14, 8),
    borderwidth=0,
)
style.map(
    "Danger.TButton",
    background=[("active", "#DC2626")],
)

style.configure(
    "Cart.Treeview",
    font=FONTS["input"],
    rowheight=26,
    background=PALETTE["receipt_bg"],
    fieldbackground=PALETTE["receipt_bg"],
    foreground=PALETTE["text"],
    bordercolor=PALETTE["card_border"],
)
style.configure(
    "Cart.Treeview.Heading",
    font=FONTS["label"],
    background=PALETTE["card_bg"],
    foreground=PALETTE["text"],
    relief="flat",
)

main_canvas = tk.Canvas(
    root,
    bg=PALETTE["bg_top"],
    highlightthickness=0,
    bd=0,
)
main_scroll = ttk.Scrollbar(root, orient="vertical", command=main_canvas.yview)
main_canvas.configure(yscrollcommand=main_scroll.set)

main_scroll.pack(side="right", fill="y")
main_canvas.pack(side="left", fill="both", expand=True)

content_frame = tk.Frame(main_canvas, bg=PALETTE["bg_top"])
content_window = main_canvas.create_window(
    (0, 0),
    window=content_frame,
    anchor="nw",
)


def on_content_config(event):
    main_canvas.configure(scrollregion=main_canvas.bbox("all"))


def on_canvas_config(event):
    main_canvas.itemconfig(content_window, width=event.width)


def on_mousewheel(event):
    if event.delta > 0:
        main_canvas.yview_scroll(-1, "units")
    elif event.delta < 0:
        main_canvas.yview_scroll(1, "units")


content_frame.bind("<Configure>", on_content_config)
main_canvas.bind("<Configure>", on_canvas_config)
main_canvas.bind_all("<MouseWheel>", on_mousewheel)
main_canvas.bind_all("<Button-4>",
                     lambda e: main_canvas.yview_scroll(-1, "units"))
main_canvas.bind_all("<Button-5>",
                     lambda e: main_canvas.yview_scroll(1, "units"))


# ---------------------------------------------------------
# Product Data
# ---------------------------------------------------------
product_prices = {
    "Tea": 80,
    "Coffee": 150,
    "Sandwich": 250,
    "Burger": 450,
    "Fries": 200,
    "Juice": 180
}

product_suggestions = {
    "Tea": "Sandwich",
    "Coffee": "Fries",
    "Sandwich": "Coffee",
    "Burger": "Juice",
    "Fries": "Juice",
    "Juice": "Burger"
}

cart_items = {}

suggestion_value = tk.StringVar(value="Suggested item: —")
summary_subtotal = tk.StringVar(value="Rs. 0.00")
summary_discount = tk.StringVar(value="Rs. 0.00")
summary_discount_rule = tk.StringVar(value="No discount applied")
summary_tax = tk.StringVar(value="Rs. 0.00")
summary_total = tk.StringVar(value="Rs. 0.00")


# ---------------------------------------------------------
# Auto Fill Price
# ---------------------------------------------------------
def update_price(*args):
    selected_item = item_var.get()

    if selected_item in product_prices:
        price_entry.config(state="normal")
        price_entry.delete(0, tk.END)
        price_entry.insert(0, str(product_prices[selected_item]))
        price_entry.config(state="readonly")
        suggestion = product_suggestions.get(selected_item)
        if suggestion:
            suggestion_value.set(f"Suggested item: {suggestion}")
        else:
            suggestion_value.set("Suggested item: —")
    else:
        price_entry.config(state="normal")
        price_entry.delete(0, tk.END)
        price_entry.config(state="readonly")
        suggestion_value.set("Suggested item: —")


def format_currency(amount):
    return f"Rs. {amount:.2f}"


def normalize_phone(raw_number):
    if raw_number == "":
        return None, "Contact number is required."

    if not re.fullmatch(r"[+0-9()\-\s]+", raw_number):
        return None, "Contact number contains invalid characters."

    digits_only = re.sub(r"\D", "", raw_number)
    if len(digits_only) < 10 or len(digits_only) > 15:
        return None, "Contact number must contain 10 to 15 digits."

    if raw_number.strip().startswith("+"):
        return f"+{digits_only}", None
    return digits_only, None


def validate_customer_info():
    customer_name = name_entry.get().strip()
    contact_raw = contact_entry.get().strip()

    if customer_name == "":
        messagebox.showerror("Input Error", "Customer name is required.")
        return None

    if len(customer_name) < 2:
        messagebox.showerror(
            "Input Error", "Customer name must be at least 2 characters.")
        return None

    if not re.fullmatch(r"[A-Za-z][A-Za-z .'-]{0,48}[A-Za-z.]", customer_name):
        messagebox.showerror(
            "Input Error",
            "Customer name should only contain letters and spaces.")
        return None

    formatted_contact, contact_error = normalize_phone(contact_raw)
    if contact_error:
        messagebox.showerror("Input Error", contact_error)
        return None

    return customer_name, formatted_contact


def validate_item_input():
    item_name = item_var.get()
    quantity_text = quantity_entry.get().strip()

    if item_name == "Select Item":
        messagebox.showerror("Input Error", "Please select an item.")
        return None

    if quantity_text == "":
        messagebox.showerror("Input Error", "Quantity is required.")
        return None

    if not quantity_text.isdigit():
        messagebox.showerror("Input Error", "Quantity must be a whole number.")
        return None

    quantity = int(quantity_text)
    if quantity <= 0:
        messagebox.showerror(
            "Input Error", "Quantity must be greater than zero.")
        return None

    return item_name, quantity


def compute_totals():
    subtotal = 0
    total_qty = 0
    for item_name, qty in cart_items.items():
        unit_price = product_prices.get(item_name, 0)
        subtotal += unit_price * qty
        total_qty += qty

    discount_percent, ai_rule = apply_ai_discount(subtotal, total_qty)
    discount_amount = subtotal * discount_percent / 100
    amount_after_discount = subtotal - discount_amount

    tax_percent = 5
    tax_amount = amount_after_discount * tax_percent / 100
    final_total = amount_after_discount + tax_amount

    return {
        "subtotal": subtotal,
        "total_qty": total_qty,
        "discount_percent": discount_percent,
        "discount_amount": discount_amount,
        "discount_rule": ai_rule,
        "tax_amount": tax_amount,
        "final_total": final_total,
    }


def update_summary():
    totals = compute_totals()
    summary_subtotal.set(format_currency(totals["subtotal"]))
    summary_discount.set(format_currency(totals["discount_amount"]))
    summary_discount_rule.set(totals["discount_rule"])
    summary_tax.set(format_currency(totals["tax_amount"]))
    summary_total.set(format_currency(totals["final_total"]))
    return totals


def refresh_cart_view():
    cart_tree.delete(*cart_tree.get_children())
    for item_name, qty in cart_items.items():
        unit_price = product_prices.get(item_name, 0)
        line_total = unit_price * qty
        cart_tree.insert(
            "",
            tk.END,
            iid=item_name,
            values=(item_name, format_currency(unit_price), qty,
                    format_currency(line_total)),
        )
    update_summary()


def add_item_to_cart():
    validated = validate_item_input()
    if not validated:
        return

    item_name, quantity = validated
    cart_items[item_name] = cart_items.get(item_name, 0) + quantity
    refresh_cart_view()

    quantity_entry.delete(0, tk.END)
    quantity_entry.focus()


def remove_selected_item():
    selected = cart_tree.selection()
    if not selected:
        messagebox.showinfo(
            "Selection Required", "Select an item from the cart to remove.")
        return

    for item_id in selected:
        cart_items.pop(item_id, None)
    refresh_cart_view()


def clear_cart():
    cart_items.clear()
    refresh_cart_view()


# ---------------------------------------------------------
# AI Discount Rules
# ---------------------------------------------------------
def apply_ai_discount(subtotal, quantity):
    discount_percent = 0
    rule_applied = "No discount applied"

    if subtotal >= 2000:
        discount_percent = 15
        rule_applied = "Premium Purchase Discount (15%)"

    elif subtotal >= 1000:
        discount_percent = 10
        rule_applied = "High Value Discount (10%)"

    elif quantity >= 5:
        discount_percent = 5
        rule_applied = "Bulk Quantity Discount (5%)"

    return discount_percent, rule_applied


# ---------------------------------------------------------
# Generate Bill
# ---------------------------------------------------------
def calculate_bill():
    customer_info = validate_customer_info()
    if not customer_info:
        return

    if not cart_items:
        messagebox.showerror("Input Error", "Add at least one item to the cart.")
        return

    customer_name, contact_number = customer_info
    totals = compute_totals()

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")

    receipt_box.config(state="normal")
    receipt_box.delete("1.0", tk.END)

    receipt_box.insert(tk.END, "         SMART BILLING SYSTEM RECEIPT\n")
    receipt_box.insert(tk.END, "=" * 50 + "\n")
    receipt_box.insert(tk.END, f"Date/Time      : {current_time}\n")
    receipt_box.insert(tk.END, f"Customer Name  : {customer_name}\n")
    receipt_box.insert(tk.END, f"Contact Number : {contact_number}\n")
    receipt_box.insert(tk.END, "-" * 50 + "\n")
    receipt_box.insert(tk.END, "Items\n")
    receipt_box.insert(tk.END, f"{'Item':<18}{'Qty':>5}{'Price':>12}{'Total':>12}\n")
    receipt_box.insert(tk.END, "-" * 50 + "\n")

    for item_name, qty in cart_items.items():
        unit_price = product_prices.get(item_name, 0)
        line_total = unit_price * qty
        receipt_box.insert(
            tk.END,
            f"{item_name:<18}{qty:>5}{unit_price:>12.2f}{line_total:>12.2f}\n",
        )

    receipt_box.insert(tk.END, "-" * 50 + "\n")
    receipt_box.insert(
        tk.END,
        f"Subtotal       : {format_currency(totals['subtotal'])}\n",
    )
    receipt_box.insert(
        tk.END,
        f"Discount       : {format_currency(totals['discount_amount'])}\n",
    )
    receipt_box.insert(
        tk.END,
        f"Tax (5%)       : {format_currency(totals['tax_amount'])}\n",
    )
    receipt_box.insert(
        tk.END,
        f"Final Total    : {format_currency(totals['final_total'])}\n",
    )
    receipt_box.insert(tk.END, "-" * 50 + "\n")
    receipt_box.insert(
        tk.END,
        f"AI Rule Applied: {totals['discount_rule']}\n",
    )
    receipt_box.insert(tk.END, "=" * 50 + "\n")
    receipt_box.insert(tk.END, "Thank you for shopping with us.\n")
    receipt_box.config(state="disabled")


# ---------------------------------------------------------
# Save Receipt
# ---------------------------------------------------------
def save_receipt():
    receipt_text = receipt_box.get("1.0", tk.END).strip()

    if receipt_text == "":
        messagebox.showwarning("No Receipt", "Generate a receipt first.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(receipt_text)

        messagebox.showinfo("Saved", "Receipt saved successfully.")


# ---------------------------------------------------------
# Clear Fields
# ---------------------------------------------------------
def clear_fields():
    name_entry.delete(0, tk.END)
    contact_entry.delete(0, tk.END)
    item_var.set("Select Item")
    suggestion_value.set("Suggested item: —")

    price_entry.config(state="normal")
    price_entry.delete(0, tk.END)
    price_entry.config(state="readonly")

    quantity_entry.delete(0, tk.END)

    clear_cart()

    receipt_box.config(state="normal")
    receipt_box.delete("1.0", tk.END)
    receipt_box.config(state="disabled")

    name_entry.focus()


# ---------------------------------------------------------
# Exit App
# ---------------------------------------------------------
def exit_app():
    confirm = messagebox.askyesno(
        "Exit Confirmation",
        "Are you sure you want to exit?"
    )

    if confirm:
        root.destroy()


# ---------------------------------------------------------
# Layout Grid
# ---------------------------------------------------------
content_frame.grid_columnconfigure(0, weight=1, minsize=280)
content_frame.grid_columnconfigure(1, weight=1, minsize=280)
content_frame.grid_columnconfigure(2, weight=1, minsize=260)
content_frame.grid_rowconfigure(3, weight=1)


# ---------------------------------------------------------
# Header
# ---------------------------------------------------------
header_frame = tk.Frame(
    content_frame,
    bg=PALETTE["header_bg"],
    padx=24,
    pady=18,
    highlightthickness=1,
    highlightbackground=PALETTE["card_border"],
)
header_frame.grid(row=0, column=0, columnspan=3, sticky="ew",
                  padx=32, pady=(24, 14))

title_label = tk.Label(
    header_frame,
    text="Smart Billing System",
    font=FONTS["title"],
    bg=PALETTE["header_bg"],
    fg=PALETTE["header_text"],
)
title_label.pack()

subtitle_label = tk.Label(
    header_frame,
    text="AI-Based Billing and Receipt Generator",
    font=FONTS["subtitle"],
    bg=PALETTE["header_bg"],
    fg=PALETTE["header_text"],
)
subtitle_label.pack(pady=(4, 0))


# ---------------------------------------------------------
# Form Frame
# ---------------------------------------------------------
form_frame = tk.Frame(content_frame, padx=22, pady=18, **CARD_STYLE)
form_frame.grid(row=1, column=0, sticky="nsew", padx=(32, 12),
                pady=(0, 16))
form_frame.grid_columnconfigure(1, weight=1)

form_title = tk.Label(
    form_frame,
    text="Billing Details",
    font=FONTS["section"],
    bg=PALETTE["card_bg"],
    fg=PALETTE["text"],
)
form_title.grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 12))

label_kwargs = {
    "bg": PALETTE["card_bg"],
    "fg": PALETTE["text"],
    "font": FONTS["label"],
}

# Customer Name
tk.Label(form_frame, text="Customer Name *", **label_kwargs).grid(
    row=1, column=0, sticky="w", pady=6
)
name_entry = tk.Entry(form_frame, font=FONTS["input"], **ENTRY_STYLE)
name_entry.grid(row=1, column=1, sticky="ew", padx=10, pady=6)

# Contact
tk.Label(form_frame, text="Contact Number *", **label_kwargs).grid(
    row=2, column=0, sticky="w", pady=6
)
contact_entry = tk.Entry(form_frame, font=FONTS["input"], **ENTRY_STYLE)
contact_entry.grid(row=2, column=1, sticky="ew", padx=10, pady=6)

# Item
tk.Label(form_frame, text="Select Item *", **label_kwargs).grid(
    row=3, column=0, sticky="w", pady=6
)
item_var = tk.StringVar()
item_var.set("Select Item")
item_var.trace_add("write", update_price)

item_menu = ttk.Combobox(
    form_frame,
    textvariable=item_var,
    values=["Select Item", *product_prices.keys()],
    state="readonly",
    style="Modern.TCombobox",
    font=FONTS["input"],
)
item_menu.grid(row=3, column=1, sticky="ew", padx=10, pady=6)

# Price
tk.Label(form_frame, text="Item Price", **label_kwargs).grid(
    row=4, column=0, sticky="w", pady=6
)
price_entry = tk.Entry(
    form_frame,
    font=FONTS["input"],
    state="readonly",
    readonlybackground=PALETTE["input_bg"],
    **ENTRY_STYLE,
)
price_entry.grid(row=4, column=1, sticky="ew", padx=10, pady=6)

# Quantity
tk.Label(form_frame, text="Quantity *", **label_kwargs).grid(
    row=5, column=0, sticky="w", pady=6
)
quantity_entry = tk.Entry(form_frame, font=FONTS["input"], **ENTRY_STYLE)
quantity_entry.grid(row=5, column=1, sticky="ew", padx=10, pady=6)

ttk.Button(
    form_frame,
    text="Add Item",
    style="Primary.TButton",
    command=add_item_to_cart,
).grid(row=6, column=0, columnspan=2, sticky="ew", padx=10, pady=(4, 6))

suggestion_label = tk.Label(
    form_frame,
    textvariable=suggestion_value,
    font=FONTS["subtitle"],
    bg=PALETTE["card_bg"],
    fg=PALETTE["muted"],
)
suggestion_label.grid(row=7, column=0, columnspan=2,
                      sticky="w", padx=10, pady=(2, 0))


# ---------------------------------------------------------
# Cart Area
# ---------------------------------------------------------
cart_frame = tk.Frame(content_frame, padx=18, pady=16, **CARD_STYLE)
cart_frame.grid(row=1, column=1, sticky="nsew", padx=12, pady=(0, 16))
cart_frame.grid_columnconfigure(0, weight=1)

cart_title = tk.Label(
    cart_frame,
    text="Selected Items",
    font=FONTS["section"],
    bg=PALETTE["card_bg"],
    fg=PALETTE["text"],
)
cart_title.grid(row=0, column=0, sticky="w", pady=(0, 8))

cart_tree = ttk.Treeview(
    cart_frame,
    columns=("item", "price", "qty", "total"),
    show="headings",
    height=4,
    style="Cart.Treeview",
)
cart_tree.grid(row=1, column=0, sticky="nsew")

cart_tree.heading("item", text="Item")
cart_tree.heading("price", text="Unit Price")
cart_tree.heading("qty", text="Qty")
cart_tree.heading("total", text="Line Total")

cart_tree.column("item", width=180, anchor="w")
cart_tree.column("price", width=110, anchor="center")
cart_tree.column("qty", width=70, anchor="center")
cart_tree.column("total", width=110, anchor="center")

cart_scroll = tk.Scrollbar(cart_frame, command=cart_tree.yview)
cart_scroll.grid(row=1, column=1, sticky="ns", padx=(8, 0))
cart_tree.configure(yscrollcommand=cart_scroll.set)

cart_button_frame = tk.Frame(cart_frame, bg=PALETTE["card_bg"])
cart_button_frame.grid(row=2, column=0, sticky="w", pady=(10, 0))

ttk.Button(
    cart_button_frame,
    text="Remove Selected",
    style="Neutral.TButton",
    command=remove_selected_item,
).grid(row=0, column=0, padx=(0, 8))

ttk.Button(
    cart_button_frame,
    text="Clear Items",
    style="Danger.TButton",
    command=clear_cart,
).grid(row=0, column=1)


# ---------------------------------------------------------
# Summary Area
# ---------------------------------------------------------
summary_frame = tk.Frame(content_frame, padx=18, pady=16, **CARD_STYLE)
summary_frame.grid(row=1, column=2, sticky="nsew",
                   padx=(12, 32), pady=(0, 16))
summary_frame.grid_columnconfigure(1, weight=1)

summary_title = tk.Label(
    summary_frame,
    text="Discount Preview",
    font=FONTS["section"],
    bg=PALETTE["card_bg"],
    fg=PALETTE["text"],
)
summary_title.grid(row=0, column=0, sticky="w", pady=(0, 10))

summary_rule = tk.Label(
    summary_frame,
    textvariable=summary_discount_rule,
    font=FONTS["subtitle"],
    bg=PALETTE["card_bg"],
    fg=PALETTE["muted"],
)
summary_rule.grid(row=0, column=1, sticky="e", pady=(0, 10))

tk.Label(summary_frame, text="Subtotal", **label_kwargs).grid(
    row=1, column=0, sticky="w", pady=2
)
tk.Label(
    summary_frame,
    textvariable=summary_subtotal,
    font=FONTS["input"],
    bg=PALETTE["card_bg"],
    fg=PALETTE["text"],
).grid(row=1, column=1, sticky="e")

tk.Label(summary_frame, text="Discount", **label_kwargs).grid(
    row=2, column=0, sticky="w", pady=2
)
tk.Label(
    summary_frame,
    textvariable=summary_discount,
    font=FONTS["input"],
    bg=PALETTE["card_bg"],
    fg=PALETTE["text"],
).grid(row=2, column=1, sticky="e")

tk.Label(summary_frame, text="Tax (5%)", **label_kwargs).grid(
    row=3, column=0, sticky="w", pady=2
)
tk.Label(
    summary_frame,
    textvariable=summary_tax,
    font=FONTS["input"],
    bg=PALETTE["card_bg"],
    fg=PALETTE["text"],
).grid(row=3, column=1, sticky="e")

tk.Label(summary_frame, text="Estimated Total", **label_kwargs).grid(
    row=4, column=0, sticky="w", pady=2
)
tk.Label(
    summary_frame,
    textvariable=summary_total,
    font=(FONTS["section"][0], 12, "bold"),
    bg=PALETTE["card_bg"],
    fg=PALETTE["text"],
).grid(row=4, column=1, sticky="e")


# ---------------------------------------------------------
# Buttons
# ---------------------------------------------------------
button_frame = tk.Frame(content_frame, bg=PALETTE["bg_top"])
button_frame.grid(row=2, column=0, columnspan=3, sticky="ew",
                  padx=32, pady=(0, 10))

ttk.Button(
    button_frame,
    text="Generate Receipt",
    width=18,
    style="Primary.TButton",
    command=calculate_bill,
).grid(row=0, column=0, padx=6, pady=6)

ttk.Button(
    button_frame,
    text="Save Receipt",
    width=14,
    style="Success.TButton",
    command=save_receipt,
).grid(row=0, column=1, padx=6, pady=6)

ttk.Button(
    button_frame,
    text="Clear",
    width=12,
    style="Neutral.TButton",
    command=clear_fields,
).grid(row=0, column=2, padx=6, pady=6)

ttk.Button(
    button_frame,
    text="Exit",
    width=12,
    style="Danger.TButton",
    command=exit_app,
).grid(row=0, column=3, padx=6, pady=6)


# ---------------------------------------------------------
# Receipt Area
# ---------------------------------------------------------
receipt_frame = tk.Frame(content_frame, padx=18, pady=16, **CARD_STYLE)
receipt_frame.grid(row=3, column=0, columnspan=3, sticky="nsew",
                   padx=32, pady=(0, 24))
receipt_frame.grid_columnconfigure(0, weight=1)
receipt_frame.grid_rowconfigure(1, weight=1)

receipt_label = tk.Label(
    receipt_frame,
    text="Generated Receipt",
    font=FONTS["section"],
    bg=PALETTE["card_bg"],
    fg=PALETTE["text"],
)
receipt_label.grid(row=0, column=0, sticky="w", pady=(0, 8))

receipt_box = tk.Text(
    receipt_frame,
    width=72,
    height=16,
    font=FONTS["receipt"],
    bg=PALETTE["receipt_bg"],
    fg=PALETTE["text"],
    relief="flat",
    bd=0,
    wrap="none",
    highlightthickness=1,
    highlightbackground=PALETTE["card_border"],
    highlightcolor=PALETTE["accent"],
)
receipt_box.grid(row=1, column=0, sticky="nsew")

receipt_scroll = tk.Scrollbar(receipt_frame, command=receipt_box.yview)
receipt_scroll.grid(row=1, column=1, sticky="ns", padx=(8, 0))
receipt_box.configure(yscrollcommand=receipt_scroll.set)
receipt_box.config(state="disabled")


# ---------------------------------------------------------
# Start App
# ---------------------------------------------------------
refresh_cart_view()
name_entry.focus()
root.mainloop()
