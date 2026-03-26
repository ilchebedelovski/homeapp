import pytest

from sqlalchemy.exc import IntegrityError
from sqlmodel import Session

from app import crud
from app.models import FamilyNamespace, Item, ItemCreate, User, UserCreate
from tests.utils.utils import random_email, random_lower_string


def test_create_user_assigns_family_namespace(db: Session) -> None:
    user = crud.create_user(
        session=db,
        user_create=UserCreate(
            email=random_email(),
            password=random_lower_string(),
        ),
    )

    assert user.family_namespace_id is not None
    assert user.family_namespace is not None


def test_create_item_uses_owner_family_namespace(db: Session) -> None:
    user = crud.create_user(
        session=db,
        user_create=UserCreate(
            email=random_email(),
            password=random_lower_string(),
        ),
    )

    item = crud.create_item(
        session=db,
        item_in=ItemCreate(title=random_lower_string(), description=random_lower_string()),
        owner_id=user.id,
    )

    assert item.family_namespace_id == user.family_namespace_id


def test_cross_namespace_item_owner_reference_is_rejected(db: Session) -> None:
    namespace_a = FamilyNamespace(name=f"family-{random_lower_string()}")
    namespace_b = FamilyNamespace(name=f"family-{random_lower_string()}")
    db.add(namespace_a)
    db.add(namespace_b)
    db.commit()
    db.refresh(namespace_a)
    db.refresh(namespace_b)

    owner = User(
        email=random_email(),
        hashed_password=random_lower_string(),
        family_namespace_id=namespace_a.id,
    )
    db.add(owner)
    db.commit()
    db.refresh(owner)

    item = Item(
        title=random_lower_string(),
        description=random_lower_string(),
        owner_id=owner.id,
        family_namespace_id=namespace_b.id,
    )
    db.add(item)

    with pytest.raises(IntegrityError):
        db.commit()

    db.rollback()