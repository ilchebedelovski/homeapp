import uuid

from sqlmodel import Session, select

from app.models import Item, User


def get_user_in_namespace(
    *, session: Session, user_id: uuid.UUID, namespace_id: uuid.UUID
) -> User | None:
    return session.exec(
        select(User).where(
            User.id == user_id,
            User.family_namespace_id == namespace_id,
        )
    ).first()


def get_item_in_namespace(
    *, session: Session, item_id: uuid.UUID, namespace_id: uuid.UUID
) -> Item | None:
    return session.exec(
        select(Item).where(
            Item.id == item_id,
            Item.family_namespace_id == namespace_id,
        )
    ).first()


def can_manage_item(*, current_user: User, item: Item) -> bool:
    return current_user.is_superuser or item.owner_id == current_user.id
