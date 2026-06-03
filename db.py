import mysql.connector 

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="coles"
    )

def fetch_url():
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT *
    FROM urls
    WHERE id BETWEEN %s AND %s
    ORDER BY id
    """

    cursor.execute(query,(18978, 22774))
    rows=cursor.fetchall()

    # print(len(rows))
    return rows

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS product (
        id INT NOT NULL AUTO_INCREMENT,
        product_name VARCHAR(500),
        category VARCHAR(255),
        sub_category VARCHAR(255),
        PRIMARY KEY (id)
    )
    """

    cursor.execute(query)
    conn.commit()

    cursor.close()
    conn.close()
def insert_data(product_name, category, sub_category):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO product (
        product_name,
        category,
        sub_category
    )
    VALUES (%s, %s, %s)
    """

    cursor.execute(query, (
        product_name,
        category,
        sub_category
    ))

    conn.commit()

    cursor.close()
    conn.close()

def update_status(url_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE urls
    SET status = 'success'
    WHERE id = %s
    """

    cursor.execute(query, (url_id,))
    conn.commit()

    cursor.close()
    conn.close()
# fetch_url()

