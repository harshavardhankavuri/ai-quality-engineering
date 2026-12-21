import sqlite3

import pytest

from week17_git_sql_data import test_data as data
from week17_git_sql_data.exercises import (
    average_duration_by_area,
    cases_in_area,
    failures_in_run,
    never_run,
)


@pytest.fixture
def db():
    connection = sqlite3.connect(":memory:")
    connection.executescript("""
        CREATE TABLE cases (id TEXT, name TEXT, area TEXT);
        CREATE TABLE results (case_id TEXT, run INTEGER, status TEXT, duration_ms INTEGER);
        INSERT INTO cases VALUES ('C','Pay','checkout'), ('A','Log in','login'),
                                 ('B','Log out','login'), ('D','Refund','checkout');
        INSERT INTO results VALUES ('A',1,'PASS',100), ('B',1,'FAIL',300), ('C',1,'FAIL',50),
                                   ('A',2,'FAIL',200);
    """)
    yield connection
    connection.close()


def test_cases_in_area(db):
    assert cases_in_area(db, "login") == ["A", "B"]


def test_queries_use_parameters(db):
    assert cases_in_area(db, "x' OR '1'='1") == []


def test_failures_in_run(db):
    assert failures_in_run(db, 1) == [("B", "Log out"), ("C", "Pay")]
    assert failures_in_run(db, 9) == []


def test_never_run(db):
    assert never_run(db) == ["D"]


def test_average_duration_by_area(db):
    assert average_duration_by_area(db) == {"login": 200.0, "checkout": 50.0}


def test_make_users_is_repeatable_and_synthetic():
    users = data.make_users(30, seed=1)
    assert users == data.make_users(30, seed=1)
    assert users != data.make_users(30, seed=2)
    assert [user["id"] for user in users] == list(range(1, 31))
    assert len({user["email"] for user in users}) == 30
    assert all(user["email"].endswith("@example.test") for user in users)
    assert {user["area"] for user in users} == set(data.AREAS)


@pytest.fixture
def user_db():
    connection = sqlite3.connect(":memory:")
    data.create_schema(connection)
    yield connection
    connection.close()


def test_store_and_find(user_db):
    data.create_schema(user_db)
    users = data.make_users(3)
    data.reset_users(user_db, users)
    data.reset_users(user_db, users)
    assert data.find_user(user_db, users[1]["email"]) == users[1]
    assert data.find_user(user_db, "nobody@example.test") is None


def test_failed_reset_keeps_previous_rows(user_db):
    users = data.make_users(2)
    data.reset_users(user_db, users)
    with pytest.raises(sqlite3.IntegrityError):
        data.reset_users(user_db, [users[0], users[0]])
    assert data.find_user(user_db, users[1]["email"]) == users[1]
