@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
   
    app.logger.info("Request to Retrieve product with id [%s]", product_id)


    product = Product.find(product_id)
    if not product:
        app.logger.warning("Product with id [%s] was not found.", product_id)
        abort(status.HTTP_404_NOT_FOUND, f"Product with id '{product_id}' was not found.")

    app.logger.info("Returning product: %s", product.name)
    return product.serialize(), status.HTTP_200_OK
