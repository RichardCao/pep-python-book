import asyncio


async def ticker(limit: int):
    try:
        for i in range(limit):
            await asyncio.sleep(0)
            yield i
    finally:
        print("closed")


async def main() -> None:
    odds = [item async for item in ticker(5) if item % 2]
    print("odds", odds)

    agen = ticker(3)
    print("first", await agen.__anext__())
    await agen.aclose()


if __name__ == "__main__":
    asyncio.run(main())

