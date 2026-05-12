-- SAMPLE Poupix snapshot — synthetic data for demo purposes only.
-- The real sanitized dump will replace this once the Django management
-- command (Plano 2 · T08) is built and run.

-- Tables follow Django's app_model naming convention.
-- Schema derived from bills-manager source inspection (2026-05-11):
--   modules/userdata/models.py  — User, Profile
--   modules/transactions/models.py — Actor, Transaction, SubTransaction
--   modules/base/models.py — TimedModel, UserOwnedModel, SoftDeleteModel
--
-- Key deviations vs. naive assumptions:
--   - Transaction has NO "description" column; identifier goes in
--     transaction_identifier (varchar). Descriptions live in SubTransaction.
--   - Transaction.date → actually called "due_date" (DateField).
--   - Transaction.amount → actually called "total_amount".
--   - Transaction has transaction_type ('incoming'/'outgoing'), is_salary,
--     is_recurrent, recurrence_count, installment_number, main_transaction_id,
--     paid_at, category.
--   - SubTransaction has description, user_provided_description, amount,
--     installment_info, paid_at, category + FK to Transaction AND Actor.
--   - User PK is a plain BIGINT (Django auto id), NOT uuid.
--   - Profile has salary (NUMERIC), first_name, last_name, bio.
--   - SoftDeleteModel uses deleted_at TIMESTAMPTZ (null = active).

-- ─────────────────────────────────────────────────────────────────────────────
-- 0. Housekeeping
-- ─────────────────────────────────────────────────────────────────────────────
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;

