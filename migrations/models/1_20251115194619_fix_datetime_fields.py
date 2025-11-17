from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "user" ALTER COLUMN "updated_at" TYPE TIMESTAMPTZ USING "updated_at"::TIMESTAMPTZ;
        ALTER TABLE "user" ALTER COLUMN "created_at" TYPE TIMESTAMPTZ USING "created_at"::TIMESTAMPTZ;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "user" ALTER COLUMN "updated_at" TYPE TIMESTAMPTZ USING "updated_at"::TIMESTAMPTZ;
        ALTER TABLE "user" ALTER COLUMN "created_at" TYPE TIMESTAMPTZ USING "created_at"::TIMESTAMPTZ;"""


MODELS_STATE = (
    "eJztl21P2zAQx79KlVedxBDteNLetdCJTrSdIN0mEIrcxE0tHDvYDqVCfPf5nOf0QRS1gq"
    "G+avq/u+Tu57POfrYC7mEq94cSC+t77dliKMD6oaTv1SwUhrkKgkIjahyj1GMklUCu0toY"
    "UYm15GHpChIqwplWWUQpiNzVjoT5uRQx8hBhR3Efq4nJ4/ZOy4R5+AnL9G9474wJpl4pTe"
    "LBt43uqFlotC5TP4wjfG3kuJxGAcudw5macJZ5E6ZA9THDAikMr1cigvQhu6TKtKI409wl"
    "TrEQ4+ExiqgqlPtKBi5nwE9nI02BPnzla7NxeHJ4+u348FS7mEwy5eQlLi+vPQ40BPq29W"
    "LsSKHYw2DMuZnfOXJnEyQWo0v9K/B0ylV4KapV9FIhx5e3zIb4BejJoZj5agLQjo5W0Prd"
    "ujq7aF3VtdcXqIbrNo57u5+YmrENkOYIcYAIXYdhFrAZiFtvwe0j9Dn3KXYWbeLlGEtBb0"
    "KZgPpMJEPiqkistaULIRuh+Ck2dYiknHKxVkMWY3Yks8ksHX0aII8LerLNOcWILRnSxbgK"
    "zpEO3Na8yfb8m4Cu4NceDC4h6UDKB2qErl3hOOy1O1f1hsGrnYjCxSmeM3UFhqodpOahnm"
    "uLIgFeTLUcWcHqJaH76cMHnem6Bm/A6CxZrRXM7W6vc223er9K4M9bdgcsTaPOKmr9uNLe"
    "2Utqf7r2RQ3+1m4G/Y4hyKXyhfli7mffWJATihR3GJ86yCsMk1RNwZQWNgq9Ny5sOXK3sO"
    "+6sCZ5uKuM7wunbhBGyL2fIuE5cxbe5Mt8501BM6gqiCHfrAqwhSyTm1sLC+JOrAV3usSy"
    "t+pWh3Kf3b1uk62+5XvdIxYSUlrj+FII2d3uMpCwNdaAmLj/nwAbBwevAKi9lgI0tspZhT"
    "OF2YJ59vN60F9ySMlDKiCHTBd46+kby16NEqnuPibWFRSh6tLMSuHVe62/Va5nl4N2dRjB"
    "C9qa8buOl5d/TiBuUQ=="
)
