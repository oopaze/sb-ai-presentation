from dependency_injector import containers, providers
from src.modules.auth.infrastructure.user_repository import UserRepository
from src.modules.auth.serializers.user_serializer import UserSerializer
from src.modules.auth.use_cases.register import RegisterUseCase
from src.modules.auth.use_cases.login import LoginUseCase


class AuthContainer(containers.DeclarativeContainer):
    db = providers.Object(None)

    user_repository = providers.Factory(UserRepository, db=db)
    user_serializer = providers.Singleton(UserSerializer)

    register_use_case = providers.Factory(
        RegisterUseCase,
        user_repository=user_repository,
        user_serializer=user_serializer,
    )
    login_use_case = providers.Factory(
        LoginUseCase,
        user_repository=user_repository,
    )
