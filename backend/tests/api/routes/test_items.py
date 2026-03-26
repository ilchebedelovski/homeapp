import uuid

from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import FamilyNamespace, Item, ItemCreate, User, UserCreate
from tests.utils.item import create_random_item
from tests.utils.utils import random_email, random_lower_string


def create_namespace(db: Session, name: str | None = None) -> FamilyNamespace:
    namespace = FamilyNamespace(name=name or random_lower_string())
    db.add(namespace)
    db.commit()
    db.refresh(namespace)
    return namespace


def create_user_in_namespace(
    db: Session, namespace_id: uuid.UUID, *, is_superuser: bool = False
) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        is_superuser=is_superuser,
        family_namespace_id=namespace_id,
    )
    return crud.create_user(session=db, user_create=user_in)


def create_item_for_user(db: Session, owner: User) -> Item:
    return crud.create_item(
        session=db,
        item_in=ItemCreate(title=random_lower_string(), description=random_lower_string()),
        owner_id=owner.id,
    )


def test_create_item(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    data = {"title": "Foo", "description": "Fighters"}
    response = client.post(
        f"{settings.API_V1_STR}/items/",
        headers=superuser_token_headers,
        json=data,
    )
    assert response.status_code == 200
    content = response.json()
    assert content["title"] == data["title"]
    assert content["description"] == data["description"]
    assert "id" in content
    assert "owner_id" in content


def test_read_item(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    item = create_random_item(db)
    response = client.get(
        f"{settings.API_V1_STR}/items/{item.id}",
        headers=superuser_token_headers,
    )
    assert response.status_code == 200
    content = response.json()
    assert content["title"] == item.title
    assert content["description"] == item.description
    assert content["id"] == str(item.id)
    assert content["owner_id"] == str(item.owner_id)


def test_read_item_not_found(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    response = client.get(
        f"{settings.API_V1_STR}/items/{uuid.uuid4()}",
        headers=superuser_token_headers,
    )
    assert response.status_code == 404
    content = response.json()
    assert content["detail"] == "Item not found"


def test_read_item_not_enough_permissions(
    client: TestClient, normal_user_token_headers: dict[str, str], db: Session
) -> None:
    item = create_random_item(db)
    response = client.get(
        f"{settings.API_V1_STR}/items/{item.id}",
        headers=normal_user_token_headers,
    )
    assert response.status_code == 403
    content = response.json()
    assert content["detail"] == "Not enough permissions"


def test_read_items(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    create_random_item(db)
    create_random_item(db)
    response = client.get(
        f"{settings.API_V1_STR}/items/",
        headers=superuser_token_headers,
    )
    assert response.status_code == 200
    content = response.json()
    assert len(content["data"]) >= 2


def test_read_items_scoped_to_superuser_namespace(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    other_namespace = create_namespace(db)
    other_user = create_user_in_namespace(db, other_namespace.id)
    other_item = create_item_for_user(db, other_user)

    response = client.get(
        f"{settings.API_V1_STR}/items/",
        headers=superuser_token_headers,
    )
    assert response.status_code == 200
    item_ids = {item["id"] for item in response.json()["data"]}
    assert str(other_item.id) not in item_ids


def test_update_item(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    item = create_random_item(db)
    data = {"title": "Updated title", "description": "Updated description"}
    response = client.put(
        f"{settings.API_V1_STR}/items/{item.id}",
        headers=superuser_token_headers,
        json=data,
    )
    assert response.status_code == 200
    content = response.json()
    assert content["title"] == data["title"]
    assert content["description"] == data["description"]
    assert content["id"] == str(item.id)
    assert content["owner_id"] == str(item.owner_id)


def test_update_item_not_found(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    data = {"title": "Updated title", "description": "Updated description"}
    response = client.put(
        f"{settings.API_V1_STR}/items/{uuid.uuid4()}",
        headers=superuser_token_headers,
        json=data,
    )
    assert response.status_code == 404
    content = response.json()
    assert content["detail"] == "Item not found"


def test_superuser_cannot_read_item_from_other_namespace(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    other_namespace = create_namespace(db)
    other_user = create_user_in_namespace(db, other_namespace.id)
    other_item = create_item_for_user(db, other_user)

    response = client.get(
        f"{settings.API_V1_STR}/items/{other_item.id}",
        headers=superuser_token_headers,
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"


def test_superuser_cannot_update_item_from_other_namespace(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    other_namespace = create_namespace(db)
    other_user = create_user_in_namespace(db, other_namespace.id)
    other_item = create_item_for_user(db, other_user)

    response = client.put(
        f"{settings.API_V1_STR}/items/{other_item.id}",
        headers=superuser_token_headers,
        json={"title": "Updated title", "description": "Updated description"},
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"


def test_update_item_not_enough_permissions(
    client: TestClient, normal_user_token_headers: dict[str, str], db: Session
) -> None:
    item = create_random_item(db)
    data = {"title": "Updated title", "description": "Updated description"}
    response = client.put(
        f"{settings.API_V1_STR}/items/{item.id}",
        headers=normal_user_token_headers,
        json=data,
    )
    assert response.status_code == 403
    content = response.json()
    assert content["detail"] == "Not enough permissions"


def test_delete_item(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    item = create_random_item(db)
    response = client.delete(
        f"{settings.API_V1_STR}/items/{item.id}",
        headers=superuser_token_headers,
    )
    assert response.status_code == 200
    content = response.json()
    assert content["message"] == "Item deleted successfully"


def test_delete_item_not_found(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    response = client.delete(
        f"{settings.API_V1_STR}/items/{uuid.uuid4()}",
        headers=superuser_token_headers,
    )
    assert response.status_code == 404
    content = response.json()
    assert content["detail"] == "Item not found"


def test_superuser_cannot_delete_item_from_other_namespace(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    other_namespace = create_namespace(db)
    other_user = create_user_in_namespace(db, other_namespace.id)
    other_item = create_item_for_user(db, other_user)

    response = client.delete(
        f"{settings.API_V1_STR}/items/{other_item.id}",
        headers=superuser_token_headers,
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"


def test_delete_item_not_enough_permissions(
    client: TestClient, normal_user_token_headers: dict[str, str], db: Session
) -> None:
    item = create_random_item(db)
    response = client.delete(
        f"{settings.API_V1_STR}/items/{item.id}",
        headers=normal_user_token_headers,
    )
    assert response.status_code == 403
    content = response.json()
    assert content["detail"] == "Not enough permissions"
