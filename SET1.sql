SELECT o.id AS order_id, COALESCE(SUM(ol.qty * ol.unit_cents), 0)
FROM orders AS o LEFT JOIN order_lines AS ol 
ON ol.order_id = o.id
WHERE o.id = %s AND o.tenant_id = %s
GROUP BY o.id;