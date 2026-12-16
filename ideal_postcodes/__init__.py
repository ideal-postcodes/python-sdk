"""IdealPostcodes address and key client."""

from .client import IdealPostcodes
from .errors import (
    APIError,
    AuthenticationError,
    ClientError,
    NotFoundError,
    PaymentRequiredError,
    ProtocolError,
    RateLimitError,
    ResponseValidationWarning,
    ServerError,
    TransportError,
)
from .page import Page

__all__ = [
    "IdealPostcodes",
    "APIError",
    "AuthenticationError",
    "ClientError",
    "NotFoundError",
    "PaymentRequiredError",
    "ProtocolError",
    "RateLimitError",
    "ResponseValidationWarning",
    "ServerError",
    "TransportError",
    "Page",
]
