import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")

    # 도커와 로컬 구분
    if os.getenv("IS_DOCKER") == "True":
        SQLALCHEMY_DATABASE_URI = os.getenv("DOCKER_DB_URI")
    else:
        SQLALCHEMY_DATABASE_URI = os.getenv("LOCAL_DB_URI")

    SQLALCHEMY_TRACK_MODIFICATIONS = False

