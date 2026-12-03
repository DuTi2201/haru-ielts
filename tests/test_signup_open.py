"""Registration is open: anyone may make an account (a learner), the first account of an empty database is the
owner's admin, SIGNUP_OPEN=false closes it again, and the anti-abuse checks still run. No database: the session
and the abuse service are stubbed."""
import asyncio
import unittest
from types import SimpleNamespace
from unittest import mock

from fastapi import HTTPException, Response

from app.api.routers import auth
from app.core.config import settings
from app.schemas import SignupRequest


def run(coro):
    return asyncio.run(coro)


class FakeDb:
    def __init__(self, existing: int):
        self.existing = existing
        self.added = []
        self.committed = False

    async def execute(self, _stmt):
        return SimpleNamespace(scalar_one=lambda: self.existing)

    def add(self, obj):
        self.added.append(obj)

    async def flush(self):
        for o in self.added:
            o.id = "11111111-1111-1111-1111-111111111111"

    async def commit(self):
        self.committed = True

    async def refresh(self, _obj):
        return None


def signup(db, email="learner@example.com", **patches):
    body = SignupRequest(email=email, password="password123", display_name="An")
    check = patches.get("check", mock.AsyncMock(return_value="learner@example.com"))
    with mock.patch.object(auth.abuse, "check_signup", check), \
         mock.patch.object(auth.abuse, "remember", mock.AsyncMock()) as remember, \
         mock.patch.object(auth.billing_settings, "refresh", mock.AsyncMock()):
        pair = run(auth.signup(body, SimpleNamespace(headers={}, client=None), Response(), db))
    return pair, remember


class SignupOpenTests(unittest.TestCase):
    def test_a_new_person_gets_a_learner_account_while_others_exist(self):
        db = FakeDb(existing=1)
        with mock.patch.object(settings, "SIGNUP_OPEN", True):
            pair, remember = signup(db)
        self.assertEqual([p.role for p in db.added], ["learner"])
        self.assertTrue(db.committed)
        self.assertTrue(pair.access_token)
        remember.assert_awaited_once()  # the browser / network trace the per-network cap counts

    def test_the_first_account_of_an_empty_database_is_the_admin_even_if_closed(self):
        db = FakeDb(existing=0)
        with mock.patch.object(settings, "SIGNUP_OPEN", False):
            signup(db)
        self.assertEqual([p.role for p in db.added], ["admin"])

    def test_closing_registration_refuses_new_accounts_and_makes_none(self):
        db = FakeDb(existing=3)
        with mock.patch.object(settings, "SIGNUP_OPEN", False), self.assertRaises(HTTPException) as cm:
            signup(db)
        self.assertEqual(cm.exception.status_code, 403)
        self.assertEqual(cm.exception.detail["code"], "registration_closed")
        self.assertEqual(db.added, [])

    def test_the_anti_abuse_check_still_runs_and_its_refusal_stops_the_signup(self):
        db = FakeDb(existing=2)
        refuse = mock.AsyncMock(side_effect=HTTPException(status_code=422, detail={"code": "disposable_email"}))
        with mock.patch.object(settings, "SIGNUP_OPEN", True), self.assertRaises(HTTPException) as cm:
            signup(db, email="x@mailinator.com", check=refuse)
        self.assertEqual(cm.exception.detail["code"], "disposable_email")
        self.assertEqual(db.added, [])
        self.assertFalse(db.committed)

    def test_signup_is_open_by_default(self):
        self.assertTrue(type(settings).model_fields["SIGNUP_OPEN"].default)


if __name__ == "__main__":
    unittest.main()
