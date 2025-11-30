from models import Base, Company, Dev, Freebie
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///freebies.db", echo=False)
Session = sessionmaker(bind=engine)
session = Session()

def debug():
    c = session.query(Company).first()
    d = session.query(Dev).first()
    print("Company freebies:", c.freebies)
    print("Company devs:", c.devs)
    print("Dev companies:", d.companies)
    print("Dev received one T-Shirt?", d.received_one("T-Shirt"))

    new_freebie = c.give_freebie(d, "Mug", 10, session)
    print("New freebie:", new_freebie.print_details())

    oldest = Company.oldest_company(session)
    print("Oldest company:", oldest.name, oldest.founding_year)

    devs = session.query(Dev).all()
    if len(devs) >= 2:
        giver = devs[0]
        receiver = devs[1]
        if giver.freebies:
            fb = giver.freebies[0]
            ok = giver.give_away(receiver, fb, session)
            print("Give away success:", ok)
            print("Freebie now belongs to:", fb.dev.name)

if __name__ == "__main__":
    debug()
