"""Add users and assign todos to users."""

from alembic import op
import sqlalchemy as sa

revision = "20261224_add_users_and_todo_owner"
down_revision = "20261224_add_todo_timestamps"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("username", sa.String(length=50), nullable=False),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("email"),
        sa.UniqueConstraint("username"),
    )
    op.add_column(
        "todos",
        sa.Column("user_id", sa.Integer(), nullable=True),
    )
    op.create_index("ix_todos_user_id", "todos", ["user_id"])
    op.create_foreign_key(
        "fk_todos_user_id_users",
        "todos",
        "users",
        ["user_id"],
        ["id"],
        ondelete="SET NULL",
    )


def downgrade() -> None:
    op.drop_constraint("fk_todos_user_id_users", "todos", type_="foreignkey")
    op.drop_index("ix_todos_user_id", table_name="todos")
    op.drop_column("todos", "user_id")
    op.drop_table("users")
