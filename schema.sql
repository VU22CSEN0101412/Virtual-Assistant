CREATE TABLE items (
    id SERIAL PRIMARY KEY,
    item_name VARCHAR(100),
    description TEXT,
    category VARCHAR(100),
    quantity INTEGER,
    price NUMERIC(10, 2)
);
