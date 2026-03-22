import duckdb

def transform():
    con = duckdb.connect("data/warehouse/churn.db")

    with open("sql/transformations.sql", "r") as f:
        sql = f.read()

    con.execute(sql)

    print("Transformação concluída!")

if __name__ == "__main__":
    transform()