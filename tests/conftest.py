import pytest

from fastapi.testclient import TestClient

from sqlalchemy import create_engine

from sqlalchemy.orm import sessionmaker

from main import app

from infrastructure.db import Base, get_session
from core.config import settings

TEST_DB_URL = (
    f"{settings.DB_DRIVER}://"
    f"{settings.POSTGRES_USER}:"
    f"{settings.POSTGRES_PASSWORD}@"
    f"{settings.POSTGRES_HOST}:"
    f"{settings.POSTGRES_PORT}/"
    f"payments_test"
)


engine = create_engine(TEST_DB_URL)

TestingSessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
)


@pytest.fixture(scope="session")
def setup_db():

    Base.metadata.create_all(engine)

    yield

    Base.metadata.drop_all(engine)


@pytest.fixture()
def session(setup_db):

    connection = engine.connect()

    transaction = connection.begin()

    session = TestingSessionLocal(bind=connection)

    yield session

    session.close()

    transaction.rollback()

    connection.close()


@pytest.fixture()
def client(session):

    def override_get_session():

        yield session

    app.dependency_overrides[get_session] = override_get_session

    return TestClient(app)
