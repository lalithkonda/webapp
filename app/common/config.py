import os
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from a .env file if present
if os.getenv("USERNAME") == "lalithkonda":
    USERNAME=os.getenv("USERNAME")
    PASSWORD=os.getenv("PASSWORD")