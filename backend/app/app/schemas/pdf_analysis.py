from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class AnalyzePdf(BaseModel):
    replaced_name: str
    resource_name: str

