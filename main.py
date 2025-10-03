from abc import ABC, abstractmethod

from fastapi import APIRouter, HTTPException, FastAPI, Header
from fastapi.params import Depends

app = FastAPI()

router = APIRouter(prefix="/notes", tags=["Notes"])


class BaseNotesStrategy(ABC):

    @staticmethod
    def validate_note_id(note_id: int):
        if note_id < 1:
            raise HTTPException(status_code=400, detail="Invalid note ID")

    @abstractmethod
    def get_notes(self):
        pass

    @abstractmethod
    def get_note(self, note_id):
        pass

    @abstractmethod
    def get_count(self):
        pass


class V1NotesStrategy(BaseNotesStrategy):
    def get_notes(self):
        return "Notes in v1: Note 1, Note 2"

    def get_note(self, note_id):
        self.validate_note_id(note_id)
        return f"Note {note_id} in v1"

    def get_count(self):
        raise HTTPException(status_code=400, detail="Invalid or missing API version")


class V2NotesStrategy(BaseNotesStrategy):
    def get_notes(self):
        return "Notes in v2: Note 1 (draft), Note 2 (published)"

    def get_note(self, note_id):
        self.validate_note_id(note_id)
        return f"Note {note_id} in v2 with status: draft"

    def get_count(self):
        return "Total notes in v2: 2"


class NotesStrategyFactory:
    _strategies = {
        "v1": V1NotesStrategy,
        "v2": V2NotesStrategy,
    }

    @classmethod
    def get_strategy(cls, api_version: str) -> BaseNotesStrategy:
        if api_version not in cls._strategies:
            raise HTTPException(status_code=400, detail="Invalid or missing API version")
        return cls._strategies[api_version]()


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
