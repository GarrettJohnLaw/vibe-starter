-- SQL practice: talking to a database.
--
-- Run them all:       npm run db:examples       (needs `npm run db:seed` once first)
-- Run your own:       npm run sql -- "SELECT * FROM customers"
--
-- SQL reads almost like English: SELECT these columns FROM this table WHERE this is true.
-- Each lesson below is a comment followed by one query. Try changing them!

-- 1. Everything in a table
-- `*` means "all columns". This is how you peek at a table.
SELECT * FROM customers;

-- 2. Just some columns
SELECT name, city FROM customers;

-- 3. WHERE: only rows that match
-- Text goes in 'single quotes'.
SELECT name, city FROM customers WHERE city = 'Austin';

-- 4. WHERE with numbers
SELECT name, price FROM menu_items WHERE price < 4;

-- 5. AND / OR: combine conditions
SELECT name, category, price FROM menu_items
WHERE category = 'coffee' AND price >= 4.5;

-- 6. LIKE: find text containing a word
-- `%` means "anything here", so '%Latte%' matches any name containing Latte.
SELECT name, price FROM menu_items WHERE name LIKE '%Latte%';

-- 7. IN: match any value in a list
SELECT name, city FROM customers WHERE city IN ('Denver', 'Portland');

-- 8. ORDER BY: sort the results
-- DESC = biggest first. ASC (the default) = smallest first.
SELECT name, price FROM menu_items ORDER BY price DESC;

-- 9. LIMIT: only the first few rows
-- The 3 most expensive items:
SELECT name, price FROM menu_items ORDER BY price DESC LIMIT 3;

-- 10. COUNT: how many rows?
SELECT COUNT(*) AS number_of_customers FROM customers;

-- 11. Totals and averages
-- `AS` gives a result column a friendly name.
SELECT
  MIN(price)           AS cheapest,
  MAX(price)           AS priciest,
  ROUND(AVG(price), 2) AS average_price
FROM menu_items;

-- 12. GROUP BY: one result row per group
-- How many items, and the average price, in each category:
SELECT category, COUNT(*) AS items, ROUND(AVG(price), 2) AS average_price
FROM menu_items
GROUP BY category;

-- 13. HAVING: filter groups (WHERE filters rows; HAVING filters groups)
-- Cities with more than one customer:
SELECT city, COUNT(*) AS customers
FROM customers
GROUP BY city
HAVING COUNT(*) > 1;

-- 14. JOIN: combine two tables
-- An order only stores customer_id (a number). JOIN looks up the matching customer
-- so we can show their name. `o` and `c` are short nicknames for the tables.
SELECT o.id AS order_id, c.name, o.ordered_on
FROM orders o
JOIN customers c ON c.id = o.customer_id;

-- 15. Joining three tables
-- Who bought what, and what it cost.
SELECT
  c.name,
  m.name                AS item,
  o.quantity,
  o.quantity * m.price  AS total
FROM orders o
JOIN customers  c ON c.id = o.customer_id
JOIN menu_items m ON m.id = o.menu_item_id
ORDER BY o.ordered_on;

-- 16. JOIN + GROUP BY: total spent by each customer
SELECT c.name, ROUND(SUM(o.quantity * m.price), 2) AS total_spent
FROM orders o
JOIN customers  c ON c.id = o.customer_id
JOIN menu_items m ON m.id = o.menu_item_id
GROUP BY c.id
ORDER BY total_spent DESC;

-- 17. LEFT JOIN: keep rows even when there's no match
-- A normal JOIN drops customers with no orders. LEFT JOIN keeps every customer,
-- and fills the order columns with NULL (meaning "nothing") when there's no match.
-- Customers who have never ordered:
SELECT c.name
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
WHERE o.id IS NULL;

-- 18. Same idea: menu items nobody has ordered
SELECT m.name
FROM menu_items m
LEFT JOIN orders o ON o.menu_item_id = m.id
WHERE o.id IS NULL;

-- 19. Most popular items
SELECT m.name, SUM(o.quantity) AS number_sold
FROM orders o
JOIN menu_items m ON m.id = o.menu_item_id
GROUP BY m.id
ORDER BY number_sold DESC
LIMIT 3;

-- 20. A query inside a query (subquery)
-- Items that cost more than the average price:
SELECT name, price FROM menu_items
WHERE price > (SELECT AVG(price) FROM menu_items);

-- 21. Dates
-- Dates stored as 'YYYY-MM-DD' text sort and compare correctly. Orders in July:
SELECT id, ordered_on FROM orders
WHERE ordered_on BETWEEN '2026-07-01' AND '2026-07-31';

-- 22. Sales per month
-- strftime('%Y-%m', date) turns '2026-07-12' into '2026-07'.
SELECT strftime('%Y-%m', o.ordered_on) AS month,
       ROUND(SUM(o.quantity * m.price), 2) AS revenue
FROM orders o
JOIN menu_items m ON m.id = o.menu_item_id
GROUP BY month;

-- ── Changing data ──────────────────────────────────────────────────────────────
-- When run with `npm run db:examples`, these are undone afterwards, so your data
-- is never changed. With `npm run sql -- --write "..."` they are real.

-- 23. INSERT: add a row
INSERT INTO menu_items (name, category, price) VALUES ('Matcha Latte', 'tea', 5.50);

-- 24. UPDATE: change rows
-- ⚠️ ALWAYS include WHERE. Without it, EVERY row changes.
UPDATE menu_items SET price = 3.25 WHERE name = 'Espresso';

-- 25. DELETE: remove rows
-- ⚠️ ALWAYS include WHERE. Without it, EVERY row is deleted.
DELETE FROM menu_items WHERE name = 'Matcha Latte';
