import os
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.environ.get("API_ID", "39281538"))
API_HASH = os.environ.get("API_HASH", "6f9f175958d81cf4606ab7e9ff7f3821")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "9201480762:AAHoJokWGiyybNZ1hwaRPGG69a6gsOxbxWI")

MONGO_URI = os.environ.get("MONGO_URI", "mongodb+srv://Official_HDL:aKMTXFe17DBDszKT@officialhdl.0zbqp2w.mongodb.net/")
DB_NAME = "Officia_HDL"

# Admins: You can add multiple admins separated by spaces or commas
ADMINS = [int(x) for x in os.environ.get("ADMINS", "7971813219(",", " ").split()]

LOG_CHANNEL = int(os.environ.get("LOG_CHANNEL", "0"))
UPDATE_CHANNEL = "@Official_HDL"
REQUEST_GROUP = "https://t.me/+Qm8pso2AH7k4MzVl"

PHOTO_URL = "https://h.uguu.se/hgkXkyyhMKBV.jpeg"

AUTH_CHANNEL_FORCE = os.environ.get("AUTH_CHANNEL_FORCE", "False").lower() == "true"
