"""Add users and assign todos to users."""

from alembic import op
import sqlalchemy as sa

revision = "20261224_user_todos"
down_revision = "20261224_add_todo_timestamps"
branch_labels = None
depends_on = None


def upgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    if "users" not in inspector.get_table_names():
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

    todo_columns = {column["name"] for column in inspector.get_columns("todos")}
    if "user_id" not in todo_columns:
        op.add_column(
            "todos",
            sa.Column("user_id", sa.Integer(), nullable=True),
        )

    inspector = sa.inspect(bind)
    indexes = {index["name"] for index in inspector.get_indexes("todos")}
    if "ix_todos_user_id" not in indexes:
        op.create_index("ix_todos_user_id", "todos", ["user_id"])

    foreign_keys = {
        foreign_key["name"] for foreign_key in inspector.get_foreign_keys("todos")
    }
    if "fk_todos_user_id_users" not in foreign_keys:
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
