import importlib
import importlib.abc
import importlib.util
import sys


class MemoryLoader(importlib.abc.Loader):
    def create_module(self, spec):
        return None

    def exec_module(self, module) -> None:
        module.VALUE = "from spec"


class MemoryFinder(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path, target=None):
        if fullname != "pep451_virtual":
            return None
        loader = MemoryLoader()
        return importlib.util.spec_from_loader(fullname, loader, origin="memory")


def main() -> None:
    json_spec = importlib.util.find_spec("json")
    print(json_spec.name)
    print(json_spec.has_location)

    finder = MemoryFinder()
    sys.meta_path.insert(0, finder)
    try:
        module = importlib.import_module("pep451_virtual")
        print(module.__spec__.name)
        print(module.__spec__.origin)
        print(module.VALUE)
    finally:
        sys.meta_path.remove(finder)
        sys.modules.pop("pep451_virtual", None)


if __name__ == "__main__":
    main()

