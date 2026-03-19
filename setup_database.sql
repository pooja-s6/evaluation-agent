-- Create evaluation_agent database and tables
-- Run this as: psql -U postgres -f setup_database.sql

-- Create database
CREATE DATABASE evaluation_agent
    WITH
    ENCODING = 'UTF8'
    LC_COLLATE = 'C'
    LC_CTYPE = 'C'
    TEMPLATE = template0;

-- Connect to the new database
\c evaluation_agent

-- ============================================================================
-- Evaluation Results Table - Stores comprehensive evaluation outcomes
-- ============================================================================
CREATE TABLE IF NOT EXISTS evaluations (
    id SERIAL PRIMARY KEY,
    passage TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Grammar Evaluation (5 fields)
    grammar_accuracy_score NUMERIC,
    grammar_error_count INTEGER,
    grammar_feedback TEXT,
    
    -- Pronunciation Evaluation (2 fields)
    pronunciation_score NUMERIC,
    pronunciation_feedback TEXT,
    
    -- Reading Level Evaluation (1 field)
    reading_level VARCHAR(50),
    
    -- Vocabulary Analysis (3 fields)
    vocabulary_score NUMERIC,
    unique_words_count INTEGER,
    vocabulary_feedback TEXT,
    
    -- Structure Validation (3 fields)
    structure_valid BOOLEAN,
    sentence_count INTEGER,
    structure_feedback TEXT
);

-- ============================================================================
-- Generated Questions Table - Stores grammar questions
-- ============================================================================
CREATE TABLE IF NOT EXISTS grammar_questions (
    id SERIAL PRIMARY KEY,
    topic VARCHAR(255),
    difficulty VARCHAR(50),
    question_text TEXT NOT NULL,
    options JSONB,
    correct_answer VARCHAR(10),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================================
-- Generated Passages Table - Stores comprehension passages
-- ============================================================================
CREATE TABLE IF NOT EXISTS passages (
    id SERIAL PRIMARY KEY,
    topic VARCHAR(255),
    difficulty VARCHAR(50),
    content TEXT NOT NULL,
    embedded_questions JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================================
-- Create Indexes for Performance
-- ============================================================================
CREATE INDEX IF NOT EXISTS idx_evaluations_created ON evaluations(created_at);
CREATE INDEX IF NOT EXISTS idx_grammar_questions_topic ON grammar_questions(topic);
CREATE INDEX IF NOT EXISTS idx_passages_topic ON passages(topic);

PRINT 'Database setup complete!';
