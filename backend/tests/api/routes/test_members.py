"""Tests for the namespace-scoped member management API (/api/v1/members)."""
import uuid

from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import FamilyNamespace, Item, ItemCreate, User, UserCreate
from tests.utils.user import user_authentication_headers
from tests.utils.utils import random_email, random_lower_string

MEMBERS_URL = f"{settings.API_V1_STR}/members"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def create_namespace(db: Session, name: str | None = None) -> FamilyNamespace:
    ns = FamilyNamespace(name=name or random_lower_string())
    db.add(ns)
    db.commit()
    db.refresh(ns)
    return ns


def create_admin_in_namespace(
    db: Session, namespace_id: uuid.UUID, password: str | None = None
) -> tuple[User, str]:
    pw = password or random_lower_string()
    user_in = UserCreate(
        email=random_email(),
        password=pw,
        is_superuser=True,
        family_namespace_id=namespace_id,
    )
    user = crud.create_user(session=db, user_create=user_in)
    return user, pw


def create_member_in_namespace(
    db: Session, namespace_id: uuid.UUID, password: str | None = None
) -> tuple[User, str]:
    pw = password or random_lower_string()
    user_in = UserCreate(
        email=random_email(),
        password=pw,
        is_superuser=False,
        family_namespace_id=namespace_id,
    )
    user = crud.create_user(session=db, user_create=user_in)
    return user, pw


# ---------------------------------------------------------------------------
# GET /members
# ---------------------------------------------------------------------------


def test_admin_can_list_namespace_members(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    admin = crud.get_user_by_email(session=db, email=settings.FIRST_SUPERUSER)
    assert admin is not None

    same_namespace_member, _ = create_member_in_namespace(db, admin.family_namespace_id)
    other_namespace = create_namespace(db)
    other_member, _ = create_member_in_namespace(db, other_namespace.id)

    r = client.get(MEMBERS_URL, headers=superuser_token_headers)
    assert r.status_code == 200
    body = r.json()
    member_ids = {entry["id"] for entry in body["data"]}
    assert str(same_namespace_member.id) in member_ids
    assert str(other_member.id) not in member_ids
    assert body["count"] == len(body["data"])


def test_member_cannot_list_namespace_members(
    client: TestClient, db: Session
) -> None:
    ns = create_namespace(db)
    _, pw = create_member_in_namespace(db, ns.id)
    member, member_pw = create_member_in_namespace(db, ns.id)
    headers = user_authentication_headers(
        client=client, email=member.email, password=member_pw
    )
    r = client.get(MEMBERS_URL, headers=headers)
    assert r.status_code == 403


# ---------------------------------------------------------------------------
# POST /members
# ---------------------------------------------------------------------------


def test_admin_can_invite_member(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    email = random_email()
    data = {
        "email": email,
        "full_name": "New Member",
        "password": random_lower_string(),
        "is_superuser": False,
    }
    r = client.post(MEMBERS_URL, headers=superuser_token_headers, json=data)
    assert r.status_code == 201
    body = r.json()
    assert body["email"] == email


def test_member_cannot_invite(client: TestClient, db: Session) -> None:
    ns = create_namespace(db)
    member, member_pw = create_member_in_namespace(db, ns.id)
    headers = user_authentication_headers(
        client=client, email=member.email, password=member_pw
    )
    data = {
        "email": random_email(),
        "password": random_lower_string(),
        "is_superuser": False,
    }
    r = client.post(MEMBERS_URL, headers=headers, json=data)
    assert r.status_code == 403


def test_admin_cannot_invite_duplicate_email(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    email = random_email()
    data = {"email": email, "password": random_lower_string(), "is_superuser": False}
    r = client.post(MEMBERS_URL, headers=superuser_token_headers, json=data)
    assert r.status_code == 201
    r2 = client.post(MEMBERS_URL, headers=superuser_token_headers, json=data)
    assert r2.status_code == 409


# ---------------------------------------------------------------------------
# DELETE /members/{user_id}
# ---------------------------------------------------------------------------


def test_admin_can_remove_member(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    # Invite a fresh member to remove
    email = random_email()
    create_r = client.post(
        MEMBERS_URL,
        headers=superuser_token_headers,
        json={"email": email, "password": random_lower_string(), "is_superuser": False},
    )
    assert create_r.status_code == 201
    member_id = create_r.json()["id"]

    r = client.delete(f"{MEMBERS_URL}/{member_id}", headers=superuser_token_headers)
    assert r.status_code == 204


def test_admin_can_remove_member_with_owned_items(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    admin = crud.get_user_by_email(session=db, email=settings.FIRST_SUPERUSER)
    assert admin is not None

    member, _ = create_member_in_namespace(db, admin.family_namespace_id)
    item = crud.create_item(
        session=db,
        item_in=ItemCreate(title=random_lower_string(), description=random_lower_string()),
        owner_id=member.id,
    )
    item_id = item.id

    r = client.delete(f"{MEMBERS_URL}/{member.id}", headers=superuser_token_headers)
    assert r.status_code == 204
    db.expire_all()
    assert db.get(Item, item_id) is None


def test_admin_cannot_remove_member_from_other_namespace(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    # Create a separate namespace and a member in it
    other_ns = create_namespace(db)
    other_member, _ = create_member_in_namespace(db, other_ns.id)

    r = client.delete(
        f"{MEMBERS_URL}/{other_member.id}", headers=superuser_token_headers
    )
    assert r.status_code == 404


def test_admin_cannot_self_delete(
    client: TestClient, db: Session
) -> None:
    ns = create_namespace(db)
    admin, admin_pw = create_admin_in_namespace(db, ns.id)
    headers = user_authentication_headers(
        client=client, email=admin.email, password=admin_pw
    )
    r = client.delete(f"{MEMBERS_URL}/{admin.id}", headers=headers)
    assert r.status_code == 403


# ---------------------------------------------------------------------------
# PATCH /members/{user_id}/role
# ---------------------------------------------------------------------------


def test_admin_can_update_member_role(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    # Create a member via the API
    email = random_email()
    create_r = client.post(
        MEMBERS_URL,
        headers=superuser_token_headers,
        json={"email": email, "password": random_lower_string(), "is_superuser": False},
    )
    assert create_r.status_code == 201
    member_id = create_r.json()["id"]

    r = client.patch(
        f"{MEMBERS_URL}/{member_id}/role",
        headers=superuser_token_headers,
        json={"is_superuser": True},
    )
    assert r.status_code == 200
    assert r.json()["is_superuser"] is True


def test_admin_cannot_update_member_role_from_other_namespace(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    other_ns = create_namespace(db)
    other_member, _ = create_member_in_namespace(db, other_ns.id)

    r = client.patch(
        f"{MEMBERS_URL}/{other_member.id}/role",
        headers=superuser_token_headers,
        json={"is_superuser": True},
    )
    assert r.status_code == 404


def test_member_cannot_update_role(client: TestClient, db: Session) -> None:
    ns = create_namespace(db)
    admin, admin_pw = create_admin_in_namespace(db, ns.id)
    member, member_pw = create_member_in_namespace(db, ns.id)

    non_admin_headers = user_authentication_headers(
        client=client, email=member.email, password=member_pw
    )
    r = client.patch(
        f"{MEMBERS_URL}/{admin.id}/role",
        headers=non_admin_headers,
        json={"is_superuser": False},
    )
    assert r.status_code == 403
