from types import ModuleType

class TestPerson:
    def test_person_class_exsists(self) -> None:
        from importlib import import_module

        sut_path : str = 'mini_clean.domain.entities.person'

        sut: ModuleType = import_module(sut_path)

        assert hasattr(sut, 'Person')

