-- 1. Count documents created by each user, including users with no documents.
SELECT
    u.id AS user_id,
    u.fname,
    u.lname,
    COUNT(d.id) AS document_count
FROM users AS u
LEFT JOIN documents AS d
    ON d.user_id = u.id
GROUP BY u.id, u.fname, u.lname
ORDER BY document_count DESC, u.lname, u.fname;

-- 2. Compare document volume and average content length across categories.
SELECT
    c.id AS category_id,
    c.name AS category_name,
    COUNT(d.id) AS document_count,
    ROUND(AVG(CHAR_LENGTH(d.content)), 1) AS average_content_characters
FROM categories AS c
LEFT JOIN documents AS d
    ON d.category_id = c.id
GROUP BY c.id, c.name
ORDER BY document_count DESC, c.name;

-- 3. Rank tags by how many documents use each tag.
SELECT
    t.id AS tag_id,
    t.name AS tag_name,
    COUNT(dt.document_id) AS document_count
FROM tags AS t
LEFT JOIN document_tags AS dt
    ON dt.tag_id = t.id
GROUP BY t.id, t.name
ORDER BY document_count DESC, t.name;

-- 4. Find users who have created more than three documents.
SELECT
    u.id AS user_id,
    u.fname,
    u.lname,
    COUNT(d.id) AS document_count
FROM users AS u
JOIN documents AS d
    ON d.user_id = u.id
GROUP BY u.id, u.fname, u.lname
HAVING COUNT(d.id) > 3
ORDER BY document_count DESC, u.lname, u.fname;

-- 5. Summarize monthly document activity and the number of contributing users.
SELECT
    DATE_TRUNC('month', d.created_at) AS month,
    c.name AS category_name,
    COUNT(d.id) AS document_count,
    COUNT(DISTINCT u.id) AS contributor_count
FROM documents AS d
JOIN users AS u
    ON u.id = d.user_id
JOIN categories AS c
    ON c.id = d.category_id
GROUP BY DATE_TRUNC('month', d.created_at), c.id, c.name
ORDER BY month DESC, c.name;
