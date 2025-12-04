# Entry point for the MySQL project

import logging
from database.connection import create_connection
from database.queries import execute_queries

def main():
    # Set up logging
    logging.basicConfig(filename='logs/app.log', level=logging.INFO,
                        format='%(asctime)s - %(levelname)s - %(message)s')
    
    logging.info('Application started')

    # Create a database connection
    connection = create_connection()
    if connection:
        logging.info('Database connection established')

        # Execute queries or other application logic
        execute_queries(connection)

        # Close the connection
        connection.close()
        logging.info('Database connection closed')
    else:
        logging.error('Failed to establish database connection')

if __name__ == '__main__':
    main()