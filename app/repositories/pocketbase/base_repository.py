"""
Base repository for PocketBase collections.
"""

from typing import Any, Dict, List, Optional

from app.repositories.pocketbase.client import PocketBaseClient


class BaseRepository:
    """
    Generic CRUD skeleton for PocketBase.
    """

    collection: str = ""

    def __init__(self, client: PocketBaseClient) -> None:
        self.client = client

    async def find_all(self) -> List[Dict[str, Any]]:
        """
        Retrieve all records for the collection.
        """
        raise NotImplementedError

    async def find_by_id(self, record_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve a record by id.
        """
        raise NotImplementedError

    async def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a record.
        """
        raise NotImplementedError

    async def update(self, record_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Update a record by id.
        """
        raise NotImplementedError

    async def delete(self, record_id: str) -> None:
        """
        Delete a record by id.
        """
        raise NotImplementedError
