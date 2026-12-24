# Fieldwork

- **Business Name:** Maurya General Store
- **Location:** Mumbai, Maharashtra, India
- **Date & Visit Window:** Tuesday, 22 December 2026 | 6:08 PM – 6:34 PM (26 minutes on-site)
- **Photos:** `photos/photo1_0608pm.jpeg`, `photos/photo2_0634pm.jpeg` (GPS Map Camera timestamped)

## Conversation
- **Person & Role:** Nikit Maurya, Owner / Shopkeeper
- **3 things they said:**
  1. Some products turn into waste if they do not sell in time.
  2. There is no single item that always runs out first (chocolates/Cadbury and biscuits rotate depending on demand), and if a weekly salesman misses a visit, stock runs out.
  3. Order quantities are decided mostly by rough estimates of weekly sales rather than a fixed system.
- **1 thing that surprised me:** Even though some items only give about 2%–4% profit margin, he still keeps them in stock so customers keep coming back and to maintain goodwill.

## Data Collection Note (`Data.csv`)
- Collected **24 real product entries** directly at the store counter and racks across 6 columns: `Item`, `Category`, `Price`, `Sold`, `Left`, `Location`.
- **`Sold` period:** Weekly sales (quantity sold over the last 7 days).
- **`Left` meaning:** Estimated remaining quantity (not a full physical recount), so flagged items should be checked on the shelf before ordering.
- **Quirks preserved as recorded:** Real non-round counts (e.g., 19, 16, 11, 31), two separate `Parle-G` price tiers (₹5 and ₹10), and trailing spaces in some text cells (handled by `.strip()` in `app.py`).
