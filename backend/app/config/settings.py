from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Algorithmic Trading Platform"
    POSTGRES_USER: str = "algo_user"
    POSTGRES_PASSWORD: str = "algo_password"
    POSTGRES_DB: str = "algo_db"
    POSTGRES_SERVER: str = "localhost"
    POSTGRES_PORT: str = "5432"
    
    REDIS_URL: str = "redis://localhost:6379/0"
    
    SECRET_KEY: str = "CHANGE_THIS_SECRET_KEY"
    
    @property
    def DATABASE_URI(self) -> str:
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

    class Config:
        env_file = ".env"

settings = Settings()
