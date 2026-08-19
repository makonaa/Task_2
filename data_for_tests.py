class InvalidData:
    def __init__(self):
        self.missing_auth = {
            'Authorization': 'Bearer'
        }
        self.missing_ingredients = {
            'ingredients': []
        }
        self.incorrect_ingredients_hash = {
            'ingredients': ['123123', 'abcdef', '!!!!!!']
        }
