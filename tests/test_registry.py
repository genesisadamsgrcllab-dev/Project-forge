import pytest

from forge.core.errors import ModuleError
from forge.core.registry import ModuleRegistry


class Fake:
    def __init__(self, name, events, requires=(), fail_start=False, fail_stop=False):
        self.name, self.events, self.requires = name, events, requires
        self.fail_start, self.fail_stop = fail_start, fail_stop

    def start(self):
        if self.fail_start:
            raise RuntimeError("boom")
        self.events.append(f"start {self.name}")

    def stop(self):
        self.events.append(f"stop {self.name}")
        if self.fail_stop:
            raise RuntimeError("boom")


def make(*modules):
    registry = ModuleRegistry()
    for module in modules:
        registry.register(module)
    return registry


def test_starts_dependencies_first_and_stops_in_reverse():
    events = []
    registry = make(Fake("b", events, ("a",)), Fake("a", events))
    registry.start()
    registry.stop()
    assert events == ["start a", "start b", "stop b", "stop a"]


def test_failed_start_rolls_back():
    events = []
    registry = make(Fake("a", events), Fake("b", events, ("a",), fail_start=True))
    with pytest.raises(ModuleError):
        registry.start()
    assert events == ["start a", "stop a"]


def test_failed_stop_does_not_block_others():
    events = []
    registry = make(Fake("a", events), Fake("b", events, fail_stop=True))
    registry.start()
    registry.stop()
    assert events[-2:] == ["stop b", "stop a"]


@pytest.mark.parametrize("requires", [("missing",), ("a",)])
def test_rejects_missing_dependency_and_cycle(requires):
    with pytest.raises(ModuleError):
        make(Fake("a", [], requires)).start()


def test_rejects_duplicate():
    with pytest.raises(ModuleError):
        make(Fake("a", []), Fake("a", []))
