import uuid

from fastapi import APIRouter, HTTPException, status
from sqlmodel import col, delete, select

from app import crud
from app.api.deps import NamespaceAdminDep, SessionDep
from app.models import (
    Item,
    MemberCreate,
    MemberRoleUpdate,
    User,
    UserCreate,
    UserPublic,
    UsersPublic,
)

router = APIRouter(prefix="/members", tags=["members"])


def get_namespace_member(
    *, session: SessionDep, namespace_id: uuid.UUID, user_id: uuid.UUID
) -> User | None:
    return session.exec(
        select(User).where(
            User.id == user_id,
            User.family_namespace_id == namespace_id,
        )
    ).first()


@router.get("/", response_model=UsersPublic)
def list_members(session: SessionDep, current_admin: NamespaceAdminDep) -> UsersPublic:
    """List all members in the admin's namespace."""
    members = session.exec(
        select(User).where(
            User.family_namespace_id == current_admin.family_namespace_id
        )
    ).all()
    return UsersPublic(data=list(members), count=len(members))


@router.post("/", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
def create_member(
    *,
    session: SessionDep,
    current_admin: NamespaceAdminDep,
    member_in: MemberCreate,
) -> UserPublic:
    """Create a new member in the admin's namespace."""
    existing = crud.get_user_by_email(session=session, email=member_in.email)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A user with this email already exists.",
        )

    user_create = UserCreate(
        email=member_in.email,
        full_name=member_in.full_name,
        password=member_in.password,
        is_superuser=member_in.is_superuser,
        family_namespace_id=current_admin.family_namespace_id,
    )
    user = crud.create_user(session=session, user_create=user_create)
    return UserPublic.model_validate(user)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_member(
    *,
    session: SessionDep,
    current_admin: NamespaceAdminDep,
    user_id: uuid.UUID,
) -> None:
    """Remove a member from the admin's namespace."""
    if user_id == current_admin.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admins cannot remove themselves.",
        )

    user = get_namespace_member(
        session=session,
        namespace_id=current_admin.family_namespace_id,
        user_id=user_id,
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Member not found."
        )

    statement = (
        delete(Item)
        .where(col(Item.owner_id) == user_id)
        .where(col(Item.family_namespace_id) == current_admin.family_namespace_id)
    )
    session.exec(statement)
    session.delete(user)
    session.commit()


@router.patch("/{user_id}/role", response_model=UserPublic)
def update_member_role(
    *,
    session: SessionDep,
    current_admin: NamespaceAdminDep,
    user_id: uuid.UUID,
    role_in: MemberRoleUpdate,
) -> UserPublic:
    """Update the role (is_superuser) of a member in the admin's namespace."""
    user = get_namespace_member(
        session=session,
        namespace_id=current_admin.family_namespace_id,
        user_id=user_id,
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Member not found."
        )

    user.is_superuser = role_in.is_superuser
    session.add(user)
    session.commit()
    session.refresh(user)
    return UserPublic.model_validate(user)
