from dependency_injector import containers, providers

from src.modules.auth.infrastructure.user_repository import UserRepository
from src.modules.auth.use_cases.register import RegisterUseCase
from src.modules.auth.use_cases.login import LoginUseCase


class AuthContainer(containers.DeclarativeContainer):
    db = providers.Object(None)

    user_repository = providers.Factory(UserRepository, db=db)

    register_use_case = providers.Factory(RegisterUseCase, user_repository=user_repository)
    login_use_case = providers.Factory(LoginUseCase, user_repository=user_repository)
