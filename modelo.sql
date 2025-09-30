DROP DATABASE IF EXISTS tkinterdb;
CREATE DATABASE tkinterdb;
USE tkinterdb;

CREATE DATABASE IF NOT EXISTS tkinterdb;
USE tkinterdb;

CREATE TABLE IF NOT EXISTS produtos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    preco DECIMAL(10,2) NOT NULL
);

CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    senha VARCHAR(50) NOT NULL
);

-- Usuário pra conseguir rodar
INSERT INTO usuarios (username, senha) VALUES ('teste', '123')
    ON DUPLICATE KEY UPDATE username=username;
