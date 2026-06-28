from uuid import UUID

from doc2json.db.tables.transactions import TransactionBase


class TransactionCreate(TransactionBase):
    ...


class TransactionRead(TransactionBase):
    id: UUID


class TransactionPatch(TransactionBase):
    ...
