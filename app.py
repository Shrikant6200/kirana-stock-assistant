import csv
import sys

# --- Live-editable thresholds (easy to change during the 10-minute call) ---
DATA_FILE = "Data.csv"
LEAD_TIME_WEEKS = 1.0      # Suppliers visit roughly once a week
LOW_STOCK_RATIO = 0.50     # Flag if Est. Left <= lead-time demand * 0.50
OVERSTOCK_RATIO = 2.00     # Flag if Est. Left >= lead-time demand * 2.00


def load_data(path):
    rows = []
    bad_rows = []
    duplicate_rows = []
    seen = {}

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for line_no, raw in enumerate(reader, start=2):
            try:
                item = (raw.get("Item") or "").strip()
                category = (raw.get("Category") or "").strip()
                location = (raw.get("Location") or "").strip()
                price = float((raw.get("Price") or "").strip())
                sold = int((raw.get("Sold") or "").strip())
                left = int((raw.get("Left") or "").strip())

                if not item or price < 0 or sold < 0 or left < 0:
                    raise ValueError("Empty item name or negative number")

                key = (item.lower(), price)
                if key in seen:
                    duplicate_rows.append((line_no, item, price, seen[key]))
                    continue
                seen[key] = line_no

                rows.append({
                    "key": key,
                    "item": item,
                    "category": category,
                    "price": price,
                    "sold": sold,
                    "left": left,
                    "location": location,
                })
            except Exception as e:
                bad_rows.append((line_no, raw, str(e)))

    return rows, bad_rows, duplicate_rows


def main():
    rows, bad_rows, duplicate_rows = load_data(DATA_FILE)
    if not rows:
        print("No valid rows found.")
        sys.exit(1)

    out_of_stock, low_stock, overstocked, ok_items = [], [], [], []
    for r in rows:
        expected_demand = r["sold"] * LEAD_TIME_WEEKS
        low_limit = expected_demand * LOW_STOCK_RATIO
        high_limit = expected_demand * OVERSTOCK_RATIO

        if r["left"] == 0:
            reason = "Est. Left is 0 — confirm on shelf and reorder"
            out_of_stock.append((r, reason))
        elif expected_demand > 0 and r["left"] <= low_limit:
            coverage = r["left"] / r["sold"]
            reason = (
                f"~{coverage:.2f} wk est. stock left "
                f"(Est. Left {r['left']} <= {low_limit:g}, {LOW_STOCK_RATIO:.0%} of {expected_demand:g} {LEAD_TIME_WEEKS:g}-wk demand)"
            )
            low_stock.append((r, reason))
        elif expected_demand > 0 and r["left"] >= high_limit:
            coverage = r["left"] / r["sold"]
            reason = (
                f"~{coverage:.2f} wk est. stock left "
                f"(Est. Left {r['left']} >= {high_limit:g}, {OVERSTOCK_RATIO:.0%} of {expected_demand:g} {LEAD_TIME_WEEKS:g}-wk demand)"
            )
            overstocked.append((r, reason))
        else:
            ok_items.append(r)

    attention_count = len(out_of_stock) + len(low_stock)

    print("=== Maurya General Store Weekly Restock Report ===")
    print("Note: Sold = last 7 days | Est. Left = estimated remaining (not a physical recount)\n")

    print(f"Summary ({len(rows)} valid items):")
    print(f"  - Out of stock: {len(out_of_stock)} | Low stock: {len(low_stock)} | Slow / overstocked: {len(overstocked)} | OK: {len(ok_items)}")
    print(f"  - Needs reorder attention (out + low): {attention_count} item(s)")
    print(f"  - Skipped: {len(bad_rows)} bad row(s), {len(duplicate_rows)} duplicate row(s)\n")

    print("1. OUT OF STOCK (Confirm & Reorder Immediately):")
    for r, reason in out_of_stock:
        print(f"   - {r['item']} (₹{r['price']:.0f}, {r['location']}) | Weekly Sold: {r['sold']}, Est. Left: {r['left']}")
        print(f"     Why: {reason}")

    print(f"\n2. LOW STOCK (Est. Left <= {LOW_STOCK_RATIO:.0%} of {LEAD_TIME_WEEKS:g}-week demand):")
    for r, reason in low_stock:
        print(f"   - {r['item']} (₹{r['price']:.0f}, {r['location']}) | Weekly Sold: {r['sold']}, Est. Left: {r['left']}")
        print(f"     Why: {reason}")

    print(f"\n3. SLOW / OVERSTOCKED (Est. Left >= {OVERSTOCK_RATIO:.0%} of {LEAD_TIME_WEEKS:g}-week demand):")
    for r, reason in overstocked:
        print(f"   - {r['item']} (₹{r['price']:.0f}, {r['location']}) | Weekly Sold: {r['sold']}, Est. Left: {r['left']}")
        print(f"     Why: {reason}")

    if duplicate_rows:
        print(f"\n[!] Skipped {len(duplicate_rows)} duplicate row(s):")
        for line_no, item, price, first_line in duplicate_rows:
            print(f"   - Line {line_no}: duplicate (item, price) '{item}' (₹{price:.0f}), already seen on line {first_line}")

    if bad_rows:
        print(f"\n[!] Skipped {len(bad_rows)} bad row(s):")
        for line_no, raw, err in bad_rows:
            print(f"   - Line {line_no}: {err} -> {raw}")


if __name__ == "__main__":
    main()
