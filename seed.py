from models import Base, Company, Dev, Freebie
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///freebies.db", echo=False)
Session = sessionmaker(bind=engine)
session = Session()

Base.metadata.create_all(engine)

c1 = Company(name="HackCorp", founding_year=2010)
c2 = Company(name="SwagTech", founding_year=2005)
d1 = Dev(name="Ada")
d2 = Dev(name="Linus")

session.add_all([c1, c2, d1, d2])
session.commit()

f1 = Freebie(item_name="Sticker Pack", value=1, dev_id=d1.id, company_id=c1.id)
f2 = Freebie(item_name="T-Shirt", value=25, dev_id=d1.id, company_id=c2.id)
f3 = Freebie(item_name="Laptop Sleeve", value=45, dev_id=d2.id, company_id=c1.id)

session.add_all([f1, f2, f3])
session.commit()

print("Seed data created!")
for f in session.query(Freebie).all():
    print(f.print_details())
