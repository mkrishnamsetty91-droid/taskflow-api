from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    mysql_url:str
    mongo_url:str
    mongo_db:str="taskflow"
    log_level:str = "INFO"

    model_config = SettingsConfigDict(env_file=".env")

