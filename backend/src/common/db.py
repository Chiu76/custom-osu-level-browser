import os
from dotenv import load_dotenv

from sqlalchemy import create_engine, MetaData, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker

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



class ModelOADC(DeclarativeBase):
    metadata = MetaData(naming_convention={
        'ix': 'ix_%(column_0_label)s',
        "uq": "uq_%(table_name)s_%(column_0_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
        "pk": "pk_%(table_name)s",
    })


osu_api_data_cache_db_path = os.getenv('OSU_API_DATA_CACHE_DB_PATH')

if osu_api_data_cache_db_path is not None:
    url = f'sqlite:///{osu_api_data_cache_db_path}'
    osu_api_data_cache_engine = create_engine(
        url=url,
        echo=False,
    )
    osu_api_data_cache_sessionmaker = sessionmaker(osu_api_data_cache_engine)


def get_osu_api_data_cache_engine():
    db_path = os.environ['OSU_API_DATA_CACHE_DB_PATH']
    url = f'sqlite:///{db_path}'
    return create_engine(
        url=url,
        echo=False,
    )


def get_osu_api_data_cache_sessionmaker():
    engine = get_osu_api_data_cache_engine()
    return sessionmaker(engine)
