from abc import ABC, abstractmethod

from fastapi import HTTPException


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