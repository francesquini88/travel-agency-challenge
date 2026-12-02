from alembic import op
import sqlalchemy as sa

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    for name, parent, target in [
        ("agencies", None, None),
        ("trips", "agency_id", "agencies.id"),
        ("reservations", "trip_id", "trips.id"),
        ("travelers", "reservation_id", "reservations.id"),
        ("tours", "reservation_id", "reservations.id"),
        ("accommodations", "reservation_id", "reservations.id"),
    ]:
        columns = [sa.Column("id", sa.Integer(), primary_key=True),
                   sa.Column("payload", sa.JSON(), nullable=False)]
        if parent:
            columns.append(sa.Column(parent, sa.Integer(), sa.ForeignKey(target), nullable=False))
        op.create_table(name, *columns)


def downgrade():
    for name in ["accommodations", "tours", "travelers", "reservations", "trips", "agencies"]:
        op.drop_table(name)
