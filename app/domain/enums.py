from enum import Enum


class RequestType(str, Enum):
    TECHNICAL_SUPPORT = "TECHNICAL_SUPPORT"
    INFORMATION = "INFORMATION"
    INQUIRY = "INQUIRY"


class RequestPriority(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


class RequestStatus(str, Enum):
    RECEIVED = "RECEIVED"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"

