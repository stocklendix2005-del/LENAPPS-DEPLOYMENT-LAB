import os
from dotenv import load_dotenv

load_dotenv()

app_name = os.getenv("APP_NAME")
env = os.getenv("ENVIRONMENT")

print("================================")
print(f"Application: {app_name}")
print(f"Environment: {env}")
print("LENAPPS Deployment Lab is running!")
print("================================")
print("App is successfully synchronized with github repository.")