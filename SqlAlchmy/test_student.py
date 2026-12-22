import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

import ORM_Filter


@pytest.fixture
def session(monkeypatch):
    engine = create_engine("sqlite://")
    ORM_Filter.StudentTable.metadata.create_all(engine)
    monkeypatch.setattr(ORM_Filter.StudentDB, "engine", engine)

    with Session(engine) as session:
        session.add_all([
            ORM_Filter.StudentTable(
                name="Amit", age=22, gender="Male", email="amit@test.com",
                DeptID=1, salary=30000, city="Pune",
            ),
            ORM_Filter.StudentTable(
                name="Neha", age=23, gender="Female", email="neha@test.com",
                DeptID=1, salary=35000, city="Mumbai",
            ),
        ])
        session.commit()
        yield session


def test_filter_by_city(session):
    assert ORM_Filter.filter_by_city("Pune") == ["Amit"]


def test_exist(session):
    assert ORM_Filter.FilterTable.Exist(session)