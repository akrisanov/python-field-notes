# Databases

- [DB-API](dbapi.ipynb) uses standard-library SQLite and the sibling `dbapi.sql3` fixture. It drops and recreates tables. Use a disposable copy to preserve the fixture.
- [SQL magic](sql.ipynb) and the [SQLAlchemy notebook](sqlalchemy.ipynb) use a local PostgreSQL database. Select the root `databases` group and add `data` for the pandas example. Review the connection details and table-changing cells before running them.
- [Learning SQLAlchemy](learning-sqlalchemy/README.md) covers Core queries, ORM, and reflection, with a bundled Chinook database. It includes SQLAlchemy 1.4-era APIs that can fail with the current lock.

The [asyncpg examples](../concurrency/learning-asyncio/asyncpg/cache_invalidation/README.md)
cover PostgreSQL notifications and cache invalidation.
