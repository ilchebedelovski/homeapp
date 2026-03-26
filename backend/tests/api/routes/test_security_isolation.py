import uuid

from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import FamilyNamespace, Item, ItemCreate, User, UserCreate
from tests.utils.user import user_authentication_headers
from tests.utils.utils import random_email, random_lower_string

ITEMS_URL = f"{settings.API_V1_STR}/items"
USERS_URL = f"{settings.API_V1_STR}/users"
MEMBERS_URL = f"{settings.API_V1_STR}/members"


def create_namespace(db: Session, name: str | None = None) -> FamilyNamespace:
    namespace = FamilyNamespace(name=name or random_lower_string())
    db.add(namespace)
    db.commit()
    db.refresh(namespace)
    return namespace


def create_user_in_namespace(
    db: Session,
    namespace_id: uuid.UUID,
    *,
    is_superuser: bool = False,
    password: str | None = None,
) -> tuple[User, str]:
    user_password = password or random_lower_string()
    user_in = UserCreate(
        email=random_email(),
        password=user_password,
        is_superuser=is_superuser,
        family_namespace_id=namespace_id,
    )
    user = crud.create_user(session=db, user_create=user_in)
    return user, user_password


def create_item_for_user(db: Session, owner: User) -> Item:
    return crud.create_item(
        session=db,
        item_in=ItemCreate(title=random_lower_string(), description=random_lower_string()),
        owner_id=owner.id,
    )


def test_protected_routes_require_authentication(client: TestClient) -> None:
    routes = [
        ("get", f"{ITEMS_URL}/"),
        ("get", f"{USERS_URL}/me"),
        ("get", f"{MEMBERS_URL}/"),
    ]

    for method, path in routes:
        response = getattr(client, method)(path)
        assert response.status_code == 401
        assert response.json() == {"detail": "Not authenticated"}


def test_member_is_denied_admin_only_routes(client: TestClient, db: Session) -> None:
    namespace = create_namespace(db)
    member, member_password = create_user_in_namespace(db, namespace.id)
    headers = user_authentication_headers(
        client=client, email=member.email, password=member_password
    )

    responses = [
        client.get(f"{USERS_URL}/", headers=headers),
        client.get(f"{MEMBERS_URL}/", headers=headers),
    ]

    for response in responses:
        assert response.status_code == 403
        assert response.json() == {"detail": "The user doesn't have enough privileges"}


def test_items_cross_namespace_access_is_denied(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    other_namespace = create_namespace(db)
    other_user, _ = create_user_in_namespace(db, other_namespace.id)
    other_item = create_item_for_user(db, other_user)

    read_response = client.get(
        f"{ITEMS_URL}/{other_item.id}", headers=superuser_token_headers
    )
    update_response = client.put(
        f"{ITEMS_URL}/{other_item.id}",
        headers=superuser_token_headers,
        json={"title": "Updated", "description": "Updated"},
    )
    delete_response = client.delete(
        f"{ITEMS_URL}/{other_item.id}", headers=superuser_token_headers
    )

    for response in (read_response, update_response, delete_response):
        assert response.status_code == 404
        assert response.json() == {"detail": "Item not found"}


def test_users_cross_namespace_access_is_denied(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    other_namespace = create_namespace(db)
    other_user, _ = create_user_in_namespace(db, other_namespace.id)

    read_response = client.get(
        f"{USERS_URL}/{other_user.id}", headers=superuser_token_headers
    )
    update_response = client.patch(
        f"{USERS_URL}/{other_user.id}",
        headers=superuser_token_headers,
        json={"full_name": "Updated Name"},
    )
    delete_response = client.delete(
        f"{USERS_URL}/{other_user.id}", headers=superuser_token_headers
    )

    assert read_response.status_code == 404
    assert read_response.json() == {"detail": "User not found"}
    assert update_response.status_code == 404
    assert update_response.json() == {
        "detail": "The user with this id does not exist in the system"
    }
    assert delete_response.status_code == 404
    assert delete_response.json() == {"detail": "User not found"}


def test_members_cross_namespace_access_is_denied(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    other_namespace = create_namespace(db)
    other_member, _ = create_user_in_namespace(db, other_namespace.id)

    delete_response = client.delete(
        f"{MEMBERS_URL}/{other_member.id}", headers=superuser_token_headers
    )
    role_response = client.patch(
        f"{MEMBERS_URL}/{other_member.id}/role",
        headers=superuser_token_headers,
        json={"is_superuser": True},
    )

    for response in (delete_response, role_response):
        assert response.status_code == 404
        assert response.json() == {"detail": "Member not found."}
