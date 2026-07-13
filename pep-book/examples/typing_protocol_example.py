from typing import Protocol


class SupportsClose(Protocol):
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
    shutdown(Connection())
    shutdown(Cache())


if __name__ == "__main__":
    main()

