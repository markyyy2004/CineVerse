"""Custom exception definitions for the CineVerse Data Loader module."""


class DataLoaderError(Exception):
    """Base exception class for all data loader related failures."""

    pass


class DatasetNotFoundError(DataLoaderError, FileNotFoundError):
    """Raised when a requested dataset JSON file does not exist."""

    pass


class ValidationError(DataLoaderError):
    """Raised when dataset records fail schema, type, or constraint validation."""

    pass


class DuplicateIDError(ValidationError):
    """Raised when duplicate primary key IDs are detected within a dataset."""

    pass


class InvalidReferenceError(ValidationError):
    """Raised when foreign key references point to non-existent target entities."""

    pass


class CorruptedFileError(DataLoaderError):
    """Raised when a dataset file is invalid JSON or cannot be parsed."""

    pass
