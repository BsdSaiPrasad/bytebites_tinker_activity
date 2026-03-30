# ByteBites — Final UML Class Diagram

> Produced using the ByteBites Design Agent with bytebites_spec.md as context.
> Refined from draft_from_copilot.md after reviewing inconsistencies.

---

## Class Diagram

```
+-------------------------------+
|           Customer            |
+-------------------------------+
| - name: str                   |
| - purchase_history: list[Order]|
+-------------------------------+
| + is_valid_user() -> bool     |
| + add_order(order: Order)     |
|     -> None                   |
+-------------------------------+
         |
         | places (0..*)
         v
+-------------------------------+
|            Order              |
+-------------------------------+
| - items: list[MenuItem]       |
+-------------------------------+
| + add_item(item: MenuItem)    |
|     -> None                   |
| + compute_total() -> float    |
+-------------------------------+
         |
         | contains (1..*)
         v
+-------------------------------+
|          MenuItem             |
+-------------------------------+
| - name: str                   |
| - price: float                |
| - category: str               |
| - popularity_rating: float    |
+-------------------------------+
| + __repr__() -> str           |
+-------------------------------+
         ^
         | holds (0..*)
         |
+-------------------------------+
|            Menu               |
+-------------------------------+
| - items: list[MenuItem]       |
+-------------------------------+
| + add_item(item: MenuItem)    |
|     -> None                   |
| + filter_by_category(         |
|     category: str)            |
|     -> list[MenuItem]         |
| + sort_by_popularity()        |
|     -> list[MenuItem]         |
+-------------------------------+
```

---

## Relationships

| From       | To         | Type        | Description                                     |
|------------|------------|-------------|-------------------------------------------------|
| Customer   | Order      | Association | A Customer places zero or more Orders           |
| Order      | MenuItem   | Aggregation | An Order contains one or more MenuItems         |
| Menu       | MenuItem   | Aggregation | A Menu holds zero or more MenuItems             |

---

## Design Decisions

- **Order does not reference Customer directly.** The spec says Order groups items and computes totals. The Customer tracks its own history via `purchase_history`. This avoids a circular reference.
- **Menu and Order are independent.** A user picks items from the Menu to create an Order, but Order does not depend on Menu at runtime.
- **is_valid_user** checks that the customer has a non-empty name and at least one past purchase, matching the spec's requirement to "verify they are real users."
- **popularity_rating** on MenuItem is a float (e.g., 0.0–5.0) allowing decimal precision.

---

## Changes from Draft

- Removed direct association arrow between Menu and Order (not in spec).
- Removed `customer` attribute from Order (spec does not require it; Customer tracks its own orders).
- Clarified `purchase_history` type as `list[Order]`.
