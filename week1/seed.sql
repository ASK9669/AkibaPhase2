-- Sample knowledge-base data. Run after schema.sql on an empty database.

INSERT INTO users (fname, lname, email, password_hash, role) VALUES
    ('Amina', 'Otieno', 'amina.otieno@example.com', 'seed_hash_amina', 'admin'),
    ('Brian', 'Kamau', 'brian.kamau@example.com', 'seed_hash_brian', 'editor'),
    ('Chloe', 'Mwangi', 'chloe.mwangi@example.com', 'seed_hash_chloe', 'editor'),
    ('Daniel', 'Njoroge', 'daniel.njoroge@example.com', 'seed_hash_daniel', 'user'),
    ('Fatima', 'Hassan', 'fatima.hassan@example.com', 'seed_hash_fatima', 'user');

INSERT INTO categories (name, description) VALUES
    ('Programming', 'Programming languages, tools, and core software development techniques.'),
    ('Web Development', 'Guides for building and maintaining web applications.'),
    ('Databases', 'Relational database design, SQL, and data management.'),
    ('API & Architecture', 'API design, service architecture, and application security.'),
    ('Quality Engineering', 'Testing practices, code quality, and reliable software delivery.');

INSERT INTO tags (name) VALUES
    ('python'),
    ('django'),
    ('postgresql'),
    ('api'),
    ('software-engineering'),
    ('database-design'),
    ('authentication'),
    ('testing'),
    ('performance'),
    ('security'),
    ('sql'),
    ('deployment');

