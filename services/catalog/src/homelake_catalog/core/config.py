from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings,SettingsConfigDict
from pathlib import Path
from sqlalchemy import URL
PROJECT_ROOT=Path(__file__).resolve().parents[5]

class Settings(BaseSettings):
    model_config=SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        case_sensitive=False,
        extra='ignore'
    )
    app_name:str= "HomeLake Catalog"
    postgres_host:str="127.0.0.1"
    postgres_port:int=5432
    postgres_user:str='homelake'
    postgres_db:str="metastore"
    postgres_password:SecretStr
    debug:bool=True
    minio_endpoint:str="http://minio:9000"
    minio_bucket:str ="homelake-warehouse"
    minio_base_path:str="warehouse/"
    

    @property
    def database_url(self)->URL:
        url:URL=URL.create(
            drivername="postgresql+psycopg",
            username=self.postgres_user,
            password=self.postgres_password.get_secret_value(),
            host=self.postgres_host,
            port=self.postgres_port,
            database=self.postgres_db
        )
        return url


@lru_cache
def get_settings()-> Settings:
    return Settings()