import os
from dotenv import load_dotenv

from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

load_dotenv()


class Model(DeclarativeBase):
    metadata = MetaData(naming_convention={
        'ix': 'ix_%(column_0_label)s',
        "uq": "uq_%(table_name)s_%(column_0_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
        "pk": "pk_%(table_name)s",
    })
 
engine = create_engine(
    url="sqlite:///db.sqlite",
    echo=False,
)

SessionMaker = sessionmaker(engine)

async_engine = create_async_engine(
    url="sqlite+aiosqlite:///db.sqlite",
    echo=False,
)

AsyncSessionMaker = async_sessionmaker(async_engine)


class ModelOADC(DeclarativeBase):
    metadata = MetaData(naming_convention={
        'ix': 'ix_%(column_0_label)s',
        "uq": "uq_%(table_name)s_%(column_0_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
        "pk": "pk_%(table_name)s",
    })


oadc_db_path = os.getenv('OSU_API_DATA_CACHE_DB_PATH')

if oadc_db_path is not None:
    url = f'sqlite:///{oadc_db_path}'
    oadc_engine = create_engine(
        url=url,
        echo=False,
    )
    oadc_SessionMaker = sessionmaker(oadc_engine)


def get_oadc_engine():
    db_path = os.environ['OSU_API_DATA_CACHE_DB_PATH']
    url = f'sqlite:///{db_path}'
    return create_engine(
        url=url,
        echo=False,
    )


def get_oadc_SessionMaker():
    return sessionmaker(get_oadc_engine())
