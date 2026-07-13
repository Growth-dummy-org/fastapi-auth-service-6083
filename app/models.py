from pydantic import BaseModel


class Auth(BaseModel):
    id: int
    name: str
    done: bool = False
    priority: str | None = None
