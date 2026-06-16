from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker

engine = create_engine('postgresql://postgres:Dhruv%401110@localhost/pizza_delivery',echo=True)
Base = declarative_base()

Session = sessionmaker()