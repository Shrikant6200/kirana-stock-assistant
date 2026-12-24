# Research

## Problem
A nearby general store owner (Maurya General Store, Malad East, Mumbai) tracks restocking mostly from memory and rough weekly sales estimates.
Suppliers visit roughly once a week, so unexpected demand swings or a single delayed salesman visit can wipe out fast-moving snacks and biscuits.
At the same time, slow-moving items sit on the shelves and some products risk turning into waste.
Full billing and POS suites are too heavy, costly, and slow to maintain for a small neighborhood counter with mixed packet sizes.
The goal is a lightweight, CSV-based restock review script that highlights what needs immediate attention without pretending to replace the owner's judgment.

## Existing Solutions & Why They Do Not Fit
1. **Full POS / ERP billing software (e.g., Vyapar / retail billing suites):** Designed for barcode scanning, GST invoicing, and multi-user counters; too much setup and friction for a quick weekly restock check at a small counter.
2. **Paper notes / mental estimates:** Zero setup cost, but hard to spot silent stockouts across 20+ items or notice when remaining stock is well below a week's typical demand.

## Sources Read
1. **Small retail inventory & reorder-point guides:** Explained how basic reorder points compare remaining stock against expected demand during the supplier lead time. Helpful for keeping our threshold simple, though formal formulas assume clean historical sales data that small stores rarely have.
2. **Kirana / neighborhood retail stockout articles:** Highlighted that ultra-low-margin staple items are often kept for customer retention and foot traffic rather than direct profit. Reinforced that a restock tool should flag low stock rather than tell the shopkeeper to drop low-margin items.
