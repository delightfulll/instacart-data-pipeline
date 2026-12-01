import psycopg
from datetime import datetime, timezone


try:
    with open("watermark.txt", "r") as file:
        #convert to date
        watermark = datetime.fromisoformat(file.read())
except FileNotFoundError:
    watermark = datetime(2020, 1, 1, tzinfo=timezone.utc)


max_watermark = watermark


# Connect to an existing database
with psycopg.connect("host =localhost port = 5433 dbname=instacart user=admin password = devpassword") as source_conn:
    # Connect to an existing database
    with psycopg.connect("host =localhost port = 5434 dbname=instacart_analytics user=admin password = devpassword") as dest_conn:

    # Open a cursor to perform database operations

    #using a serverside cursor
        with source_conn.cursor(name="order cursor") as source_cur:


            # Query the database with the water mark
            source_cur.execute("SELECT * FROM orders WHERE updated_at > %s",
            (watermark,))

            #keep printing as many batches are there are
            with dest_conn.cursor() as destination_cur:
                batch = 1

                while True: 
                    orders = source_cur.fetchmany(2)

                    if len(orders) == 0:    
                        break

                    for record in orders:
                        destination_cur.execute(
    """
    INSERT INTO orders (
        order_id,
        customer_id,
        store_name,
        amount,
        status,
        created_at,
        updated_at
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    ON CONFLICT (order_id)
    DO UPDATE SET
        customer_id = EXCLUDED.customer_id,
        store_name = EXCLUDED.store_name,
        amount = EXCLUDED.amount,
        status = EXCLUDED.status,
        updated_at = EXCLUDED.updated_at
    """,
    record
)
                        max_watermark = max(record[6], max_watermark)

                    batch += 1


               
print("Previous watermark:", watermark)
print("New watermark:", max_watermark)

with open("watermark.txt", "w") as file:
    file.write(max_watermark.isoformat())