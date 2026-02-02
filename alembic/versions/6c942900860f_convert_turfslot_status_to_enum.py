"""convert turfslot status to enum

Revision ID: 6c942900860f
Revises: fcb5ddbdc0c1
Create Date: 2026-02-01 23:24:50.412554

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6c942900860f'
down_revision: Union[str, Sequence[str], None] = 'fcb5ddbdc0c1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade():
    op.execute("""
    DO $$
    BEGIN
        IF NOT EXISTS (
            SELECT 1 FROM pg_type WHERE typname = 'slot_status_enum'
        ) THEN
            CREATE TYPE slot_status_enum AS ENUM ('booked', 'completed');
        END IF;
    END$$;
    """)

    op.execute("""
        ALTER TABLE turfslots
        ALTER COLUMN status TYPE slot_status_enum
        USING status::slot_status_enum
    """)
def downgrade():
    op.execute("""
        ALTER TABLE turfslots
        ALTER COLUMN status TYPE VARCHAR(20)
    """)
    op.execute("DROP TYPE IF EXISTS slot_status_enum")
