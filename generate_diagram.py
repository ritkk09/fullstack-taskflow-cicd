"""
Generate 300-DPI System & CI/CD Architecture Diagram for TaskFlow.
Output: images/architecture_diagram.png
"""

from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

BASE_DIR = Path(__file__).resolve().parent
OUT_PATH = BASE_DIR / "images" / "architecture_diagram.png"
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)


def draw_box(ax, x, y, w, h, title, lines, accent, tint):
    shadow = FancyBboxPatch(
        (x + 0.06, y - 0.06), w, h,
        boxstyle="round,pad=0.06,rounding_size=0.16",
        facecolor="#CBD5E1", edgecolor="none", alpha=0.45, zorder=1,
    )
    ax.add_patch(shadow)

    card = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.06,rounding_size=0.16",
        facecolor="#FFFFFF", edgecolor=accent, linewidth=2.0, zorder=2,
    )
    ax.add_patch(card)

    band_h = 0.52
    band = FancyBboxPatch(
        (x, y + h - band_h), w, band_h,
        boxstyle="round,pad=0.06,rounding_size=0.14",
        facecolor=accent, edgecolor=accent, linewidth=1.0, zorder=3,
    )
    ax.add_patch(band)

    ax.text(
        x + w / 2, y + h - band_h / 2, title,
        ha="center", va="center", fontsize=10, fontweight="bold", color="#FFFFFF", zorder=4,
    )

    cy = y + h - 0.85
    for line in lines:
        ax.text(
            x + w / 2, cy, line,
            ha="center", va="center", fontsize=8.8, color="#334155", zorder=4,
        )
        cy -= 0.36

    ax.text(
        x + w / 2, y + 0.24, "",
        ha="center", va="center", fontsize=8, color=accent,
        bbox=dict(boxstyle="round,pad=0.1", facecolor=tint, edgecolor="none"), zorder=3,
    )


def draw_arrow(ax, x1, y1, x2, y2):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle="-|>,head_length=8,head_width=5",
        color="#475569", linewidth=2.2, zorder=5,
    )
    ax.add_patch(arr)


def main() -> None:
    fig, ax = plt.subplots(figsize=(15.5, 7.6), dpi=300)
    fig.patch.set_facecolor("#F8FAFC")
    ax.set_facecolor("#F8FAFC")
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 8.0)
    ax.axis("off")

    ax.text(
        8.0, 7.45,
        "TaskFlow: Full-Stack Architecture & Automated CI/CD Pipeline",
        ha="center", va="center", fontsize=16.5, fontweight="bold", color="#0F172A",
    )
    ax.text(
        8.0, 7.0,
        "Single-Port FastAPI + Kanban UI Runtime paired with GitHub Actions Test, Lint & Docker Build Automation",
        ha="center", va="center", fontsize=10.2, color="#475569",
    )

    # Row 1: Application Runtime Flow
    ax.text(0.7, 6.32, "APPLICATION RUNTIME ARCHITECTURE (PORT 8000)", fontsize=9.5, fontweight="bold", color="#1E293B")
    draw_box(
        ax, 0.7, 4.15, 4.0, 1.9,
        "1. Frontend Kanban UI",
        ["HTML5 / CSS3 / Vanilla JS", "Create, Filter, Move & Delete", "Served at GET /"],
        "#2563EB", "#DBEAFE",
    )
    draw_box(
        ax, 6.0, 4.15, 4.0, 1.9,
        "2. FastAPI REST Backend",
        ["Pydantic Validation & CORS", "/health & /api/tasks CRUD", "Uvicorn ASGI Server"],
        "#0D9488", "#CCFBF1",
    )
    draw_box(
        ax, 11.3, 4.15, 4.0, 1.9,
        "3. SQLite Persistence",
        ["tasks.db Relational Store", "Timestamps & Status Tracking", "Docker Volume Mount"],
        "#7C3AED", "#EDE9FE",
    )
    draw_arrow(ax, 4.82, 5.10, 5.88, 5.10)
    draw_arrow(ax, 10.12, 5.10, 11.18, 5.10)

    # Row 2: CI/CD Pipeline Flow
    ax.text(0.7, 3.22, "AUTOMATED CI/CD PIPELINE (.github/workflows/ci-cd.yml)", fontsize=9.5, fontweight="bold", color="#1E293B")
    draw_box(
        ax, 0.7, 0.95, 4.0, 1.95,
        "1. GitHub Push / PR",
        ["Branch: main", "Triggers ci-cd.yml", "ubuntu-latest Runner"],
        "#334155", "#E2E8F0",
    )
    draw_box(
        ax, 6.0, 0.95, 4.0, 1.95,
        "2. GitHub Actions CI",
        ["pytest backend/test_main.py", "flake8 Code Linting", "Multi-Stage Docker Build"],
        "#D97706", "#FEF3C7",
    )
    draw_box(
        ax, 11.3, 0.95, 4.0, 1.95,
        "3. Container Deployment",
        ["python:3.12-slim Image", "docker-compose.yml Ready", "Built-in /health Probe"],
        "#059669", "#D1FAE5",
    )
    draw_arrow(ax, 4.82, 1.92, 5.88, 1.92)
    draw_arrow(ax, 10.12, 1.92, 11.18, 1.92)

    fig.tight_layout()
    fig.savefig(OUT_PATH, dpi=300, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Saved diagram -> {OUT_PATH}")


if __name__ == "__main__":
    main()
