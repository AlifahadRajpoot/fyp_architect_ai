from db.session import create_db_and_tables

async def init_db():
    await create_db_and_tables()