from contextlib import closing

import pytest

from forge.core.errors import StorageError
from forge.storage.database import MIGRATIONS, backup, connect, migrate, restore, schema_version


@pytest.fixture
def db(tmp_path):
    with closing(connect(tmp_path / "forge.db")) as connection:
        migrate(connection)
        yield connection


def test_migration_is_repeatable(db):
    migrate(db)
    assert schema_version(db) == len(MIGRATIONS)


def test_failed_migration_is_rolled_back(tmp_path):
    bad = (("CREATE TABLE a (x)", "NOT SQL"),)
    with closing(connect(tmp_path / "bad.db")) as connection:
        with pytest.raises(StorageError):
            migrate(connection, bad)
        assert schema_version(connection) == 0
        assert connection.execute("SELECT count(*) FROM sqlite_master").fetchone()[0] == 0


def test_rejects_newer_schema(db):
    db.execute("PRAGMA user_version = 99")
    with pytest.raises(StorageError):
        migrate(db)


def test_backup_and_restore_keep_data(db, tmp_path):
    db.execute("INSERT INTO projects VALUES ('1', 'Forge', '/p', 'active', 'now', 'now')")
    backup(db, tmp_path / "copy.db")
    restore(tmp_path / "copy.db", tmp_path / "restored.db")
    with closing(connect(tmp_path / "restored.db")) as restored:
        assert restored.execute("SELECT name FROM projects").fetchone() == ("Forge",)


def test_never_overwrites(db, tmp_path):
    target = tmp_path / "existing.db"
    target.write_text("keep me", encoding="utf-8")
    with pytest.raises(StorageError):
        backup(db, target)
    assert target.read_text(encoding="utf-8") == "keep me"


def test_restore_rejects_invalid_file(tmp_path):
    source = tmp_path / "junk.db"
    source.write_bytes(b"not a database" * 100)
    with pytest.raises(StorageError):
        restore(source, tmp_path / "out.db")
    assert not (tmp_path / "out.db").exists()
