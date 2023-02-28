"""create_m_language_table

Revision ID: d705656e943c
Revises: 92b3b1a31d76
Create Date: 2023-02-10 15:32:45.839765

"""
from datetime import datetime, date
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "d705656e943c"
down_revision = "92b3b1a31d76"
branch_labels = None
depends_on = None


def upgrade():
    m_language = op.create_table(
        "m_language",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("name", sa.String(), nullable=False, server_default=""),
        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=False,
            server_default=f"{datetime.now()}",
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            nullable=False,
            server_default=f"{datetime.now()}",
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    if m_language is None:
        return
    op.bulk_insert(
        m_language,
        [
            {
                "id": 0,
                "name": "af",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 1,
                "name": "am",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 2,
                "name": "ar",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 3,
                "name": "bg",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 4,
                "name": "bg-Latn",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 5,
                "name": "bn",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 6,
                "name": "bs",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 7,
                "name": "ca",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 8,
                "name": "ceb",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 9,
                "name": "co",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 10,
                "name": "cs",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 11,
                "name": "cy",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 12,
                "name": "da",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 13,
                "name": "de",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 14,
                "name": "el",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 15,
                "name": "el-Latn",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 16,
                "name": "en",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 17,
                "name": "eo",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 18,
                "name": "es",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 19,
                "name": "et",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 20,
                "name": "eu",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 21,
                "name": "fa",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 22,
                "name": "fi",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 23,
                "name": "fil",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 24,
                "name": "fr",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 25,
                "name": "fy",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 26,
                "name": "ga",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 27,
                "name": "gd",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 28,
                "name": "gl",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 29,
                "name": "gu",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 30,
                "name": "ha",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 31,
                "name": "haw",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 32,
                "name": "hi",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 33,
                "name": "hi-Latn",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 34,
                "name": "hmn",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 35,
                "name": "hr",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 36,
                "name": "ht",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 37,
                "name": "hu",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 38,
                "name": "hy",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 39,
                "name": "id",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 40,
                "name": "ig",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 41,
                "name": "is",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 42,
                "name": "it",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 43,
                "name": "iw",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 44,
                "name": "ja",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 45,
                "name": "ja-Latn",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 46,
                "name": "jv",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 47,
                "name": "ka",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 48,
                "name": "kk",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 49,
                "name": "km",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 50,
                "name": "kn",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 51,
                "name": "ko",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 52,
                "name": "ku",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 53,
                "name": "ky",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 54,
                "name": "la",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 55,
                "name": "lb",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 56,
                "name": "lo",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 57,
                "name": "lt",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 58,
                "name": "lv",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 59,
                "name": "mg",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 60,
                "name": "mi",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 61,
                "name": "mk",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 62,
                "name": "ml",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 63,
                "name": "mn",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 64,
                "name": "mr",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 65,
                "name": "ms",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 66,
                "name": "mt",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 67,
                "name": "my",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 68,
                "name": "ne",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 69,
                "name": "nl",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 70,
                "name": "no",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 71,
                "name": "ny",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 72,
                "name": "pa",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 73,
                "name": "pl",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 74,
                "name": "ps",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 75,
                "name": "pt",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 76,
                "name": "ro",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 77,
                "name": "ru",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 78,
                "name": "ru-Latn",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 79,
                "name": "sd",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 80,
                "name": "si",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 81,
                "name": "sk",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 82,
                "name": "sl",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 83,
                "name": "sm",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 84,
                "name": "sn",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 85,
                "name": "so",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 86,
                "name": "sq",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 87,
                "name": "sr",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 88,
                "name": "st",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 89,
                "name": "su",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 90,
                "name": "sv",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 91,
                "name": "sw",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 92,
                "name": "ta",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 93,
                "name": "te",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 94,
                "name": "tg",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 95,
                "name": "th",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 96,
                "name": "tr",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 97,
                "name": "uk",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 98,
                "name": "ur",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 99,
                "name": "uz",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 100,
                "name": "vi",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 101,
                "name": "xh",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 102,
                "name": "yi",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 103,
                "name": "yo",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 104,
                "name": "zh",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 105,
                "name": "zh-Latn",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
            {
                "id": 106,
                "name": "zu",
                "created_at": date(2022, 9, 1),
                "updated_at": date(2022, 9, 1),
            },
        ],
    )

    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_table("m_language")
    # ### end Alembic commands ###
