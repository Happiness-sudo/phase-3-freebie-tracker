from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()

class Company(Base):
    __tablename__ = "companies"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    founding_year = Column(Integer)

    freebies = relationship("Freebie", backref="company", cascade="all, delete-orphan")

    @property
    def devs(self):
        return list({f.dev for f in self.freebies})

    def give_freebie(self, dev, item_name, value, session):
        freebie = Freebie(item_name=item_name, value=value, dev_id=dev.id, company_id=self.id)
        session.add(freebie)
        session.commit()
        return freebie

    @classmethod
    def oldest_company(cls, session):
        return session.query(cls).order_by(cls.founding_year.asc()).first()

class Dev(Base):
    __tablename__ = "devs"
    id = Column(Integer, primary_key=True)
    name = Column(String)

    freebies = relationship("Freebie", backref="dev", cascade="all, delete-orphan")

    @property
    def companies(self):
        return list({f.company for f in self.freebies})

    def received_one(self, item_name):
        return any(f.item_name == item_name for f in self.freebies)

    def give_away(self, new_dev, freebie, session):
        if freebie.dev_id != self.id:
            return False
        freebie.dev_id = new_dev.id
        freebie.dev = new_dev
        session.add(freebie)
        session.commit()
        return True

class Freebie(Base):
    __tablename__ = "freebies"
    id = Column(Integer, primary_key=True)
    item_name = Column(String)
    value = Column(Integer)
    dev_id = Column(Integer, ForeignKey("devs.id"))
    company_id = Column(Integer, ForeignKey("companies.id"))

    def print_details(self):
        dev_name = self.dev.name if self.dev else f"(dev_id={self.dev_id})"
        company_name = self.company.name if self.company else f"(company_id={self.company_id})"
        return f"{dev_name} owns a {self.item_name} from {company_name}."
