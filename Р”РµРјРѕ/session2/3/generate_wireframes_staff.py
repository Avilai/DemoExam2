import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas

def draw_box(c, x, y, w, h, title):
    c.setStrokeColor(colors.black)
    c.rect(x, y, w, h)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(x + 5, y + h - 12, title)

def generate_wireframes():
    base_dir = os.path.dirname(os.path.abspath(__file__))

    file_name = os.path.join(
        base_dir,
        "Session2_Wireframes_Staff.pdf"
    )

    c = canvas.Canvas(file_name, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 16)
    c.drawString(180, height - 50, "Staff UI - Dashboard")
    c.setFont("Helvetica", 10)

    draw_box(c, 50, 650, 200, 100, "Sales Overview (Chart)")
    draw_box(c, 300, 650, 200, 100, "Orders Overview")
    draw_box(c, 50, 500, 200, 120, "Inventory Summary")
    draw_box(c, 300, 500, 200, 120, "Top Customers")
    draw_box(c, 50, 350, 450, 100, "Notifications & Alerts")
    draw_box(c, 50, 200, 450, 100, "Recent Transactions")

    c.showPage()

    c.setFont("Helvetica-Bold", 16)
    c.drawString(160, height - 50, "Staff UI - Order Management")

    draw_box(c, 50, 650, 450, 100, "Order List (Search, Filter, Sort)")
    draw_box(c, 50, 500, 200, 120, "Order Details")
    draw_box(c, 300, 500, 200, 120, "Customer Info")
    draw_box(c, 50, 350, 450, 100, "Add / Edit Order")
    draw_box(c, 50, 200, 450, 100, "Order Status & Payment")

    c.showPage()

    c.setFont("Helvetica-Bold", 16)
    c.drawString(150, height - 50, "Staff UI - Inventory Management")

    draw_box(c, 50, 650, 450, 100, "Stock Overview")
    draw_box(c, 50, 500, 200, 120, "Ingredients List")
    draw_box(c, 300, 500, 200, 120, "Suppliers")
    draw_box(c, 50, 350, 450, 100, "Update Stock Levels")
    draw_box(c, 50, 200, 450, 100, "Inventory Reports")

    c.showPage()

    c.setFont("Helvetica-Bold", 16)
    c.drawString(150, height - 50, "Staff UI - Customer Management")

    draw_box(c, 50, 650, 200, 120, "Customer List")
    draw_box(c, 300, 650, 200, 120, "Search & Filter")
    draw_box(c, 50, 480, 450, 120, "Customer Profile & Loyalty Status")
    draw_box(c, 50, 330, 450, 100, "Purchase History")
    draw_box(c, 50, 200, 450, 100, "Contact / Support Notes")

    c.save()

    print(
        f"✅ Wireframes успешно созданы и сохранены в: {file_name}"
    )

if __name__ == "__main__":
    generate_wireframes()