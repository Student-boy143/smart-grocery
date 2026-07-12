from db import get_sql_connection

def get_all_products(connection):

    cursor = connection.cursor()

    query = """
        SELECT p.name, u.uom_name, p.price_per_unit
        FROM products p
        JOIN uom u
        ON p.uom_id = u.uom_id
    """

    cursor.execute(query)

    products = cursor.fetchall()

    cursor.close()

    return products

def insert_new_product(connection, product):
    cursor = connection.cursor()

    query = """
        INSERT INTO products 
        (name, uom_id, price_per_unit)
        VALUES (%s, %s, %s)
    """

    values = (
        product["name"],
        product["uom_id"],
        product["price_per_unit"]
    )

    cursor.execute(query, values)

    connection.commit()

    product_id = cursor.lastrowid

    cursor.close()

    return product_id


def delete_product(connection, product_id):
    cursor = connection.cursor()

    query = """
        DELETE FROM products
        WHERE product_id = %s
    """

    cursor.execute(query, (product_id,))

    connection.commit()

    deleted_rows = cursor.rowcount

    cursor.close()

    return deleted_rows


if __name__ == "__main__":
    connection = get_sql_connection()

    products = get_all_products(connection)

    for product in products:
        print(product)

  #   inserted_id = insert_new_product(connection, {
  #     "name": "Potatoes",
  #     "uom_id": 1,
  #     "price_per_unit": 10
  # })

    # print("Added product:", inserted_id)

    deleted = delete_product(connection, 32)

    if deleted:
        print("Product deleted")
    else:
        print("Product not found")

    connection.close()