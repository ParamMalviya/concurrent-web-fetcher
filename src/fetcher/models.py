from pydantic import BaseModel
from enum import StrEnum

class Status(StrEnum):
    OK = "ok"
    HTTP_ERROR = "http_error"
    NETWORK_ERROR = "network_error"
    BLOCKED = "blocked_by_robots"
    NOT_HTML = "not_html"

class Page(BaseModel):
    pass