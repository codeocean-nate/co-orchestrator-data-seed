"""Generate demo-data/sales_data.xlsx for the Code Ocean orchestration demo.

Produces a two-sheet workbook with a seeded RNG so every run is identical:
  - "transactions":     500 rows of plausible retail sales data
  - "regional_targets": 16 rows (4 regions x 4 quarters)

In the demo, this file is uploaded to Code Ocean as a data asset; the step-1
capsule then sees it mounted read-only under /data/<mount>/ at run time.
"""

from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

OUT_PATH = Path(__file__).resolve().parent / "sales_data.xlsx"

REGIONS = ["North", "South", "East", "West"]

# 10 plausible products spread over 4 categories, each with a base price.
PRODUCTS = [
    ("Aurora Wireless Headphones", "Electronics", 89.99),
    ("Volt USB-C Fast Charger", "Electronics", 24.50),
    ("PixelView 27in Monitor", "Electronics", 249.00),
    ("ErgoFlex Desk Chair", "Office", 179.95),
    ("StandMaster Laptop Riser", "Office", 42.00),
    ("Inkwell Gel Pens 12-Pack", "Office", 11.25),
    ("BrewMate Coffee Grinder", "Kitchen", 64.99),
    ("ThermoSip Travel Mug", "Kitchen", 21.75),
    ("TrailBlaze Daypack", "Outdoor", 74.50),
    ("Summit Insulated Bottle", "Outdoor", 29.99),
]


def make_transactions(rng: np.random.Generator, n_rows: int = 500) -> pd.DataFrame:
    """Build the 500-row transactions sheet (dates span all of 2025)."""
    start = date(2025, 1, 1)
    day_offsets = rng.integers(0, 365, size=n_rows)  # 2025-01-01 .. 2025-12-31
    product_idx = rng.integers(0, len(PRODUCTS), size=n_rows)

    names = np.array([p[0] for p in PRODUCTS])
    categories = np.array([p[1] for p in PRODUCTS])
    base_prices = np.array([p[2] for p in PRODUCTS])

    units_sold = rng.integers(1, 51, size=n_rows)
    # Jitter each sale's unit price +/-10% around the product's base price.
    unit_price = np.round(base_prices[product_idx] * rng.uniform(0.9, 1.1, size=n_rows), 2)

    df = pd.DataFrame(
        {
            "date": [start + timedelta(days=int(d)) for d in day_offsets],
            "region": rng.choice(REGIONS, size=n_rows),
            "product": names[product_idx],
            "category": categories[product_idx],
            "units_sold": units_sold.astype(int),
            "unit_price": unit_price,
            "revenue": np.round(units_sold * unit_price, 2),
        }
    )
    return df.sort_values("date").reset_index(drop=True)


def make_regional_targets(rng: np.random.Generator) -> pd.DataFrame:
    """Build the 16-row regional_targets sheet (4 regions x Q1-Q4)."""
    rows = []
    for region in REGIONS:
        for quarter in ["Q1", "Q2", "Q3", "Q4"]:
            rows.append(
                {
                    "region": region,
                    "quarter": quarter,
                    "target_revenue": float(rng.integers(40, 90) * 1000),
                }
            )
    return pd.DataFrame(rows)


def main() -> None:
    rng = np.random.default_rng(42)  # seeded: identical output on every run
    transactions = make_transactions(rng)
    targets = make_regional_targets(rng)

    with pd.ExcelWriter(OUT_PATH, engine="openpyxl") as writer:
        transactions.to_excel(writer, sheet_name="transactions", index=False)
        targets.to_excel(writer, sheet_name="regional_targets", index=False)

    print(f"Wrote {OUT_PATH}")
    print(f"  transactions:     {len(transactions)} rows")
    print(f"  regional_targets: {len(targets)} rows")


if __name__ == "__main__":
    main()
