from clickhouse_connect.driver.client import Client


SAMPLE_SQL_QUERY = """
select
  count()
from
  {database:Identifier}.{table:Identifier}
where
  category = {category:String}
"""


def sample_function(
    ch_client: Client,
    category: str,
    *,
    database: str = "default",
    table: str = "v1__vehicle",
) -> int:
    params = dict(category=category, database=database, table=table)
    v: int = ch_client.query(SAMPLE_SQL_QUERY, parameters=params).result_columns[0][0]
    return v
