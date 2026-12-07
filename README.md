# Matricula Convert

Matricula Convert converts the MDB files from the internal export of Augias 9.2 and X into parish, register and image data that Matricula can import.

## Development

The project uses [uv](https://docs.astral.sh/uv/). Install the dependencies with `uv sync`, run the tests with `uv run pytest` and check the types with `uv run basedpyright`. The tests feed synthetic export tables to the processors, so they run on any platform without the Access ODBC driver.
