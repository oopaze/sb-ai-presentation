-- Role read-only que o MCP usa pra todas as queries.
-- Não pode escrever, não pode alterar schema, não pode acessar tabelas de sistema.

CREATE ROLE mcp_readonly WITH LOGIN PASSWORD 'mcp_readonly_pw';

-- Conceder uso do schema public (necessário pra SELECT)
GRANT USAGE ON SCHEMA public TO mcp_readonly;

-- Permitir SELECT em todas as tabelas existentes
GRANT SELECT ON ALL TABLES IN SCHEMA public TO mcp_readonly;

-- Permitir SELECT em tabelas criadas posteriormente (snapshot vai criar tabelas DEPOIS desta init)
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO mcp_readonly;
