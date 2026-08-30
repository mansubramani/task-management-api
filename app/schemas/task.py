from pydantic import BaseModel, ConfigDict, Field


class TaskCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str


class TaskUpdate(BaseModel):
    title: str = Field(min_length=1)
    description: str


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str

    model_config = ConfigDict(from_attributes=True)