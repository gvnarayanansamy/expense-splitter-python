# save this as app.py
import streamlit as st
import pandas as pd
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

st.title("🍔 Restaurant Order & Billing App")

# Menu items (Name: Price)
menu = {
    "Burger": 120,
    "Pizza": 250,
    "Pasta": 180,
    "French Fries": 100,
    "Coke": 50,
    "Ice Cream": 90
}

st.subheader("📋 Menu")
for item, price in menu.items():
    st.write(f"{item}: ₹{price}")

# Order selection
st.subheader("🛒 Place Your Order")
order = {}
for item, price in menu.items():
    qty = st.number_input(f"{item} (₹{price}) - Quantity:", min_value=0, step=1, key=item)
    if qty > 0:
        order[item] = qty

# Generate Bill
if st.button("Generate Bill"):
    if order:
        bill_data = []
        subtotal = 0
        for item, qty in order.items():
            cost = menu[item] * qty
            subtotal += cost
            bill_data.append([item, qty, menu[item], cost])

        tax = subtotal * 0.05  # 5% tax
        total = subtotal + tax

        df = pd.DataFrame(bill_data, columns=["Item", "Quantity", "Price (₹)", "Total (₹)"])
        st.subheader("🧾 Bill Summary")
        st.dataframe(df)

        st.write(f"**Subtotal:** ₹{subtotal:.2f}")
        st.write(f"**Tax (5%):** ₹{tax:.2f}")
        st.write(f"**Grand Total:** ₹{total:.2f}")

        # CSV Download
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Download Invoice (CSV)", csv, "invoice.csv", "text/csv")

        # PDF Download
        def create_pdf():
            buffer = BytesIO()
            c = canvas.Canvas(buffer, pagesize=letter)
            c.setFont("Helvetica", 12)
            c.drawString(200, 750, "🍔 Restaurant Invoice")

            y = 700
            for row in bill_data:
                c.drawString(50, y, f"{row[0]}  x{row[1]}  @₹{row[2]} = ₹{row[3]}")
                y -= 20

            c.drawString(50, y-20, f"Subtotal: ₹{subtotal:.2f}")
            c.drawString(50, y-40, f"Tax (5%): ₹{tax:.2f}")
            c.drawString(50, y-60, f"Grand Total: ₹{total:.2f}")
            c.showPage()
            c.save()
            buffer.seek(0)
            return buffer

        pdf_file = create_pdf()
        st.download_button(
            label="⬇️ Download Invoice (PDF)",
            data=pdf_file,
            file_name="invoice.pdf",
            mime="application/pdf",
        )
    else:
        st.warning("⚠️ Please select at least one item to generate a bill.")
        
