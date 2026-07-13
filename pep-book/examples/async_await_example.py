import asyncio


async def fetch(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"{name}:done"


async def main() -> None:
    results = await asyncio.gather(
        fetch("alpha", 0.02),
        fetch("beta", 0.01),
    )
    for item in results:
        print(item)


if __name__ == "__main__":
    asyncio.run(main())

