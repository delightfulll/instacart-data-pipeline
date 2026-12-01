CREATE TABLE orders(
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    store_name VARCHAR(100) NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    status VARCHAR(20) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO orders (
        order_id,
        customer_id,
        store_name,
        amount,
        status,
        created_at,
        updated_at
    )
VALUES (%s, %s, %s, %s, %s, %s, %s) ON CONFLICT (order_id) DO
UPDATE
SET customer_id = EXCLUDED.customer_id,
    store_name = EXCLUDED.store_name,
    amount = EXCLUDED.amount,
    status = EXCLUDED.status,
    updated_at = EXCLUDED.updated_at (record)