INSERT INTO documents (title, content, user_id, category_id) VALUES
    (
        'Python: Practical Type Hints',
        'Use type hints to make function contracts easier to understand and catch mismatched values with a static checker. Prefer built-in generics such as list[str] on supported Python versions, and use Optional types only when a value can genuinely be absent. Keep annotations aligned with runtime behavior.',
        (SELECT id FROM users WHERE email = 'amina.otieno@example.com'),
        (SELECT id FROM categories WHERE name = 'Programming')
    ),
    (
        'Python Project Layout and Virtual Environments',
        'Keep application code in a clearly named package, tests in a dedicated test directory, and project configuration at the repository root. Create an isolated virtual environment for each project and record direct dependencies in a lockable dependency manifest. This prevents local packages from leaking between projects.',
        (SELECT id FROM users WHERE email = 'brian.kamau@example.com'),
        (SELECT id FROM categories WHERE name = 'Programming')
    ),
    (
        'Python Exceptions and Structured Logging',
        'Raise specific exceptions when a caller can take corrective action, and preserve the original exception when adding context. Log operational failures once at the appropriate boundary with useful identifiers, but never include passwords, tokens, or other secrets in log messages.',
        (SELECT id FROM users WHERE email = 'chloe.mwangi@example.com'),
        (SELECT id FROM categories WHERE name = 'Programming')
    ),
    (
        'Python Iterators and Generators',
        'Generators yield values lazily, which is useful when processing large files or streams without retaining every result in memory. Document whether iteration is repeatable and how resource cleanup is handled, especially when a generator wraps an open file or network response.',
        (SELECT id FROM users WHERE email = 'daniel.njoroge@example.com'),
        (SELECT id FROM categories WHERE name = 'Programming')
    ),
    (
        'Django Application Structure',
        'Split a Django project into apps around cohesive domain responsibilities. Keep request handling in views, validation in forms or serializers, and reusable business rules in service functions or model methods. Register only the settings and apps required for each deployment environment.',
        (SELECT id FROM users WHERE email = 'fatima.hassan@example.com'),
        (SELECT id FROM categories WHERE name = 'Web Development')
    ),
    (
        'Django Models and Database Migrations',
        'Treat model changes and migrations as versioned application changes. Generate a migration after modifying a model, inspect the operations before committing, and apply migrations in a tested deployment step. For data migrations, use historical model versions and make the operation safe for the expected dataset size.',
        (SELECT id FROM users WHERE email = 'amina.otieno@example.com'),
        (SELECT id FROM categories WHERE name = 'Web Development')
    ),
    (
        'Django Views, Templates, and Request Validation',
        'Validate and normalize user-controlled input before using it in application logic. Keep templates focused on presentation and rely on framework escaping for untrusted values. Return clear status codes and avoid exposing internal exception details to clients.',
        (SELECT id FROM users WHERE email = 'brian.kamau@example.com'),
        (SELECT id FROM categories WHERE name = 'Web Development')
    ),
    (
        'Serving Static and Uploaded Files',
        'Static assets should be collected and served through the production asset pipeline or a dedicated static-file service. Treat user uploads as untrusted: validate allowed formats and size, use generated storage names, and do not execute uploaded content as application code.',
        (SELECT id FROM users WHERE email = 'chloe.mwangi@example.com'),
        (SELECT id FROM categories WHERE name = 'Web Development')
    ),
    (
        'PostgreSQL Indexes for Common Queries',
        'Add indexes to support measured query patterns, especially frequent filters and joins. Use EXPLAIN (ANALYZE, BUFFERS) with representative data to understand plans, and account for the additional storage and write cost of every index. Recheck plans after major changes in data volume.',
        (SELECT id FROM users WHERE email = 'daniel.njoroge@example.com'),
        (SELECT id FROM categories WHERE name = 'Databases')
    ),
    (
        'Relational Database Normalization',
        'Represent each fact once where practical, use primary keys to identify rows, and express relationships with foreign keys. Normalize repeating and dependent data to reduce update anomalies, then denormalize only when measured performance or reporting requirements justify the trade-off.',
        (SELECT id FROM users WHERE email = 'fatima.hassan@example.com'),
        (SELECT id FROM categories WHERE name = 'Databases')
    ),
    (
        'Transactions and Isolation in PostgreSQL',
        'Group related changes in a transaction so they commit or roll back together. Choose isolation behavior based on the consistency requirements of the operation, and keep transactions short to reduce lock contention. Applications should handle serialization failures or deadlocks with bounded retries where appropriate.',
        (SELECT id FROM users WHERE email = 'amina.otieno@example.com'),
        (SELECT id FROM categories WHERE name = 'Databases')
    ),
    (
        'Safe SQL Queries and Parameterization',
        'Pass user-supplied values as parameters through the database driver instead of interpolating them into SQL strings. Parameterization separates query structure from data and prevents input from changing the meaning of a query. Use explicit column lists and least-privilege database roles.',
        (SELECT id FROM users WHERE email = 'brian.kamau@example.com'),
        (SELECT id FROM categories WHERE name = 'Databases')
    ),
    (
        'REST API Resource and Endpoint Design',
        'Model endpoints around resources and use HTTP methods consistently for reads, creation, replacement, and deletion. Return appropriate status codes and a predictable error shape. Document pagination, filtering, and sorting behavior so clients can use the API without relying on implementation details.',
        (SELECT id FROM users WHERE email = 'chloe.mwangi@example.com'),
        (SELECT id FROM categories WHERE name = 'API & Architecture')
    ),
    (
        'Versioning and Evolving an API',
        'Prefer additive changes that preserve existing client behavior. When a breaking change is unavoidable, publish a migration path, give consumers a clear deprecation period, and monitor adoption before removing the old contract. Keep API examples and automated contract checks current.',
        (SELECT id FROM users WHERE email = 'daniel.njoroge@example.com'),
        (SELECT id FROM categories WHERE name = 'API & Architecture')
    ),
    (
        'Authentication and Session Management',
        'Authentication establishes who a user is; authorization determines what that user may do. Store password verifiers using a dedicated password-hashing algorithm, rotate session identifiers after login, and set secure cookie attributes. Enforce authorization checks on every protected operation.',
        (SELECT id FROM users WHERE email = 'fatima.hassan@example.com'),
        (SELECT id FROM categories WHERE name = 'API & Architecture')
    ),
    (
        'Designing Idempotent API Operations',
        'For operations that may be retried after a network failure, define how duplicate requests are recognized and handled. An idempotency key can associate retries with a stored result, while database constraints protect against duplicate state changes. Document key lifetime and conflict behavior.',
        (SELECT id FROM users WHERE email = 'amina.otieno@example.com'),
        (SELECT id FROM categories WHERE name = 'API & Architecture')
    ),
    (
        'A Practical Testing Pyramid',
        'Use a fast unit-test foundation for isolated business rules, integration tests for important boundaries such as the database, and a smaller set of end-to-end tests for critical user journeys. Keep tests deterministic and avoid duplicating the same assertion at every layer.',
        (SELECT id FROM users WHERE email = 'brian.kamau@example.com'),
        (SELECT id FROM categories WHERE name = 'Quality Engineering')
    ),
    (
        'Testing Django Applications',
        'Test model constraints and business behavior directly, then exercise views through the framework test client for request and response behavior. Use a test database and factories or focused fixtures to create understandable records. Include permission-denied and invalid-input cases.',
        (SELECT id FROM users WHERE email = 'chloe.mwangi@example.com'),
        (SELECT id FROM categories WHERE name = 'Quality Engineering')
    ),
    (
        'Reliable Continuous Integration Checks',
        'A useful CI pipeline installs locked dependencies, runs formatting or lint checks, executes tests, and reports failures with enough context to reproduce them. Keep required checks consistent with local development and avoid allowing flaky tests to obscure genuine regressions.',
        (SELECT id FROM users WHERE email = 'daniel.njoroge@example.com'),
        (SELECT id FROM categories WHERE name = 'Quality Engineering')
    ),
    (
        'Code Review Checklist for Maintainable Changes',
        'Review changes for correctness, clear naming, appropriate error handling, and compatibility with existing behavior. Check that tests cover the changed behavior and that configuration or documentation is updated when needed. Keep feedback specific and focused on actionable risks.',
        (SELECT id FROM users WHERE email = 'fatima.hassan@example.com'),
        (SELECT id FROM categories WHERE name = 'Quality Engineering')
    );

