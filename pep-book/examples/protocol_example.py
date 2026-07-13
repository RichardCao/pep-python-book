from typing import Protocol, runtime_checkable


class SupportsClose(Protocol):
    def close(self) -> None:
        ...


@runtime_checkable
class RuntimeCloseable(Protocol):
    def close(self) -> None:
        ...


class Connection:
    def close(self) -> None:
        print("connection closed")


class Cache:
    def close(self) -> None:
        print("cache closed")


def shutdown(resource: SupportsClose) -> None:
    resource.close()


def main() -> None:
    for resource in [Connection(), Cache()]:
        shutdown(resource)
        print(isinstance(resource, RuntimeCloseable))


if __name__ == "__main__":
    main()

