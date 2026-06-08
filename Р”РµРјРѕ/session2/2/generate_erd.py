import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))

    output_file = os.path.join(
        base_dir,
        "Session2_ERD.pdf"
    )

    entities = {
        "Customer": [
            "customer_id (PK)",
            "name",
            "email",
            "phone",
            "loyalty_points"
        ],
        "Order": [
            "order_id (PK)",
            "order_date",
            "total_amount",
            "payment_method",
            "customer_id (FK)"
        ],
        "OrderItem": [
            "order_item_id (PK)",
            "order_id (FK)",
            "product_id (FK)",
            "quantity",
            "subtotal"
        ],
        "Product": [
            "product_id (PK)",
            "name",
            "category",
            "price",
            "stock_quantity"
        ],
        "Employee": [
            "employee_id (PK)",
            "name",
            "role",
            "salary"
        ],
        "Supplier": [
            "supplier_id (PK)",
            "name",
            "contact_info"
        ],
        "Ingredient": [
            "ingredient_id (PK)",
            "name",
            "quantity",
            "unit",
            "supplier_id (FK)"
        ],
    }

    relations = [
        ("Customer", "Order", "1", "M"),
        ("Order", "OrderItem", "1", "M"),
        ("Product", "OrderItem", "1", "M"),
        ("Supplier", "Ingredient", "1", "M"),
        ("Ingredient", "Product", "M", "N"),
        ("Employee", "Order", "M", "N"),
    ]

    positions = {
        "Customer": (1, 8),
        "Order": (4, 8),
        "OrderItem": (7, 8),
        "Product": (7, 5),
        "Employee": (4, 5),
        "Supplier": (1, 3),
        "Ingredient": (4, 3),
    }

    fig, ax = plt.subplots(figsize=(16, 12))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")

    entity_boxes = {}

    for entity, (x, y) in positions.items():
        attrs = entities[entity]
        box_height = 0.3 + len(attrs) * 0.2

        rect = mpatches.FancyBboxPatch(
            (x - 0.8, y - box_height / 2),
            1.6,
            box_height,
            boxstyle="round,pad=0.02",
            edgecolor="black",
            facecolor="lightblue",
            linewidth=1.5
        )

        ax.add_patch(rect)
        entity_boxes[entity] = (x, y)

        ax.text(
            x,
            y + box_height / 2 - 0.15,
            entity,
            ha="center",
            va="center",
            fontsize=10,
            weight="bold"
        )

        for i, attr in enumerate(attrs):
            ax.text(
                x,
                y + box_height / 2 - 0.35 - i * 0.2,
                attr,
                ha="center",
                va="center",
                fontsize=7
            )

    for e1, e2, card1, card2 in relations:
        x1, y1 = entity_boxes[e1]
        x2, y2 = entity_boxes[e2]

        ax.annotate(
            "",
            xy=(x2, y2),
            xytext=(x1, y1),
            arrowprops=dict(
                arrowstyle="-",
                lw=1,
                color="black"
            )
        )

        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2

        ax.text(
            mid_x,
            mid_y + 0.2,
            f"{card1}..{card2}",
            ha="center",
            va="center",
            fontsize=8,
            bbox=dict(
                boxstyle="round,pad=0.3",
                facecolor="white",
                edgecolor="none"
            )
        )

    plt.title(
        "ERD - Belle Croissant Lyonnais",
        fontsize=16,
        weight="bold",
        pad=20
    )

    plt.tight_layout()

    plt.savefig(
        output_file,
        format="pdf",
        bbox_inches="tight"
    )

    plt.close()

    print(
        f"✅ ERD успешно создан и сохранен: {output_file}"
    )

if __name__ == "__main__":
    main()