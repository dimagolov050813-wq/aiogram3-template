from aiogram import Router

from .start import router as start_router
from .help import router as help_router
from .rzaka import router as rzaka_router
from .domachki import router as domachki_router
from .photo import router as photo_router


router = Router()


router.include_router(start_router)
router.include_router(help_router)
router.include_router(rzaka_router)
router.include_router(domachki_router)
router.include_router(photo_router)