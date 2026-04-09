# ZeeroStock Assignment

This project is a FastAPI application that provides APIs for managing suppliers and their inventory.

## Database Schema

The database consists of two tables: `suppliers` and `inventory`.

### `suppliers` table
- `id`: (Integer, Primary Key) - Unique identifier for the supplier.
- `name`: (String) - Name of the supplier.
- `city`: (String) - City where the supplier is located.

### `inventory` table
- `id`: (Integer, Primary Key) - Unique identifier for the inventory item.
- `supplier_id`: (Integer, Foreign Key to `suppliers.id`) - The supplier of the item.
- `product_name`: (String) - Name of the product.
- `quantity`: (Integer) - The number of items in stock.
- `price`: (Float) - The price of a single item.

### Relationship
- **One-to-Many**: One supplier can have many inventory items. This is represented by the `supplier_id` foreign key in the `inventory` table.

## Why SQL?

I chose a SQL database (PostgreSQL) for this assignment because of the relational nature of the data. The requirement "One supplier → many inventory items" is a classic example of a one-to-many relationship, which is handled very efficiently and naturally by relational databases.

SQL databases provide:
- **Data Integrity**: Foreign key constraints ensure that an inventory item cannot be created without a valid supplier.
- **ACID Compliance**: Guarantees that transactions are processed reliably.
- **Structured Queries**: SQL is a powerful and standard language for querying relational data, making complex queries like the one required in this assignment straightforward.

While a NoSQL database could also be used, a SQL database is a more traditional and often better-suited choice for applications with well-defined schemas and relationships like this one.

## Indexing and Optimization Suggestion

To optimize the query that groups inventory by supplier and sorts by total inventory value, I would recommend creating an index on the `inventory` table.

**Suggestion:** Create a composite index on `(supplier_id, price, quantity)` in the `inventory` table.

```sql
CREATE INDEX idx_inventory_supplier_price_quantity ON inventory (supplier_id, price, quantity);
```

**Reasoning:**
- The `supplier_id` is used in the `JOIN` and `GROUP BY` clauses.
- The `price` and `quantity` columns are used in the calculation of the total value, which is then used for sorting.

This index would allow the database to more quickly locate the data needed for the join, grouping, and sorting operations, significantly improving the performance of the required query, especially as the number of inventory items grows.
