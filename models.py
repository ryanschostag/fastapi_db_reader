from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field, RootModel, model_validator


class TableSchema(RootModel[Dict[str, str]]):
    """
    Represents the schema of a database table, mapping column names to their SQL types.
    """
    pass


class TableModel(RootModel[Dict[str, str]]):
    """
    Represents a database table with its fields and their types.
    """
    pass


class TableWrapper(RootModel[Dict[str, TableModel]]):
    """One table name → table schema"""
    pass


class QueryRequest(BaseModel):
    """
    Represents a request to query a database table."""
    table: str
    fields: Optional[List[str]] = None
    filters: Optional[Dict[str, Any]] = None
    limit: Optional[int] = Field(default=None, ge=0, strict=True, description="Maximum number of rows to return")
    page: Optional[int] = Field(default=None, ge=1, strict=True, description="1-based page number to return")
    page_size: Optional[int] = Field(default=None, ge=1, strict=True, description="Number of items per page")

    @model_validator(mode="after")
    def validate_pagination(self) -> "QueryRequest":
        if self.page is not None and self.page_size is None:
            raise ValueError("page_size is required when page is provided")
        if self.limit is not None and (self.page is not None or self.page_size is not None):
            raise ValueError("limit cannot be combined with page or page_size")
        if self.page_size is not None and self.page is None:
            self.page = 1
        return self


class PaginationMetadata(BaseModel):
    """
    Represents pagination metadata for a paginated query response.
    """
    page: int
    page_size: int
    total_items: int
    total_pages: int


class TableList(BaseModel):
    """
    Represents a list of table names in the database.
    """
    table_names: List[str]


class DBQueryResponse(BaseModel):
    query: str
    result: List[Dict[str, Any]]
    pagination: Optional[PaginationMetadata] = None

