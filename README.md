# Matricula Convert

This is a tool that converts various input formats into parish, book and image data that Matricula can import. Currently it only works on MDB files produced by the internal export from Augias 9.2 and X.

## Development

Install the dependencies with `pip install -r requirements.txt` and run the tests with `pytest`. The tests feed synthetic export tables to the processors, so they run on any platform without the Access ODBC driver.
