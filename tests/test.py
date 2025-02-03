import asyncio

from cropsflow.core import CropsFlow

from cropsflow_dom import DOMModule


async def start():
    app = await CropsFlow.start(DOMModule)

if __name__ == '__main__':
    asyncio.run(start())
