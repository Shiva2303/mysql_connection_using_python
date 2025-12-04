-- ...existing code...
INSERT INTO users (username, password, email) VALUES
('alice', 'password_hash_1', 'alice@example.com'),
('bob',   'password_hash_2', 'bob@example.com');

INSERT INTO posts (user_id, title, content) VALUES
(1, 'Hello World', 'First post content'),
(2, 'Another Post', 'Second post content');

INSERT INTO comments (post_id, user_id, content) VALUES
(1, 2, 'Nice post, Alice'),
(2, 1, 'Thanks Bob');
-- ...existing code...