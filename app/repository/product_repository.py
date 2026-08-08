class ProductRepository():
    def __init__(self, data):
        self.data = data
    def get_product_by_id(self, prod_id: str):
        if prod_id in self.data:
            print('?'*20)
            return self.data[prod_id]
        return None