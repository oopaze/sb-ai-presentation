from dependency_injector import containers, providers
from src.modules.health.use_case.check_health import CheckHealthUseCase

class HealthContainer(containers.DeclarativeContainer):
    check_health_use_case = providers.Factory(CheckHealthUseCase)


container = HealthContainer()
