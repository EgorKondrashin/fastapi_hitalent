from pydantic import BaseModel
from pydantic.alias_generators import to_camel


class BaseAPI(  # type: ignore[call-arg]
    BaseModel,
    alias_generator=to_camel,
    populate_by_name=True,
):
    pass
