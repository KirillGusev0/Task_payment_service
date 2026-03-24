from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "payment_service"
    APP_ENV: str = "local"
    DEBUG: bool = True

    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8005

    DB_DRIVER: str = "postgresql+psycopg2"

    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "payments"
    POSTGRES_USER: str = "payments_user"
    POSTGRES_PASSWORD: str = "payments_pass"

    BANK_API_URL: str
    BANK_API_KEY: str

    LOG_LEVEL: str = "INFO"

    @property
    def DATABASE_URL(self) -> str:
        return (
            f"{self.DB_DRIVER}://"
            f"{self.POSTGRES_USER}:"
            f"{self.POSTGRES_PASSWORD}@"
            f"{self.POSTGRES_HOST}:"
            f"{self.POSTGRES_PORT}/"
            f"{self.POSTGRES_DB}"
        )

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
