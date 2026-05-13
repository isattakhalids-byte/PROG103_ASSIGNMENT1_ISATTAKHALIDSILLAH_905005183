# ============================================================
#   SMALL BUSINESS SALES CALCULATOR
#   Developer: [Your Name]
#   Date: 2025 / 2026
# ============================================================

# ---------- CONSTANTS ----------
TAX_RATE       = 0.16     # 16% Sales Tax
WHOLESALE_QTY  = 20       # Minimum qty for wholesale discount
WHOLESALE_DISC = 0.15     # 15% wholesale discount
MEMBER_DISC    = 0.08     # 8% member discount
LOW_STOCK      = 10       # Low stock warning threshold


# ---------- FUNCTIONS ----------

def show_menu():
    print("\n" + "#" * 54)
    print("#       SMALL BUSINESS SALES CALCULATOR          #")
    print("#" * 54)
    print("#   1. Enter a new product sale                  #")
    print("#   2. View full sales report                    #")
    print("#   3. Search sale by product name               #")
    print("#   4. Exit                                      #")
    print("#" * 54)


def enter_sale():
    print("\n--- New Sale ---")
    product  = input("  Product name          : ").strip()
    category = input("  Category (e.g. Food)  : ").strip()
    seller   = input("  Seller name           : ").strip()

    while True:
        try:
            qty = int(input("  Quantity sold         : "))
            if qty > 0:
                break
            print("  [!] Must be greater than zero.")
        except ValueError:
            print("  [!] Enter a whole number.")

    while True:
        try:
            stock = int(input("  Stock remaining       : "))
            if stock >= 0:
                break
            print("  [!] Stock cannot be negative.")
        except ValueError:
            print("  [!] Enter a whole number.")

    while True:
        try:
            price = float(input("  Unit price (Le)       : "))
            if price > 0:
                break
            print("  [!] Price must be positive.")
        except ValueError:
            print("  [!] Enter a valid number.")

    member = input("  Is customer a member? (yes/no): ").strip().lower()
    is_member = member == "yes"

    return {
        "product"  : product,
        "category" : category,
        "seller"   : seller,
        "qty"      : qty,
        "stock"    : stock,
        "price"    : price,
        "member"   : is_member
    }


def compute_totals(qty, price, is_member):
    subtotal = qty * price

    # Decide discount using if / elif / else
    if qty >= WHOLESALE_QTY and is_member:
        disc_rate  = WHOLESALE_DISC + MEMBER_DISC
        disc_label = "Wholesale + Member (23%)"
    elif qty >= WHOLESALE_QTY:
        disc_rate  = WHOLESALE_DISC
        disc_label = "Wholesale Discount (15%)"
    elif is_member:
        disc_rate  = MEMBER_DISC
        disc_label = "Member Discount (8%)"
    else:
        disc_rate  = 0.0
        disc_label = "No Discount"

    disc_amt   = subtotal * disc_rate
    after_disc = subtotal - disc_amt
    tax_amt    = after_disc * TAX_RATE
    total      = after_disc + tax_amt

    return subtotal, disc_amt, disc_label, tax_amt, total


def show_receipt(record):
    subtotal, disc, label, tax, total = compute_totals(
        record["qty"], record["price"], record["member"]
    )

    print("\n  +------------------------------------------+")
    print("  |          SALES RECEIPT                   |")
    print("  +------------------------------------------+")
    print(f"  | Product   : {record['product']:<28} |")
    print(f"  | Category  : {record['category']:<28} |")
    print(f"  | Seller    : {record['seller']:<28} |")
    print(f"  | Quantity  : {record['qty']:<28} |")
    print(f"  | Unit Price: Le {record['price']:<25,.2f} |")
    print(f"  | Subtotal  : Le {subtotal:<25,.2f} |")
    print(f"  | Discount  : Le {disc:<25,.2f} |")
    print(f"  | [{label}]")
    print(f"  | Tax (16%) : Le {tax:<25,.2f} |")
    print(f"  |------------------------------------------|")
    print(f"  | TOTAL DUE : Le {total:<25,.2f} |")
    print(f"  +------------------------------------------+")

    # Low stock warning
    if record["stock"] <= LOW_STOCK:
        print(f"  [!] LOW STOCK WARNING: Only {record['stock']} unit(s) remaining!")

    if record["member"]:
        print("  [*] Member discount applied. Thank you!")


def search_sale(records):
    if not records:
        print("\n  [!] No sales recorded yet.")
        return

    keyword = input("\n  Enter product name to search: ").strip().lower()
    found = []

    for r in records:
        if keyword in r["product"].lower():
            found.append(r)

    if found:
        print(f"\n  {len(found)} result(s) found:")
        for r in found:
            show_receipt(r)
    else:
        print("  [!] No matching product found.")


def sales_report(records):
    if not records:
        print("\n  [!] No sales to report yet.")
        return

    print("\n  ==========================================")
    print("           FULL BUSINESS REPORT")
    print("  ==========================================")

    grand_total   = 0.0
    total_disc    = 0.0
    total_tax     = 0.0
    total_units   = 0
    best_product  = None
    best_total    = -1
    low_stock_items = []

    for i, r in enumerate(records, start=1):
        subtotal, disc, label, tax, total = compute_totals(
            r["qty"], r["price"], r["member"]
        )
        print(f"\n  Sale #{i}  |  {r['product']} [{r['category']}]")
        print(f"  Seller: {r['seller']}  |  Qty: {r['qty']}  |  Total: Le {total:,.2f}")
        print(f"  Discount: {label}")

        grand_total  += total
        total_disc   += disc
        total_tax    += tax
        total_units  += r["qty"]

        if total > best_total:
            best_total   = total
            best_product = r["product"]

        if r["stock"] <= LOW_STOCK:
            low_stock_items.append(r["product"])

    print("\n  ==========================================")
    print("             SUMMARY")
    print("  ==========================================")
    print(f"  Total Transactions  : {len(records)}")
    print(f"  Total Units Sold    : {total_units}")
    print(f"  Total Discounts     : Le {total_disc:,.2f}")
    print(f"  Total Tax Collected : Le {total_tax:,.2f}")
    print(f"  GROSS REVENUE       : Le {grand_total:,.2f}")
    print(f"  Top Product         : {best_product}  (Le {best_total:,.2f})")

    if low_stock_items:
        print(f"  Low Stock Items     : {', '.join(low_stock_items)}")

    # Business performance rating
    if grand_total >= 100000:
        grade = "EXCELLENT"
    elif grand_total >= 50000:
        grade = "GOOD"
    elif grand_total >= 10000:
        grade = "FAIR"
    else:
        grade = "BELOW TARGET"

    print(f"  Performance Rating  : {grade}")
    print("  ==========================================")


# ---------- MAIN ----------

def main():
    records = []
    running = True

    print("\n  *** Welcome to the Small Business Sales Calculator ***")
    print(f"  Tax: {int(TAX_RATE*100)}%  |  Wholesale Disc: {int(WHOLESALE_DISC*100)}% (qty>={WHOLESALE_QTY})  |  Member Disc: {int(MEMBER_DISC*100)}%")

    while running:
        show_menu()
        choice = input("  Choose option (1-4): ").strip()

        if choice == "1":
            record = enter_sale()
            records.append(record)
            show_receipt(record)
            print("\n  [✓] Sale saved!")

        elif choice == "2":
            sales_report(records)

        elif choice == "3":
            search_sale(records)

        elif choice == "4":
            print("\n  Thank you. Goodbye!\n")
            running = False

        else:
            print("  [!] Invalid choice. Enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()