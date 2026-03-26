"""Add family namespace model

Revision ID: 4f5dd0a1f0e7
Revises: fe56fa70289e
Create Date: 2026-03-26 14:45:00.000000

"""

import uuid
from datetime import datetime, timezone

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision = "4f5dd0a1f0e7"
down_revision = "fe56fa70289e"
branch_labels = None
depends_on = None


def upgrade() -> None:
    default_namespace_id = uuid.uuid4()
    default_namespace_created_at = datetime.now(timezone.utc)

    op.create_table(
        "family_namespace",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        op.f("ix_family_namespace_name"),
        "family_namespace",
        ["name"],
        unique=True,
    )

    op.add_column(
        "user",
        sa.Column("family_namespace_id", postgresql.UUID(as_uuid=True), nullable=True),
    )
    op.add_column(
        "item",
        sa.Column("family_namespace_id", postgresql.UUID(as_uuid=True), nullable=True),
    )

    op.execute(
        sa.text(
            """
            INSERT INTO family_namespace (id, name, created_at)
            VALUES (:id, :name, :created_at)
            """
        ).bindparams(
            id=default_namespace_id,
            name="Default Family",
            created_at=default_namespace_created_at,
        )
    )

    op.execute(
        sa.text(
            """
            UPDATE "user"
            SET family_namespace_id = :default_namespace_id
            WHERE family_namespace_id IS NULL
            """
        ).bindparams(default_namespace_id=default_namespace_id)
    )
    op.execute(
        sa.text(
            """
            UPDATE item
            SET family_namespace_id = "user".family_namespace_id
            FROM "user"
            WHERE item.owner_id = "user".id
              AND item.family_namespace_id IS NULL
            """
        )
    )

    op.alter_column("user", "family_namespace_id", nullable=False)
    op.alter_column("item", "family_namespace_id", nullable=False)

    op.create_index(
        op.f("ix_user_family_namespace_id"),
        "user",
        ["family_namespace_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_item_family_namespace_id"),
        "item",
        ["family_namespace_id"],
        unique=False,
    )

    op.create_foreign_key(
        "fk_user_family_namespace_id",
        "user",
        "family_namespace",
        ["family_namespace_id"],
        ["id"],
        ondelete="CASCADE",
    )
    op.create_unique_constraint(
        "uq_user_id_family_namespace_id",
        "user",
        ["id", "family_namespace_id"],
    )

    op.drop_constraint("item_owner_id_fkey", "item", type_="foreignkey")
    op.create_foreign_key(
        "fk_item_family_namespace_id",
        "item",
        "family_namespace",
        ["family_namespace_id"],
        ["id"],
        ondelete="CASCADE",
    )
    op.create_foreign_key(
        "fk_item_owner_namespace_user",
        "item",
        "user",
        ["owner_id", "family_namespace_id"],
        ["id", "family_namespace_id"],
        ondelete="CASCADE",
    )


def downgrade() -> None:
    op.drop_constraint("fk_item_owner_namespace_user", "item", type_="foreignkey")
    op.drop_constraint("fk_item_family_namespace_id", "item", type_="foreignkey")
    op.create_foreign_key(
        "item_owner_id_fkey",
        "item",
        "user",
        ["owner_id"],
        ["id"],
        ondelete="CASCADE",
    )

    op.drop_constraint("uq_user_id_family_namespace_id", "user", type_="unique")
    op.drop_constraint("fk_user_family_namespace_id", "user", type_="foreignkey")

    op.drop_index(op.f("ix_item_family_namespace_id"), table_name="item")
    op.drop_index(op.f("ix_user_family_namespace_id"), table_name="user")

    op.drop_column("item", "family_namespace_id")
    op.drop_column("user", "family_namespace_id")

    op.drop_index(op.f("ix_family_namespace_name"), table_name="family_namespace")
    op.drop_table("family_namespace")