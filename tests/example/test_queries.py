import itertools
import random

import pytest
from clickhouse_connect.driver.client import Client
from typing import Iterator

from example import queries


@pytest.fixture
def category_data(ch_client: Client) -> Iterator[tuple[str, dict[str, int]]]:
    table = f"tmp__test_table_{random.randrange(100000)}"

    counts = dict(
        cat_a=random.randrange(1000, 2000),
        cat_b=random.randrange(200, 800),
        cat_c=random.randrange(3000, 10000),
    )
    ids = list(map(str, range(sum(counts.values()))))
    categories = list(
        itertools.chain.from_iterable(itertools.repeat(k, v) for k, v in counts.items())
    )
    data = (ids, categories)
    print(data)

    ch_client.command(
        f"""
        create table {table}
        (
          id String,
          category String
        )
        engine = MergeTree
        order by (id)
        """
    )
    ch_client.insert(
        table=table,
        data=data,
        column_names=("id", "category"),
        column_oriented=True,
    )

    yield (table, counts)

    ch_client.command(f"drop table {table}")


def test_raw_query(
    database: str,
    ch_client: Client,
    category_data: tuple[str, dict[str, int]],
) -> None:
    table, counts = category_data
    for category, count in counts.items():
        result = ch_client.query(
            queries.SAMPLE_SQL_QUERY,
            parameters=dict(category=category, database=database, table=table),
        ).result_columns

        assert 1 == len(result)
        assert 1 == len(result[0])
        assert count == result[0][0]


def test_wrapped_query(
    database: str,
    ch_client: Client,
    category_data: tuple[str, dict[str, int]],
) -> None:
    table, counts = category_data
    for category, count in counts.items():
        result = queries.sample_function(
            ch_client, category, database=database, table=table
        )
        assert count == result
