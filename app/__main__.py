import uvicorn

from app.utils.app_factory import AppFactory
from app.utils.config import get_app_settings

app = AppFactory.make(app_settings=get_app_settings())


if __name__ == '__main__':
    uvicorn.run('app.__main__:app', host='localhost', port=80, reload=True)
