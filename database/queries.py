import logging

def execute_queries(connection):
    """
    Run example queries using the provided MySQL connection.
    Adjust this to run your actual application queries or load scripts/create_tables.sql.
    """
    cursor = connection.cursor()
    try:
        cursor.execute("SHOW TABLES;")
        tables = cursor.fetchall()
        logging.info("Existing tables: %s", tables)
    except Exception as e:
        logging.error("Error executing queries: %s", e)
    finally:
        cursor.close()
