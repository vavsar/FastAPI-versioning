from fastapi import APIRouter, FastAPI, Header
from fastapi.params import Depends

from helpers import NotesStrategyFactory, BaseNotesStrategy

app = FastAPI()

router = APIRouter(prefix="/notes", tags=["Notes"])


def get_api_strategy(api_version: str = Header(None, alias='X-API-Version')):
    return NotesStrategyFactory.get_strategy(api_version)


@router.get("/")
async def get_notes(strategy: BaseNotesStrategy = Depends(get_api_strategy)):
    return strategy.get_notes()


@router.get("/count")
async def get_count(strategy: BaseNotesStrategy = Depends(get_api_strategy)):
    return strategy.get_count()


@router.get("/{note_id}")
async def get_note(note_id: int, strategy: BaseNotesStrategy = Depends(get_api_strategy)):
    return strategy.get_note(note_id)

app.include_router(router, prefix="/api")
