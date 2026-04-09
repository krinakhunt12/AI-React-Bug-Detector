from __future__ import annotations
from typing import Literal, Optional
from pydantic import BaseModel


class Issue(BaseModel):
    type: str
    severity: str
    line: int
    message: str
    fix: Optional[str] = None
    example: Optional[str] = None
    suggestion: Optional[str] = None


class FileReport(BaseModel):
    file: str
    issues: list[Issue]

class ReportResponse(BaseModel):
    status: Literal["success", "error"]
    report: list[FileReport]

    model_config = {
        "json_schema_extra": {
            "example": {
                "status": "success",
                "report": [
                    {
                        "file": "src/App.jsx",
                        "issues": [
                            {
                                "type": "useEffect-missing-dependency",
                                "severity": "warning",
                                "line": 34,
                                "message": "Missing dependency 'fetchData' in useEffect",
                                "suggestion": "Add 'fetchData' to the dependency array",
                            }
                        ],
                    }
                ],
            }
        }
    }
