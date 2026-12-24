# Research

## Problem

A nearby general store owner (Maurya General Store, Malad East, Mumbai) tracks restocking mostly from memory and rough weekly sales estimates. Suppliers visit roughly once a week, so unexpected demand swings or a single delayed salesman visit can wipe out fast-moving snacks and biscuits. At the same time, slow-moving items sit on the shelves and some products risk turning into waste.

Full billing and POS suites are too heavy, costly, and slow to maintain for a small neighborhood counter with mixed packet sizes. The goal is a lightweight, CSV-based restock review script that highlights what needs immediate attention without pretending to replace the owner's judgment.

## Existing Solutions & Why They Do Not Fit

1. **Full POS / ERP billing software (e.g., Vyapar / retail billing suites):** These systems are designed for features such as billing, GST invoicing, inventory management and multi-user operations. They may involve more setup and maintenance than required for a simple weekly stock review at a small counter.

2. **Paper notes / mental estimates:** These have almost no setup cost, but it can be difficult to monitor several products consistently, identify low stock and notice slow-moving items.

## Sources Read

### 1. Zoho Inventory — Reorder Point Guide

Source: https://www.zoho.com/inventory/academy/inventory-management/what-is-a-reorder-point.html

- Explains a reorder point as the stock level at which a business should consider replenishing an item.
- Describes how average usage, supplier lead time and safety stock are used to calculate a reorder point.
- Explains that ordering too late can lead to stockouts, while ordering too early can result in excess stock.
- **Relevance to this project:** This helped provide a basic inventory-management concept for the script. Since suppliers generally visit about once a week, the project compares estimated remaining stock with weekly sales to highlight items that may need attention.
- **Limitation:** The project uses a simple threshold rather than a complete reorder-point formula. Its sales and remaining-stock figures are estimates, so the report should be checked against actual shelf stock before ordering.

### 2. Setuverse — Kirana Store Profit Margins in India (2026): Category-Wise Guide

Source: https://www.setuverse.com/blog/kirana-store-profit-margins

- Discusses differences in gross margins across kirana-store product categories.
- Explains that branded staples can have relatively thin margins compared with some other product categories.
- Highlights slow-moving or dead stock, expiry and stock rotation as factors that can affect store profitability.
- Notes that the figures are indicative industry ranges and can vary depending on the store, location and product mix.
- **Relevance to this project:** This supports the idea of identifying both low-stock and slow-moving or overstocked products for review. The tool should provide information to the shopkeeper rather than automatically recommending that a product be removed.
- **Limitation:** The article's margin figures are general estimates, not verified financial data from Maurya General Store. The project does not calculate profit margins or expiry losses.

## Research Conclusion

The research helped establish why a simple stock-review tool could be useful for a small general store. Reorder-point concepts explain the importance of supplier lead time and expected demand, while kirana retail information highlights the importance of monitoring slow-moving stock and expiry.

Based on these points, the project uses Python and CSV data to identify products that may need restocking attention or further review. It is intended as a basic decision-support tool, not a replacement for physical stock counting or the shopkeeper's experience.
