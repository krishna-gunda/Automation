class IntegrationError(Exception):
    pass


class IntegrationDisabledError(IntegrationError):
    pass


class InvalidIntegrationRequestError(IntegrationError):
    pass
