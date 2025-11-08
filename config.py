# config.py
import os
from dotenv import load_dotenv

# Load environment variables from the .env file
# Assumes the .env file is in the same directory as this config.py file
# or in the current working directory when the app starts
load_dotenv()

# Get the database URL from the environment variable, default to 'data/drugs.db'
DATABASE_URL = os.getenv("DATABASE_URL", "data/drugs.db")

# Get the DEBUG setting from the environment variable, default to False
# Convert the string value ("true"/"false") to a boolean
DEBUG = os.getenv("DEBUG", "False").lower() == "true"