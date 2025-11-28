# Example ClickHouse test runner

The main purpose of this project is to demonstrate how one can test SQL queries
against a local CLickHouse instance.

## Quickstart

To be able to follow along, we will need a somewhat recent version of Python (>= 3.12)
and Docker installed. Once we have that in place, we can start playing around by
running the following commands:

    $ docker compose up -d
    $ python3 -m venv venv
    $ . venv/bin/activate
    (venv) $ pip install -e .[devel]
    (venv) $ pytest tests

To clean up after ourselves, we should run:

    (venv) $ deactivate
    $ rm -rf venv
    $ docker compose down
