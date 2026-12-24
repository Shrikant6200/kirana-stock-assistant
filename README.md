# General Store Stock & Reorder Helper

A lightweight Python script built for **Nikit Maurya** at **Maurya General Store** (Mumbai, Maharashtra, India) on **22 December 2026** to review weekly stock levels from a flat CSV (`Data.csv`) without complex POS software.

## How to Run
```bash
python app.py
```

## Real Output
```text
=== Maurya General Store Weekly Restock Report ===
Note: Sold = last 7 days | Est. Left = estimated remaining (not a physical recount)

Summary (24 valid items):
  - Out of stock: 0 | Low stock: 5 | Slow / overstocked: 6 | OK: 13
  - Needs reorder attention (out + low): 5 item(s)
  - Skipped: 0 bad row(s), 0 duplicate row(s)

1. OUT OF STOCK (Confirm & Reorder Immediately):

2. LOW STOCK (Est. Left <= 50% of 1-week demand):
   - Parle-G Gold (₹10, Side rack) | Weekly Sold: 19, Est. Left: 6
     Why: ~0.32 wk est. stock left (Est. Left 6 <= 9.5, 50% of 19 1-wk demand)
   - Marie Gold (₹5, Side rack) | Weekly Sold: 16, Est. Left: 4
     Why: ~0.25 wk est. stock left (Est. Left 4 <= 8, 50% of 16 1-wk demand)
   - Yippee (₹5, Hanging Strip) | Weekly Sold: 16, Est. Left: 8
     Why: ~0.50 wk est. stock left (Est. Left 8 <= 8, 50% of 16 1-wk demand)
   - Panjunami Breakfast (₹5, Hanging Strip) | Weekly Sold: 20, Est. Left: 4
     Why: ~0.20 wk est. stock left (Est. Left 4 <= 10, 50% of 20 1-wk demand)
   - Panjunami Noodle (₹5, Hanging Strip) | Weekly Sold: 18, Est. Left: 6
     Why: ~0.33 wk est. stock left (Est. Left 6 <= 9, 50% of 18 1-wk demand)

3. SLOW / OVERSTOCKED (Est. Left >= 200% of 1-week demand):
   - Dove (₹1, Hanging Strip) | Weekly Sold: 6, Est. Left: 19
     Why: ~3.17 wk est. stock left (Est. Left 19 >= 12, 200% of 6 1-wk demand)
   - Thumbs up (₹35, Fridge) | Weekly Sold: 5, Est. Left: 10
     Why: ~2.00 wk est. stock left (Est. Left 10 >= 10, 200% of 5 1-wk demand)
   - Frooti (₹10, Fridge) | Weekly Sold: 10, Est. Left: 20
     Why: ~2.00 wk est. stock left (Est. Left 20 >= 20, 200% of 10 1-wk demand)
   - Maaza (₹40, Fridge) | Weekly Sold: 5, Est. Left: 15
     Why: ~3.00 wk est. stock left (Est. Left 15 >= 10, 200% of 5 1-wk demand)
   - Too Yum Lemon (₹5, Hanging Strip) | Weekly Sold: 6, Est. Left: 18
     Why: ~3.00 wk est. stock left (Est. Left 18 >= 12, 200% of 6 1-wk demand)
   - Balaji Aloo Bhujia (₹5, Hanging Strip) | Weekly Sold: 6, Est. Left: 18
     Why: ~3.00 wk est. stock left (Est. Left 18 >= 12, 200% of 6 1-wk demand)
```

## What It Gets Wrong / Should Not Be Trusted For
- **Estimated stock counts:** `Left` is an estimated remaining quantity (not a full physical recount), so flagged items should be verified on the shelf before ordering.
- **Single-week snapshot:** `Sold` reflects one week of sales only; it cannot predict festival spikes, weather swings, or sudden demand changes.
- **No expiry or damage tracking:** It does not know which items are close to expiring or turning into waste.
- **No supplier minimums or margin rules:** It flags low stock mechanically and does not replace Nikit's judgment on keeping low-margin (2%–4%) items for customer goodwill.

## Demo Video
3-minute screen recording: https://drive.google.com/file/d/11WX6fBApUZVsy0nosMtHlJDF7t1Y9zb5/view?usp=sharing

