"""Domain errors raised by agents, connectors, and the API layer."""


class AgentError(Exception):
    """Base class for all fin-ops agent errors."""


class ValidationFailed(AgentError):
    """Input or output failed Pydantic validation or business rule checks."""


class NotAuthorized(AgentError):
    """Caller lacks permission to invoke an agent or access a resource."""


class ConnectorError(AgentError):
    """An upstream connector (market data, CRM, OCR, object store) failed."""
