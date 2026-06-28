from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from asyncio import gather, ensure_future,wait
from doc2json.db.sessions import async_session, get_session
from kink import inject, di
from asyncpg_lostream.lostream import PGLargeObject
from uuid import UUID
import psycopg2
from doc2json.core.config import settings

async def get_db() -> AsyncSession:
    async with async_session() as session:
        yield session
        await session.commit()


def get_repository(repository):
    def _get_repository(session: AsyncSession = Depends(get_db)):
        return repository(session)

    return _get_repository


class AsyncDbContextManager:
    session = None
    depends: Depends = None
    def __init__(self, depends: Depends = Depends(get_db, use_cache=False)) -> None:
        self.depends = depends

    def __enter__(self):
        if(self.session is None):
            self.session = self.depends
            yield self.session
        return self.session
    def __aenter__(self):
        if(self.session is None):
            self.session = anext(self.depends)
        return self.session
    def __await__(self):
        return self.session()
    def __exit__(self, exc_type, exc_value, traceback):
        print(f"self.session.close();")
    def __aexit__(self, exc_type, exc_value, traceback):
        print(f"aaaaself.session.close();")

async def get_async_db():
    with AsyncDbContextManager(get_db()) as db:
        yield db

# class AbstractRepository:
#     inter_session = None
#     def __init__(self, session_generator: AsyncSession) -> None:
#         self.session_generator = session_generator
  
#     def get_session(self) -> AsyncSession:
#         return self.session_generator
    
# def get_abs_repository(repository: AbstractRepository):
#     def _get_abs_repository(session: AsyncSession = get_db):
#         return repository(session)

#     return _get_abs_repository

from kink import inject, di
from doc2json.db.sessions import async_session
import logging

di.factories["get_session"] = lambda di: get_session

@inject
class AbstractRepository:
    logger = logging.getLogger(__name__)
    def __init__(self, get_session: AsyncSession) -> None:
        self.get_session: AsyncSession = get_session

    async def create_attachment(self, path: str):
        async with self.get_session() as session:
            await session.execute("INSERT INTO attachment (path) VALUES ($1)", path)
    
    def retrieve_file(self, lob_oid: int, newFilePath: str) -> str:
        """ Retrieve a BLOB From a table """
        conn = None
        try:
            with psycopg2.connect(
                host=settings.postgres_server,
                dbname=settings.postgres_db,
                user=settings.postgres_user,
                password=settings.postgres_password,
                port=settings.postgres_port
            ) as conn:
                # Creating a cursor with name cur.
                lob = conn.lobject(oid=lob_oid, mode='r')
                lob.export(newFilePath)
                lob.close()
            return newFilePath
        except (Exception, psycopg2.DatabaseError) as error:
            self.logger.error(error)
            raise (error)
        finally:
            if conn is not None:
                conn.commit()

    def store_json(self, doc_id: UUID, file_path: str):
        self.__store_file(doc_id, "text_content", file_path)

    def __store_file(self, doc_id: UUID, lob_column: str, file_path: str):
        """ Retrieve a BLOB From a table """
        conn = None
        try:
            # connect to the PostgreSQL server
            # & creating a cursor object
            with psycopg2.connect(
                host=settings.postgres_server,
                dbname=settings.postgres_db,
                user=settings.postgres_user,
                password=settings.postgres_password,
                port=settings.postgres_port
            ) as conn:
                # Creating a cursor with name cur.
                with conn.cursor() as cur:
                    # Retrieve BLOB data from the database.
                    doc_id_str = doc_id.hex
                    cur.execute('SELECT * from document where id = %(doc_id)s', {'doc_id': doc_id_str})
                    if(cur.rowcount<1):
                        raise Exception("No record found with id: " + str(doc_id))
                    lob = conn.lobject(oid=0, mode='n', new_file=file_path)
                    params = {'doc_id': doc_id_str, 'lob_id': lob.oid}
                    update_sql = f"UPDATE document SET {lob_column} = %(lob_id)s where id = %(doc_id)s"
                    cur.execute(update_sql, params)
                    lob.close()
                self.logger.info("cur.description.count: " + str(cur.rowcount))
        except (Exception, psycopg2.DatabaseError) as error:
            self.logger.error(error)
            raise (error)
        finally:
            if conn is not None:
                # Commit the changes to the database
                conn.commit()

# repository = di[UserRepository] # will retrieve instance of UserRepository from di container
# repository.connection # mysql db connection is resolved and available to use.