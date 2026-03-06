"""
Clinical Guardian - Shared API Response Schemas
"""
from typing import Any, Optional, List


class APIResponse:
    """Standardized API response format"""

    @staticmethod
    def success(data: Any = None, message: str = "Success", meta: Optional[dict] = None):
        response = {
            "success": True,
            "message": message,
            "data": data,
        }
        if meta:
            response["meta"] = meta
        return response

    @staticmethod
    def error(message: str = "Error", errors: Optional[List[str]] = None, code: int = 400):
        return {
            "success": False,
            "message": message,
            "errors": errors or [],
            "code": code,
        }

    @staticmethod
    def paginated(data: List[Any], total: int, page: int, page_size: int):
        return {
            "success": True,
            "data": data,
            "meta": {
                "total": total,
                "page": page,
                "page_size": page_size,
                "total_pages": (total + page_size - 1) // page_size,
            },
        }
