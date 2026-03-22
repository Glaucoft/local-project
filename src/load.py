import duckdb

def load():
    con = duckdb.connect("data/warehouse/churn.db")

    result = con.execute("SELECT COUNT(*) FROM churn_clean").fetchone()
    
    print(f"Total de registros: {result[0]}")

if __name__ == "__main__":
    load()