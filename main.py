from database_config import engine, Base
from extract.extractor import DataExtractor
from transform.transformer import DataTransformer
from load.loader import DataLoader

def run():
    Base.metadata.create_all(bind=engine)
    
    extractor = DataExtractor()
    transformer = DataTransformer()
    loader = DataLoader()

    # Fluxo Produtos
    raw_p = extractor.fetch_products()
    if raw_p:
        curated_p = transformer.prepare_products(raw_p)
        loader.load_to_sql(curated_p, "produtos")

    # Fluxo Usuarios
    raw_u = extractor.fetch_users()
    if raw_u:
        curated_u = transformer.prepare_users(raw_u)
        loader.load_to_sql(curated_u, "usuarios")

    # Fluxo Carrinhos
    raw_c = extractor.fetch_carts()
    if raw_c:
        curated_c = transformer.prepare_carts(raw_c)
        loader.load_to_sql(curated_c, "carrinhos")

    print("Pipeline Finalizada!")

if __name__ == "__main__":
    run()
