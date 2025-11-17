from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS "subscription_reminder" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "type" VARCHAR(15) NOT NULL,
    "subscription_name" VARCHAR(255) NOT NULL,
    "subscription_amount" DOUBLE PRECISION NOT NULL,
    "subscription_start_date" DATE NOT NULL,
    "subscription_end_date" DATE NOT NULL,
    "subscription_reminder_before_days" INT NOT NULL,
    "created_at" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "is_active" BOOL NOT NULL DEFAULT True,
    "is_whatsapp_reminder" BOOL NOT NULL DEFAULT False,
    "is_email_reminder" BOOL NOT NULL DEFAULT False,
    "user_id_id" INT NOT NULL REFERENCES "user" ("id") ON DELETE CASCADE
);
COMMENT ON COLUMN "subscription_reminder"."type" IS 'NETFLIX: NETFLIX\nAMAZON_PRIME: AMAZON_PRIME\nAPPLE_TV_PLUS: APPLE_TV_PLUS\nJIO_HOTSTAR: JIO_HOTSTAR\nZEE5: ZEE5\nSPOTIFY: SPOTIFY\nYOUTUBE_MUSIC: YOUTUBE_MUSIC\nYOUTUBE_PREMIUM: YOUTUBE_PREMIUM';"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        DROP TABLE IF EXISTS "subscription_reminder";"""


MODELS_STATE = (
    "eJztmltv2koQgP+K5adUyqkSTtJWvBniKG4BIzA9bUplLXgBK/aua69LUcV/P7OLjS/YDr"
    "TQkJQXhGdn1jvf3mZG/im71MJO8LofjoKxb3vMpsTHrk0s7Mt16adMkIvhT6XeuSQjz0u0"
    "uIChkSMMg5SFmTEZBcxHYwZKE+QEGEQWXquClISOw4V0DIo2mSaikNjfQmwyOsVsJgb65S"
    "uIedc/cBA/eg/mxMaOlfHDtvi7hdxkC0/INMJuhSJ/28gcUyd0SaLsLdgMxh5r24Rx6RQT"
    "7COGeffMD/nw+egit2OPViNNVFZDTNlYeIJCh6Xc3ZLBmBLOD0YTCAen/C3/1C6v3l69+/"
    "fN1TtQESNZS94uV+4lvq8MBYGOIS9FO2JopSEwJtyE9xvkmjPkqyR0BT4NBoTIGG9gjG1z"
    "IGH4eZAxtiqSsSBBmSyfSpZyRzVuW9qnuhT9GRKlrdzrHbPb09pqXUo/QVu321JN46PZbQ"
    "360Jh+HJL3mm7e6UbfUHp1KfUwJPeqel2X+O+Q9Lu6od1+rkvRnyH5rA+MQUM124O+1qxL"
    "mcektdtT29qgnbRHAnm7teCiH6aDyZTN4PHyumLiPyq95p3SO7u8fsX7prAhV9u2E7XURB"
    "NfG8layGxpISxcGMV7qtD4iVfG9rssQ7Z2vQ1a0CplK9oq4CKXhqvjJov31qGo5Mwqsc8R"
    "nvAOjpNxBdIbfdBoqRJshqbW1/QOd8BdBN+cpJGLQGAz4WZPVVpVfOHA8pkJh17BEr4B6R"
    "aIs13kMHMxs138Om5/XrgVQ62ih4n1e+zSHfxV5OI4yBzhCfUxQFgEO8QlW/X1eNhyHBj3"
    "E7kkoMc+5v6ZqODcvIlWVTHWrGXVguR/jpQm+GDpxFlEIWYFOgPCHAhZ2l1xjAbxMQpLl7"
    "fUsodrJD17k7vL1p1I/2nGncQfJQiixDns0YBNffHGRM+4l/mYUMioSejcRFYqGo6lMZjM"
    "xNqBCemC/b3gvGlQ6mBESqL4tF1uVkdgeKiJXEf4+z5dGrreysxZQzNyEcag3VAhqnuVvQ"
    "43Nwuwmc8QCyB/yyRnu+Et7OIPkt41f3wq1NhFtvMbnDftT5CzkMMALkLbMndK87NGf9O9"
    "ycskk4fChD+CUpB7QJBhT8kHvNjI+nPooprRIMBHms4t45UQS5NT20fzdfUot0DAQ/ALr5"
    "ZgU+k3lRsI9jjKERo/zJFvmRmmvIXWaE6y1t1scmtuXoIImgoE3BE+7DTbgjpdzLy8LhcG"
    "pzKc/OzKcLtWW04Flo0Ci7hEd2G4NtgPxIMvwcMjnFI6dXDh7VCOMWP0SygjUC+JpGePWe"
    "jvtKVTJnuh+CI2tYeCYE79nRZk2uZE8pRlHy4rOZWkXmhJKvSsX5zYrOVpYp90YsXgN3Lh"
    "8ozukap+QSm/EfVz+6GHHSRAb077I99YHN8CKMufl4dMeRXs2+OZXJD0Ri3nVWkvSnROie"
    "8+z4IDJ77fYVtFu2bb+C5lckp/1yD51tgBYqT+PAFeXlxs8+3LxUX5xy+8LRfMUcJw0UcZ"
    "7/t6pySKS0xyIAcEHPxiQUp3Ljl2wL4eJ9YKitzrzKUewztrK5/yXJstvZG/rXkHjaJa9J"
    "+sqC7/BybnObQ="
)
