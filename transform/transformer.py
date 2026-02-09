import pandas as pd

class DataTransformer:
    def prepare_products(self, raw_data):
        df = pd.DataFrame(raw_data)
        curated = df[['id', 'title', 'price', 'category']].copy()
        curated['price'] = curated['price'].astype(float)

        return curated

    def prepare_users(self, raw_data):
        df = pd.DataFrame(raw_data)
        names = pd.json_normalize(df['name'])
        adress = pd.json_normalize(df['address'])

        curated = pd.concat([df[['id', 'email', 'username']],
        names,
        adress[['city', 'street', 'number']]
        ], axis=1)

        return curated

    def prepare_carts(self, raw_data):
        df = pd.DataFrame(raw_data)
        df_exploded = df.explode('products').copy()
        products_info = pd.json_normalize(df_exploded['products'])
        
        df_exploded = df_exploded.reset_index(drop=True)
        products_info = products_info.reset_index(drop=True)

        curated = pd.concat([
            df_exploded[['id', 'userId', 'date']],
            products_info
        ],axis=1)

        return curated
