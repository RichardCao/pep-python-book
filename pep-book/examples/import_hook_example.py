import importlib
import importlib.abc
import importlib.util
import sys


MODULE_NAME = "pep302_virtual"


class MemoryLoader(importlib.abc.Loader):
    def create_module(self, spec):
        return None

    def exec_module(self, module) -> None:
        module.NAME = "PEP 302"
        module.ORIGIN = "memory"


class MemoryFinder(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path, target=None):
        if fullname != MODULE_NAME:
            return None
        print("find", fullname)
        return importlib.util.spec_from_loader(fullname, MemoryLoader())


def main() -> None:
    finder = MemoryFinder()
    sys.meta_path.insert(0, finder)
    try:
        module = importlib.import_module(MODULE_NAME)
        print(f"{module.NAME}:{module.ORIGIN}")
        print("cached", importlib.import_module(MODULE_NAME) is module)
    finally:
        sys.meta_path.remove(finder)
        sys.modules.pop(MODULE_NAME, None)


if __name__ == "__main__":
    main()

