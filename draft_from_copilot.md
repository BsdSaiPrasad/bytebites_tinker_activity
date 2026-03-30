# ByteBites UML Class Diagram 

## Initial Prompt Used
"Given the ByteBites feature request, generate a UML-style class diagram for the four core classes:
Customer, MenuItem, Menu, and Order. Show attributes, types, and key relationships."

## AI Draft Output

```
+------------------+          +---------------------+
|    Customer      |          |      MenuItem        |
+------------------+          +---------------------+
| - name: str      |          | - name: str          |
| - purchase_history|         | - price: float       |
|   : List[Order]  |          | - category: str      |
+------------------+          | - popularity: float  |
| + is_valid(): bool|         +---------------------+
| + add_order(o)   |          | + __repr__(): str    |
+------------------+          +---------------------+
         |                              |
         |  places                      | contains
         v                              v
+------------------+          +---------------------+
|     Order        |<>------->|       Menu           |
+------------------+  holds   +---------------------+
| - items: List    |          | - items: List        |
|   [MenuItem]     |          |   [MenuItem]         |
| - customer:      |          +---------------------+
|   Customer       |          | + add_item(item)     |
+------------------+          | + filter_by_category |
| + add_item(item) |          |   (cat): List        |
| + compute_total()|          | + sort_by_popularity |
|   : float        |          |   (): List           |
+------------------+          +---------------------+
```

## Issues Noticed in This Draft

1. **Order references Customer** — the spec says an Order groups selected items and computes total. It does not explicitly say Order must store the customer. Added for review.
2. **Menu ↔ Order relationship arrow** — the draft drew an association between Order and Menu which is not described in the spec. Order holds items the user picked; Menu is just the catalog. Relationship removed in final diagram.
3. **`add_order` on Customer** — useful for tracking purchase history but not explicitly required. Kept because spec says "past purchase history" must be tracked.

These issues informed the final revised diagram saved in bytebites_design.md.
