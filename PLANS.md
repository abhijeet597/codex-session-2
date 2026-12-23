# PLANS.md - Archived order filtering

Goal: Hide archived orders from order lookups while preserving all non-archived lookups.
Constraints: Keep find_order's signature unchanged, archive only ORD-1004, and add no dependencies.

## Tasks
- [x] Add the archived flag to the orders schema and seed data.
- [x] Update find_order to exclude archived orders.
- [x] Add a test proving ORD-1004 is not returned.
- [x] Verify the other four orders remain available.

## Done when
- python build_db.py and python -m pytest -q both succeed.
