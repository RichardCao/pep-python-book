import asyncio
from contextvars import ContextVar


request_id = ContextVar("request_id")


async def worker(name: str) -> None:
    token = request_id.set(name)
    try:
        await asyncio.sleep(0)
        print(name, request_id.get())
    finally:
        request_id.reset(token)


async def main() -> None:
    await asyncio.gather(
        worker("req-a"),
        worker("req-b"),
    )

    try:
        request_id.get()
    except LookupError:
        print("cleared")


if __name__ == "__main__":
    asyncio.run(main())

