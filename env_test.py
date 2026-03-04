import os
from dotenv import load_dotenv

load_dotenv()

secret = os.getenv("MY_SECRET")

if not secret:
    raise RuntimeError("MY_SECRET не найден. Проверь .env")

print("MY_SECRET loaded ✅:", secret[:4] + "..." )
