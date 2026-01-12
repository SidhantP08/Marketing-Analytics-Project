import pandas as pd
from sqlalchemy import create_engine

# Read CSV (relative path for Docker)
df = pd.read_csv("marketing_campaign.csv", sep=';')

# Clean column names
df.columns = df.columns.str.strip().str.lower()

# Create metrics
df['total_spend'] = (
    df['mntwines'] + df['mntfruits'] + df['mntmeatproducts'] +
    df['mntfishproducts'] + df['mntsweetproducts'] + df['mntgoldprods']
)

df['total_purchases'] = (
    df['numdealspurchases'] + df['numwebpurchases'] +
    df['numcatalogpurchases'] + df['numstorepurchases']
)

df['response_flag'] = df['response']

# DB credentials
username = "admin"
password = "marketingcampaign"
endpoint = "database-1.c27caug8uxr7.us-east-1.rds.amazonaws.com"
database = "marketing"

engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{endpoint}/{database}"
)

# Load to MySQL
df.to_sql('campaign_data', engine, if_exists='replace', index=False)

print("✅ Data successfully loaded into AWS RDS")
