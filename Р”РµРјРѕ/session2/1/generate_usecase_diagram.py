import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))

    output_file = os.path.join(
        base_dir,
        "Session2_UseCaseDiagram.pdf"
    )

    actors = [
        "Manager",
        "Employee",
        "Customer",
        "Supplier",
        "Online Order System"
    ]

    use_cases = [
        "Manage Inventory",
        "Process Orders",
        "Track Deliveries",
        "View Sales Reports",
        "Customer Online Order",
        "Loyalty Program Management",
        "Payment Processing",
        "Ingredient Supply Management"
    ]

    connections = {
        "Manager": [
            "Manage Inventory",
            "View Sales Reports",
            "Loyalty Program Management"
        ],
        "Employee": [
            "Process Orders",
            "Manage Inventory",
            "Track Deliveries"
        ],
        "Customer": [
            "Customer Online Order",
            "Payment Processing",
            "Loyalty Program Management"
        ],
        "Supplier": [
            "Ingredient Supply Management",
            "Track Deliveries"
        ],
        "Online Order System": [
            "Customer Online Order",
            "Payment Processing"
        ],
    }

    fig, ax = plt.subplots(figsize=(14, 10))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")

    actor_positions = {
        name: (1, 9 - i * 1.8)
        for i, name in enumerate(actors)
    }

    uc_positions = {
        name: (7, 9 - i * 1.1)
        for i, name in enumerate(use_cases)
    }

    for actor, (x, y) in actor_positions.items():
        rect = mpatches.FancyBboxPatch(
            (x - 0.5, y - 0.3),
            1,
            0.6,
            boxstyle="round,pad=0.05",
            edgecolor="black",
            facecolor="lightblue"
        )
        ax.add_patch(rect)
        ax.text(
            x,
            y,
            actor,
            ha="center",
            va="center",
            fontsize=9,
            weight="bold"
        )

    for uc, (x, y) in uc_positions.items():
        ellipse = mpatches.Ellipse(
            (x, y),
            1.5,
            0.5,
            edgecolor="black",
            facecolor="lightyellow"
        )
        ax.add_patch(ellipse)
        ax.text(
            x,
            y,
            uc,
            ha="center",
            va="center",
            fontsize=8,
            wrap=True
        )

    for actor, ucs in connections.items():
        x1, y1 = actor_positions[actor]
        for uc in ucs:
            x2, y2 = uc_positions[uc]
            ax.plot(
                [x1 + 0.5, x2 - 0.75],
                [y1, y2],
                "k-",
                linewidth=0.5
            )

    plt.title(
        "Use Case Diagram - Belle Croissant Lyonnais",
        fontsize=14,
        weight="bold"
    )

    plt.savefig(
        output_file,
        format="pdf",
        bbox_inches="tight"
    )

    plt.close()

    print(
        f"✅ PDF-диаграмма успешно создана и сохранена в: {output_file}"
    )

if __name__ == "__main__":
    main()