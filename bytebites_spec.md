# ByteBites System Specification

# Client Feature Request
We need to build the backend logic for the ByteBites app. The system needs to manage our customers, tracking their names and their past purchase history so the system can verify they are real users.

These customers need to browse specific food items (like a "Spicy Burger" or "Large Soda"), so we must track the name, price, category, and popularity rating for every item we sell.

We also need a way to manage the full collection of items — a digital list that holds all items and lets us filter by category such as "Drinks" or "Desserts".

Finally, when a user picks items, we need to group them into a single transaction. This transaction object should store the selected items and compute the total cost.

---
## Candidate Classes

Based on the feature request, the four core data objects the system must model are:

1. **Customer** — Represents a registered user of the app. Stores their name and a history of past purchases. Includes logic to verify the user is legitimate (e.g., has a name and has made prior orders).

2. **MenuItem** — Represents a single food or drink item available for purchase. Tracks name, price, category (e.g., "Burgers", "Drinks", "Desserts"), and a popularity rating.

3. **Menu** — A digital catalog that holds the full collection of MenuItem objects. Supports filtering items by category and sorting by popularity rating.

4. **Order** — A single transaction grouping one or more MenuItems selected by a customer. Responsible for computing the total cost of all selected items.
