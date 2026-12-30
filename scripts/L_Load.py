import os
from sqlalchemy import create_engine
import pandas as pd
from dotenv import load_dotenv

#note to self: remember to use single quotes ' ' when pwd contains $ sign
#and plz do not hardcode password....

if __name__ == '__main__':
    #Getting local exported pwd, resets after terminal session ends
    print('Pushing data to local MySQL...')
    load_dotenv()
    password = os.getenv("DB_PASSWORD")
    if not password:
        raise EnvironmentError(
            "\nDB_PASSWORD not found.\n"
            "Run:\n"
            "export DB_PASSWORD='your_password'\n"
            "Then execute again.")

    #Creating engine with a previously created MySQL local DB
    ENGINE = "mysql+pymysql"
    HOST = "localhost:3306"
    DB = "mir4_DB"
    engine = create_engine(f"{ENGINE}://root:{password}@{HOST}/{DB}")

    #Pushing dataset to database
    dataset = pd.read_csv("processed/final_dataset.csv")
    dataset.to_sql("nft_data", engine, if_exists="replace", index=False)

    engine.dispose()

    print('Data successfully exported to your local DB.')