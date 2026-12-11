
from pydantic import BaseModel, Field, ConfigDict


class EmployeeInput(BaseModel):

    model_config = ConfigDict(extra="forbid")

    city: str = Field(min_length=1)
    city_development_index: float = Field(ge=0, le=1)

    gender: str = Field(min_length=1)
    relevent_experience: str = Field(min_length=1)
    enrolled_university: str = Field(min_length=1)

    education_level: str = Field(min_length=1)
    major_discipline: str = Field(min_length=1)

    experience: str = Field(min_length=1)
    company_size: str = Field(min_length=1)
    company_type: str = Field(min_length=1)

    last_new_job: str = Field(min_length=1)
    training_hours: int = Field(ge=0)


class PredictionResponse(BaseModel):

    prediction: int
    prediction_label: str
    probability_job_change: float
    probability_no_job_change: float
    message: str
