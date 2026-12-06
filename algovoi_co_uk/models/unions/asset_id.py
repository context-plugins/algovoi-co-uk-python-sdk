from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

AssetId: TypeAlias = Annotated[str | int | Unknown, Field(union_mode="left_to_right")]

AssetIdDict: TypeAlias = str | int