INSERT INTO document_tags (document_id, tag_id)
SELECT documents.id, tags.id
FROM (
    VALUES
        ('Python: Practical Type Hints', 'python'),
        ('Python: Practical Type Hints', 'software-engineering'),
        ('Python Project Layout and Virtual Environments', 'python'),
        ('Python Project Layout and Virtual Environments', 'deployment'),
        ('Python Exceptions and Structured Logging', 'python'),
        ('Python Exceptions and Structured Logging', 'security'),
        ('Python Iterators and Generators', 'python'),
        ('Python Iterators and Generators', 'performance'),
        ('Django Application Structure', 'django'),
        ('Django Application Structure', 'software-engineering'),
        ('Django Models and Database Migrations', 'django'),
        ('Django Models and Database Migrations', 'postgresql'),
        ('Django Views, Templates, and Request Validation', 'django'),
        ('Django Views, Templates, and Request Validation', 'security'),
        ('Serving Static and Uploaded Files', 'django'),
        ('Serving Static and Uploaded Files', 'deployment'),
        ('Serving Static and Uploaded Files', 'security'),
        ('PostgreSQL Indexes for Common Queries', 'postgresql'),
        ('PostgreSQL Indexes for Common Queries', 'performance'),
        ('Relational Database Normalization', 'database-design'),
        ('Relational Database Normalization', 'postgresql'),
        ('Transactions and Isolation in PostgreSQL', 'postgresql'),
        ('Transactions and Isolation in PostgreSQL', 'database-design'),
        ('Safe SQL Queries and Parameterization', 'sql'),
        ('Safe SQL Queries and Parameterization', 'security'),
        ('REST API Resource and Endpoint Design', 'api'),
        ('REST API Resource and Endpoint Design', 'software-engineering'),
        ('Versioning and Evolving an API', 'api'),
        ('Versioning and Evolving an API', 'testing'),
        ('Authentication and Session Management', 'authentication'),
        ('Authentication and Session Management', 'security'),
        ('Designing Idempotent API Operations', 'api'),
        ('Designing Idempotent API Operations', 'postgresql'),
        ('A Practical Testing Pyramid', 'testing'),
        ('A Practical Testing Pyramid', 'software-engineering'),
        ('Testing Django Applications', 'testing'),
        ('Testing Django Applications', 'django'),
        ('Reliable Continuous Integration Checks', 'testing'),
        ('Reliable Continuous Integration Checks', 'deployment'),
        ('Code Review Checklist for Maintainable Changes', 'software-engineering'),
        ('Code Review Checklist for Maintainable Changes', 'testing')
) AS sample_tags(document_title, tag_name)
JOIN documents ON documents.title = sample_tags.document_title
JOIN tags ON tags.name = sample_tags.tag_name;