-- ─────────────────────────────────────────────────────────────────────────────
-- 1. userdata_user
-- ─────────────────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS userdata_user (
    id          BIGSERIAL PRIMARY KEY,
    password    TEXT        NOT NULL DEFAULT '',
    last_login  TIMESTAMPTZ,
    email       TEXT        NOT NULL UNIQUE,
    is_active   BOOLEAN     NOT NULL DEFAULT FALSE,
    is_staff    BOOLEAN     NOT NULL DEFAULT FALSE,
    is_superuser BOOLEAN    NOT NULL DEFAULT FALSE,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

INSERT INTO userdata_user (id, password, email, is_active, is_staff, is_superuser, created_at, updated_at) VALUES
  (1, 'pbkdf2_sha256$600000$sample$AAAA=', 'ana.costa@example.com',    TRUE,  FALSE, FALSE, '2025-11-01 09:00:00+00', '2025-11-01 09:00:00+00'),
  (2, 'pbkdf2_sha256$600000$sample$BBBB=', 'bruno.silva@example.com',  TRUE,  FALSE, FALSE, '2025-11-15 10:30:00+00', '2025-11-15 10:30:00+00'),
  (3, 'pbkdf2_sha256$600000$sample$CCCC=', 'carla.mendes@example.com', TRUE,  TRUE,  FALSE, '2025-12-01 08:00:00+00', '2025-12-01 08:00:00+00');

-- ─────────────────────────────────────────────────────────────────────────────
-- 2. userdata_profile
-- ─────────────────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS userdata_profile (
    id         BIGSERIAL PRIMARY KEY,
    user_id    BIGINT      NOT NULL REFERENCES userdata_user(id) ON DELETE CASCADE,
    first_name TEXT        NOT NULL DEFAULT '',
    last_name  TEXT        NOT NULL DEFAULT '',
    bio        TEXT        NOT NULL DEFAULT '',
    salary     NUMERIC(10,2),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

INSERT INTO userdata_profile (id, user_id, first_name, last_name, bio, salary, created_at, updated_at) VALUES
  (1, 1, 'Ana',   'Costa',  'Engenheira de software em SP.', 12500.00, '2025-11-01 09:01:00+00', '2025-11-01 09:01:00+00'),
  (2, 2, 'Bruno', 'Silva',  'Designer freelancer no RJ.',    8000.00,  '2025-11-15 10:31:00+00', '2025-11-15 10:31:00+00'),
  (3, 3, 'Carla', 'Mendes', 'Gerente financeira em BH.',     15000.00, '2025-12-01 08:01:00+00', '2025-12-01 08:01:00+00');

-- ─────────────────────────────────────────────────────────────────────────────
-- 3. transactions_actor
-- ─────────────────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS transactions_actor (
    id         BIGSERIAL PRIMARY KEY,
    user_id    BIGINT      NOT NULL REFERENCES userdata_user(id) ON DELETE CASCADE,
    name       TEXT        NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    deleted_at TIMESTAMPTZ
);

-- 2 actors per user = 6 total
INSERT INTO transactions_actor (id, user_id, name, created_at, updated_at, deleted_at) VALUES
  (1, 1, 'Mercado Bom Preço',       '2025-11-02 10:00:00+00', '2025-11-02 10:00:00+00', NULL),
  (2, 1, 'Empresa ABC (salário)',    '2025-11-02 10:05:00+00', '2025-11-02 10:05:00+00', NULL),
  (3, 2, 'Supermercado Vila Nova',   '2025-11-16 11:00:00+00', '2025-11-16 11:00:00+00', NULL),
  (4, 2, 'Studio Design LTDA',       '2025-11-16 11:05:00+00', '2025-11-16 11:05:00+00', NULL),
  (5, 3, 'Padaria Central',          '2025-12-02 09:00:00+00', '2025-12-02 09:00:00+00', NULL),
  (6, 3, 'Consultoria Financeira XP','2025-12-02 09:05:00+00', '2025-12-02 09:05:00+00', NULL);

-- ─────────────────────────────────────────────────────────────────────────────
-- 4. transactions_transaction
-- ─────────────────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS transactions_transaction (
    id                     BIGSERIAL PRIMARY KEY,
    user_id                BIGINT       NOT NULL REFERENCES userdata_user(id) ON DELETE CASCADE,
    due_date               DATE         NOT NULL,
    total_amount           NUMERIC(10,2) NOT NULL,
    transaction_identifier TEXT         NOT NULL,
    file_id                BIGINT,                        -- FK to file_reader.File (omitted from demo schema)
    transaction_type       TEXT         NOT NULL DEFAULT 'outgoing',
    is_salary              BOOLEAN      NOT NULL DEFAULT FALSE,
    is_recurrent           BOOLEAN      NOT NULL DEFAULT FALSE,
    recurrence_count       INTEGER,
    installment_number     INTEGER,
    main_transaction_id    BIGINT REFERENCES transactions_transaction(id) ON DELETE CASCADE,
    paid_at                DATE,
    category               TEXT         NOT NULL DEFAULT 'OTHER',
    created_at             TIMESTAMPTZ  NOT NULL DEFAULT NOW(),
    updated_at             TIMESTAMPTZ  NOT NULL DEFAULT NOW(),
    deleted_at             TIMESTAMPTZ
);

-- 30 transactions: 10 per user, covering 2026-01-01 to 2026-04-30
-- User 1 (Ana): ids 1-10
INSERT INTO transactions_transaction
  (id, user_id, due_date, total_amount, transaction_identifier, transaction_type, is_salary, is_recurrent, recurrence_count, installment_number, main_transaction_id, paid_at, category, created_at, updated_at, deleted_at)
VALUES
  ( 1, 1, '2026-01-05', 12500.00, 'SAL-2026-01-ANA',    'incoming', TRUE,  TRUE,  12, NULL, NULL, '2026-01-05', 'SALARY',            '2026-01-05 08:00:00+00', '2026-01-05 08:00:00+00', NULL),
  ( 2, 1, '2026-01-08',   350.40, 'MKT-2026-01-08',     'outgoing', FALSE, FALSE, NULL, NULL, NULL, '2026-01-08', 'FOOD_GROCERY',      '2026-01-08 19:10:00+00', '2026-01-08 19:10:00+00', NULL),
  ( 3, 1, '2026-01-15',  1200.00, 'ALG-2026-01-ANA',    'outgoing', FALSE, TRUE,  12, NULL, NULL, '2026-01-15', 'HOUSING_RENT',       '2026-01-15 09:00:00+00', '2026-01-15 09:00:00+00', NULL),
  ( 4, 1, '2026-01-22',   180.00, 'LUZ-2026-01-ANA',    'outgoing', FALSE, TRUE,  NULL, NULL, NULL, '2026-01-22', 'BILL_ELECTRICITY',  '2026-01-22 10:00:00+00', '2026-01-22 10:00:00+00', NULL),
  ( 5, 1, '2026-02-05', 12500.00, 'SAL-2026-02-ANA',    'incoming', TRUE,  TRUE,  12, NULL, NULL, '2026-02-05', 'SALARY',             '2026-02-05 08:00:00+00', '2026-02-05 08:00:00+00', NULL),
  ( 6, 1, '2026-02-12',   420.90, 'MKT-2026-02-12',     'outgoing', FALSE, FALSE, NULL, NULL, NULL, '2026-02-12', 'FOOD_GROCERY',      '2026-02-12 20:30:00+00', '2026-02-12 20:30:00+00', NULL),
  ( 7, 1, '2026-02-18',  2500.00, 'VIAG-2026-02-ANA',   'outgoing', FALSE, FALSE, NULL, NULL, NULL, '2026-02-18', 'TRAVEL',            '2026-02-18 14:00:00+00', '2026-02-18 14:00:00+00', NULL),
  ( 8, 1, '2026-03-05', 12500.00, 'SAL-2026-03-ANA',    'incoming', TRUE,  TRUE,  12, NULL, NULL, '2026-03-05', 'SALARY',             '2026-03-05 08:00:00+00', '2026-03-05 08:00:00+00', NULL),
  ( 9, 1, '2026-03-10',   310.00, 'FARM-2026-03-ANA',   'outgoing', FALSE, FALSE, NULL, NULL, NULL, '2026-03-10', 'HEALTH_PHARMACY',   '2026-03-10 11:00:00+00', '2026-03-10 11:00:00+00', NULL),
  (10, 1, '2026-04-07',   995.00, 'CURSO-2026-04-ANA',  'outgoing', FALSE, FALSE, NULL, NULL, NULL, NULL,         'EDUCATION_COURSES', '2026-04-07 09:30:00+00', '2026-04-07 09:30:00+00', NULL),

-- User 2 (Bruno): ids 11-20
  (11, 2, '2026-01-10',  8000.00, 'SAL-2026-01-BRU',    'incoming', TRUE,  TRUE,  12, NULL, NULL, '2026-01-10', 'SALARY',             '2026-01-10 09:00:00+00', '2026-01-10 09:00:00+00', NULL),
  (12, 2, '2026-01-14',   275.60, 'SMKV-2026-01-14',    'outgoing', FALSE, FALSE, NULL, NULL, NULL, '2026-01-14', 'FOOD_GROCERY',      '2026-01-14 18:45:00+00', '2026-01-14 18:45:00+00', NULL),
  (13, 2, '2026-01-20',   900.00, 'ALG-2026-01-BRU',    'outgoing', FALSE, TRUE,  12, NULL, NULL, '2026-01-20', 'HOUSING_RENT',       '2026-01-20 10:00:00+00', '2026-01-20 10:00:00+00', NULL),
  (14, 2, '2026-01-28',   130.00, 'INTER-2026-01-BRU',  'outgoing', FALSE, TRUE,  NULL, NULL, NULL, '2026-01-28', 'BILL_INTERNET',     '2026-01-28 10:00:00+00', '2026-01-28 10:00:00+00', NULL),
  (15, 2, '2026-02-10',  8000.00, 'SAL-2026-02-BRU',    'incoming', TRUE,  TRUE,  12, NULL, NULL, '2026-02-10', 'SALARY',             '2026-02-10 09:00:00+00', '2026-02-10 09:00:00+00', NULL),
  (16, 2, '2026-02-22',   480.00, 'EQP-2026-02-BRU',    'outgoing', FALSE, FALSE, NULL, NULL, NULL, '2026-02-22', 'PERSONAL_SHOPPING', '2026-02-22 16:20:00+00', '2026-02-22 16:20:00+00', NULL),
  (17, 2, '2026-03-10',  8000.00, 'SAL-2026-03-BRU',    'incoming', TRUE,  TRUE,  12, NULL, NULL, '2026-03-10', 'SALARY',             '2026-03-10 09:00:00+00', '2026-03-10 09:00:00+00', NULL),
  (18, 2, '2026-03-15',   200.00, 'REST-2026-03-BRU',   'outgoing', FALSE, FALSE, NULL, NULL, NULL, '2026-03-15', 'FOOD_RESTAURANT',   '2026-03-15 21:00:00+00', '2026-03-15 21:00:00+00', NULL),
  (19, 2, '2026-03-25',  1500.00, 'PROJ-2026-03-BRU',   'incoming', FALSE, FALSE, NULL, NULL, NULL, '2026-03-25', 'OTHER',             '2026-03-25 12:00:00+00', '2026-03-25 12:00:00+00', NULL),
  (20, 2, '2026-04-12',   340.00, 'SMKV-2026-04-12',    'outgoing', FALSE, FALSE, NULL, NULL, NULL, NULL,         'FOOD_GROCERY',      '2026-04-12 19:00:00+00', '2026-04-12 19:00:00+00', NULL),

-- User 3 (Carla): ids 21-30
  (21, 3, '2026-01-05', 15000.00, 'SAL-2026-01-CAR',    'incoming', TRUE,  TRUE,  12, NULL, NULL, '2026-01-05', 'SALARY',             '2026-01-05 08:00:00+00', '2026-01-05 08:00:00+00', NULL),
  (22, 3, '2026-01-07',   195.00, 'PAD-2026-01-07',     'outgoing', FALSE, FALSE, NULL, NULL, NULL, '2026-01-07', 'FOOD',              '2026-01-07 08:30:00+00', '2026-01-07 08:30:00+00', NULL),
  (23, 3, '2026-01-15',  2000.00, 'ALG-2026-01-CAR',    'outgoing', FALSE, TRUE,  12, NULL, NULL, '2026-01-15', 'HOUSING_RENT',       '2026-01-15 09:00:00+00', '2026-01-15 09:00:00+00', NULL),
  (24, 3, '2026-02-05', 15000.00, 'SAL-2026-02-CAR',    'incoming', TRUE,  TRUE,  12, NULL, NULL, '2026-02-05', 'SALARY',             '2026-02-05 08:00:00+00', '2026-02-05 08:00:00+00', NULL),
  (25, 3, '2026-02-10',  5000.00, 'INV-2026-02-CAR',    'outgoing', FALSE, FALSE, NULL, NULL, NULL, '2026-02-10', 'FINANCIAL',         '2026-02-10 10:00:00+00', '2026-02-10 10:00:00+00', NULL),
  (26, 3, '2026-02-20',   450.00, 'PLSAUDE-2026-02-CAR','outgoing', FALSE, TRUE,  NULL, NULL, NULL, '2026-02-20', 'HEALTH_INSURANCE',  '2026-02-20 10:00:00+00', '2026-02-20 10:00:00+00', NULL),
  (27, 3, '2026-03-05', 15000.00, 'SAL-2026-03-CAR',    'incoming', TRUE,  TRUE,  12, NULL, NULL, '2026-03-05', 'SALARY',             '2026-03-05 08:00:00+00', '2026-03-05 08:00:00+00', NULL),
  (28, 3, '2026-03-18',   760.00, 'COND-2026-03-CAR',   'outgoing', FALSE, TRUE,  NULL, NULL, NULL, '2026-03-18', 'HOUSING_CONDO',     '2026-03-18 10:00:00+00', '2026-03-18 10:00:00+00', NULL),
  (29, 3, '2026-04-05', 15000.00, 'SAL-2026-04-CAR',    'incoming', TRUE,  TRUE,  12, NULL, NULL, '2026-04-05', 'SALARY',             '2026-04-05 08:00:00+00', '2026-04-05 08:00:00+00', NULL),
  (30, 3, '2026-04-20',  3000.00, 'CONS-2026-04-CAR',   'outgoing', FALSE, FALSE, NULL, NULL, NULL, NULL,         'FINANCIAL',         '2026-04-20 11:00:00+00', '2026-04-20 11:00:00+00', NULL);

-- ─────────────────────────────────────────────────────────────────────────────
-- 5. transactions_subtransaction
-- ─────────────────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS transactions_subtransaction (
    id                       BIGSERIAL PRIMARY KEY,
    transaction_id           BIGINT       NOT NULL REFERENCES transactions_transaction(id) ON DELETE CASCADE,
    actor_id                 BIGINT REFERENCES transactions_actor(id) ON DELETE SET NULL,
    date                     DATE         NOT NULL,
    description              TEXT         NOT NULL,
    user_provided_description TEXT,
    amount                   NUMERIC(10,2) NOT NULL,
    installment_info         TEXT,
    paid_at                  DATE,
    category                 TEXT         NOT NULL DEFAULT 'OTHER',
    created_at               TIMESTAMPTZ  NOT NULL DEFAULT NOW(),
    updated_at               TIMESTAMPTZ  NOT NULL DEFAULT NOW(),
    deleted_at               TIMESTAMPTZ
);

-- 10 subtransactions linked to transactions 2, 6, 12, 16, 22 (2 each)
-- They sum to the parent total_amount (or close enough for demo).
INSERT INTO transactions_subtransaction
  (id, transaction_id, actor_id, date, description, user_provided_description, amount, installment_info, paid_at, category, created_at, updated_at, deleted_at)
VALUES
  -- Transaction 2 (Ana, mercado, 350.40) split into food + cleaning
  (1, 2, 1, '2026-01-08', 'Alimentos variados',     'Compras semana 1', 210.40, NULL, '2026-01-08', 'FOOD_GROCERY',    '2026-01-08 19:11:00+00', '2026-01-08 19:11:00+00', NULL),
  (2, 2, 1, '2026-01-08', 'Produtos de limpeza',    'Limpeza casa',     140.00, NULL, '2026-01-08', 'PERSONAL_SHOPPING','2026-01-08 19:12:00+00','2026-01-08 19:12:00+00', NULL),

  -- Transaction 6 (Ana, mercado, 420.90) split into food + pharmacy
  (3, 6, 1, '2026-02-12', 'Frutas e verduras',      'Compras semana 2', 290.90, NULL, '2026-02-12', 'FOOD_GROCERY',    '2026-02-12 20:31:00+00', '2026-02-12 20:31:00+00', NULL),
  (4, 6, 1, '2026-02-12', 'Remédio vitamina C',     'Farmácia no mkv',  130.00, NULL, '2026-02-12', 'HEALTH_PHARMACY', '2026-02-12 20:32:00+00', '2026-02-12 20:32:00+00', NULL),

  -- Transaction 12 (Bruno, supermercado, 275.60) split
  (5, 12, 3, '2026-01-14', 'Carnes e laticínios',   'Churrasco semana', 175.60, NULL, '2026-01-14', 'FOOD_GROCERY',    '2026-01-14 18:46:00+00', '2026-01-14 18:46:00+00', NULL),
  (6, 12, 3, '2026-01-14', 'Bebidas',               'Bebidas fim de semana', 100.00, NULL, '2026-01-14', 'LEISURE', '2026-01-14 18:47:00+00', '2026-01-14 18:47:00+00', NULL),

  -- Transaction 16 (Bruno, equipamento, 480.00) split
  (7, 16, 4, '2026-02-22', 'Mouse ergonômico',      'Home office setup', 180.00, NULL, '2026-02-22', 'PERSONAL_SHOPPING','2026-02-22 16:21:00+00','2026-02-22 16:21:00+00', NULL),
  (8, 16, 4, '2026-02-22', 'Suporte para monitor',  'Home office setup', 300.00, NULL, '2026-02-22', 'PERSONAL_SHOPPING','2026-02-22 16:22:00+00','2026-02-22 16:22:00+00', NULL),

  -- Transaction 22 (Carla, padaria, 195.00) split
  (9,  22, 5, '2026-01-07', 'Pão e frios',           'Café da manhã',    95.00, NULL, '2026-01-07', 'FOOD',            '2026-01-07 08:31:00+00', '2026-01-07 08:31:00+00', NULL),
  (10, 22, 5, '2026-01-07', 'Bolos e doces',         'Lanche tarde',    100.00, NULL, '2026-01-07', 'FOOD',            '2026-01-07 08:32:00+00', '2026-01-07 08:32:00+00', NULL);

-- ─────────────────────────────────────────────────────────────────────────────
-- 6. Reset sequences so new rows don't collide with seed ids
-- ─────────────────────────────────────────────────────────────────────────────
SELECT setval('userdata_user_id_seq',              (SELECT MAX(id) FROM userdata_user));
SELECT setval('userdata_profile_id_seq',           (SELECT MAX(id) FROM userdata_profile));
SELECT setval('transactions_actor_id_seq',         (SELECT MAX(id) FROM transactions_actor));
SELECT setval('transactions_transaction_id_seq',   (SELECT MAX(id) FROM transactions_transaction));
SELECT setval('transactions_subtransaction_id_seq',(SELECT MAX(id) FROM transactions_subtransaction));
