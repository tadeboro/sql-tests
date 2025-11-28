import pytest
import clickhouse_connect
from clickhouse_connect.driver.client import Client

from typing import Iterator


@pytest.fixture(scope="session")
def database() -> str:
    return "test_db"


@pytest.fixture(scope="session")
def ch_client(database: str) -> Iterator[Client]:
    client = clickhouse_connect.get_client(
        host="localhost",
        port=8123,
        database="test_db",
        username="test_user",
        password="test_password",
    )

    yield client

    client.close()
