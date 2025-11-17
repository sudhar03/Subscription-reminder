from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS "user" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "name" VARCHAR(255) NOT NULL,
    "email" VARCHAR(255) NOT NULL UNIQUE,
    "google_id" VARCHAR(255) UNIQUE,
    "picture" VARCHAR(255),
    "password" VARCHAR(255),
    "is_active" BOOL NOT NULL DEFAULT True,
    "created_at" TIMESTAMPTZ NOT NULL,
    "updated_at" TIMESTAMPTZ NOT NULL
);
CREATE TABLE IF NOT EXISTS "aerich" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "version" VARCHAR(255) NOT NULL,
    "app" VARCHAR(100) NOT NULL,
    "content" JSONB NOT NULL
);"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        """


MODELS_STATE = (
    "eJztl21P2zAQx79KlFedxBB0PGmaJrXQiU60RRC2CYQiN3FTC8cOsUNBiO8+n/PgJH0QRa"
    "3GUF81/d9dcvezrfM92yH3MRXbVwLH9lfr2WYoxOqhom9ZNooio4Ig0ZBqxyT3GAoZI08q"
    "bYSowErysfBiEknCmVJZQimI3FOOhAVGShi5T7AreYDlWOdxc6tkwnz8iEX+N7pzRwRTv5"
    "Im8eHbWnflU6S1LpM/tCN8beh6nCYhM87RkxxzVngTJkENMMMxkhheL+ME0ofssirzitJM"
    "jUuaYinGxyOUUFkq95UMPM6An8pG6AID+Mrn5u7e4d7Rl4O9I+WiMymUw5e0PFN7GqgJ9B"
    "37RduRRKmHxmi46d8pcsdjFM9Gl/vX4KmU6/ByVIvo5YLBZ7bMiviF6NGlmAVyDND29xfQ"
    "+tW6OD5tXTSU1yeohqttnO7tfmZqpjZAahDiEBG6DMMiYDUQ174F148w4Dyg2J11iOdjrA"
    "S9CWUG6iORjIgnk3ipI10KWQnFD3GoIyTEhMdLbchyzIZk0ZmFq24D5GHGnmxzTjFic5p0"
    "Oa6Gc6gC19VvijP/JqAL+LUHgzNIOhTinmqh69Q4XvXanYvGrsarnIjE5S5umHoxhqpdJK"
    "ehniiLJCGeTbUaWcPqZ6Hb+cO6GNvfRgnzgK3V5wxvMz75bq8FutPtdS6dVu+8Qv6k5XTA"
    "0tTqU01tHNT2d/ES63fXObXgr3U96Hc0Qi5kEOsvGj/n2oacUCK5q2pzkV/mkMu5VFnaJP"
    "LfuLTVyM3SvoulhYFldFe6eoMwRN7dBMW+O2XhTT7Pd9oUNsO6ghgK9MIATcgzG99aOCbe"
    "2J4x2GWWrUWjHTI+m+Fuld13zcPdA44FpLTEHaYUshnxCpBwNJaAmLn/nwB3d3ZeAVB5zQ"
    "WobbULC2cSsxkt7efloD/npmJCaiCvmCrwxldjy5ZFiZC37xPrAopQdaVr5fAavdafOtfj"
    "s0G73o7gBW3F+J+2l5e/R21vMA=="
)
