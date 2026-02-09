from database_config import engine

class DataLoader:
    def load_to_sql(self, df, table_name):
        df.to_sql(table_name, con=engine, if_exists='replace', index=False)
        print(f"Dados salvos com sucesso na tabela {table_name}.")


