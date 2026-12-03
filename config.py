import os
from dotenv import load_dotenv
from sclalchemy import create_engine

load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])


