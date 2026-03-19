"""Initial database migration - Create all tables

Revision ID: 001
Create Date: 2026-03-19 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision = '001_initial_schema'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Create all tables"""
    
    # ========================================================================
    # Create evaluations table
    # ========================================================================
    op.create_table(
        'evaluations',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('passage', sa.Text(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('grammar_accuracy_score', sa.Numeric(5, 2), nullable=True),
        sa.Column('grammar_error_count', sa.Integer(), nullable=True),
        sa.Column('grammar_feedback', sa.Text(), nullable=True),
        sa.Column('pronunciation_score', sa.Numeric(5, 2), nullable=True),
        sa.Column('pronunciation_feedback', sa.Text(), nullable=True),
        sa.Column('reading_level', sa.String(50), nullable=True),
        sa.Column('vocabulary_score', sa.Numeric(5, 2), nullable=True),
        sa.Column('unique_words_count', sa.Integer(), nullable=True),
        sa.Column('vocabulary_feedback', sa.Text(), nullable=True),
        sa.Column('structure_valid', sa.Boolean(), nullable=True),
        sa.Column('sentence_count', sa.Integer(), nullable=True),
        sa.Column('structure_feedback', sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_evaluations_created_at'), 'evaluations', ['created_at'])
    
    # ========================================================================
    # Create grammar_questions table
    # ========================================================================
    op.create_table(
        'grammar_questions',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('topic', sa.String(255), nullable=True),
        sa.Column('difficulty', sa.String(50), nullable=True),
        sa.Column('question_text', sa.Text(), nullable=False),
        sa.Column('options', postgresql.JSON(astext_type=sa.Text()), nullable=True),
        sa.Column('correct_answer', sa.String(10), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_grammar_questions_created_at'), 'grammar_questions', ['created_at'])
    op.create_index(op.f('ix_grammar_questions_topic'), 'grammar_questions', ['topic'])
    
    # ========================================================================
    # Create passages table
    # ========================================================================
    op.create_table(
        'passages',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('topic', sa.String(255), nullable=True),
        sa.Column('difficulty', sa.String(50), nullable=True),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('embedded_questions', postgresql.JSON(astext_type=sa.Text()), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_passages_created_at'), 'passages', ['created_at'])
    op.create_index(op.f('ix_passages_topic'), 'passages', ['topic'])


def downgrade() -> None:
    """Drop all tables"""
    
    op.drop_index(op.f('ix_passages_topic'), table_name='passages')
    op.drop_index(op.f('ix_passages_created_at'), table_name='passages')
    op.drop_table('passages')
    
    op.drop_index(op.f('ix_grammar_questions_topic'), table_name='grammar_questions')
    op.drop_index(op.f('ix_grammar_questions_created_at'), table_name='grammar_questions')
    op.drop_table('grammar_questions')
    
    op.drop_index(op.f('ix_evaluations_created_at'), table_name='evaluations')
    op.drop_table('evaluations')
