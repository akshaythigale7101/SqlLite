from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from Junction import ORMDB
from ORM_Filter import filter_by_city 
from ORM_Table import Base, student


def test_filter_by_city(monkeypatch):
    engine = create_engine("sqlite:///:memory:")   # temporary database
    Base.metadata.create_all(engine)
    monkeypatch.setattr(ORMDB, "engine", engine)

    with Session(engine) as session:
        session.add(student(id=1, name="Amit", age=20, gender="Male",
                            email="amit@test.com", DeptID=10, salary=30000, city="Pune"))
        session.add(student(id=2, name="Neha", age=21, gender="Female",
                            email="neha@test.com", DeptID=10, salary=35000, city="Mumbai"))
        session.commit()

    assert filter_by_city("Pune") == ["Amit"]#