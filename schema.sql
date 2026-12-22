CREATE DATABASE IF NOT EXISTS agentic_ai_db;

USE agentic_ai_db;

CREATE TABLE IF NOT EXISTS agent_history (

    id INT AUTO_INCREMENT PRIMARY KEY,

    user_instruction TEXT NOT NULL,

    tool_used VARCHAR(100),

    result TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

"The application account was created separately by the administrator and given restricted permissions:
GRANT SELECT, INSERT, UPDATE, DELETE
ON agentic_ai_db.*
TO 'agentic_user'@'localhost';"