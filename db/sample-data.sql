-- Sample data: a tiny café with customers, a menu, and orders.
-- Load it with:  npm run db:seed   (safe to run again; it resets only these 3 tables)
-- Then practice with the queries in db/practice-queries.sql.
--
-- How the tables connect:
--   customers  ←─ orders.customer_id
--   menu_items ←─ orders.menu_item_id
-- Each order row says "this customer bought this many of this menu item on this day".

DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS menu_items;

CREATE TABLE customers (
  id        INTEGER PRIMARY KEY,
  name      TEXT NOT NULL,
  city      TEXT NOT NULL,
  joined_on TEXT NOT NULL          -- dates are text in YYYY-MM-DD form
);

CREATE TABLE menu_items (
  id       INTEGER PRIMARY KEY,
  name     TEXT NOT NULL,
  category TEXT NOT NULL,          -- 'coffee', 'tea', or 'food'
  price    REAL NOT NULL           -- in dollars
);

CREATE TABLE orders (
  id           INTEGER PRIMARY KEY,
  customer_id  INTEGER NOT NULL REFERENCES customers(id),
  menu_item_id INTEGER NOT NULL REFERENCES menu_items(id),
  quantity     INTEGER NOT NULL DEFAULT 1,
  ordered_on   TEXT NOT NULL
);

INSERT INTO customers (id, name, city, joined_on) VALUES
  (1, 'Ava Martinez',  'Austin',   '2026-01-15'),
  (2, 'Ben Okafor',    'Denver',   '2026-02-03'),
  (3, 'Chloe Nguyen',  'Austin',   '2026-02-20'),
  (4, 'Diego Russo',   'Portland', '2026-03-08'),
  (5, 'Emma Schmidt',  'Denver',   '2026-04-11'),
  (6, 'Farah Haddad',  'Portland', '2026-05-30');  -- Farah hasn't ordered yet

INSERT INTO menu_items (id, name, category, price) VALUES
  (1, 'Espresso',          'coffee', 3.00),
  (2, 'Latte',             'coffee', 4.50),
  (3, 'Oat Milk Latte',    'coffee', 5.25),
  (4, 'Cold Brew',         'coffee', 4.75),
  (5, 'Green Tea',         'tea',    3.25),
  (6, 'Chai Latte',        'tea',    4.75),
  (7, 'Blueberry Muffin',  'food',   3.50),
  (8, 'Avocado Toast',     'food',   8.95);  -- nobody has ordered this yet

INSERT INTO orders (customer_id, menu_item_id, quantity, ordered_on) VALUES
  (1, 2, 1, '2026-06-01'),
  (1, 7, 2, '2026-06-01'),
  (2, 1, 2, '2026-06-02'),
  (3, 3, 1, '2026-06-02'),
  (3, 6, 1, '2026-06-09'),
  (4, 4, 1, '2026-06-10'),
  (1, 2, 1, '2026-06-15'),
  (5, 5, 1, '2026-06-16'),
  (5, 7, 1, '2026-06-16'),
  (2, 4, 1, '2026-07-01'),
  (3, 3, 2, '2026-07-04'),
  (4, 1, 1, '2026-07-05'),
  (1, 6, 1, '2026-07-12'),
  (2, 2, 3, '2026-07-20');
