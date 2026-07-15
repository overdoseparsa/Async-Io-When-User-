
import asyncio
import httpx
import time

sites_irani = [
    "https://aparat.com",
    "https://digikala.com",
    "https://cafebazaar.ir",
    "https://varzesh3.com",
    "https://divar.ir",
    "https://torob.com",
    "https://filimo.com",
    "https://zoomit.ir"
]

async def send_request(url):
    print(f"started at {time.strftime('%X')} >>> {url}")
    async with httpx.AsyncClient() as client:

        response = await client.get(url)
        print(
            f"""
                <<< {url} 'status_code': {response.status_code}
                {response.text[:100]}
                finished at {time.strftime('%X')}

                {'---'*25}
                """

        )

# async def main():
#     start_time = time.time()
#     for index, url in enumerate(sites_irani):
#         print(f"request {index + 1}/{len(sites_irani)} >>> {url}")
#         await send_request(url)

#     end_time = time.time()
#     print(f"total time: {end_time - start_time} seconds")



async def main():
    start_time = time.time()
    await asyncio.gather(*[send_request(url) for url in sites_irani])
    end_time = time.time()
    print(f"total time: {end_time - start_time} seconds")

if __name__ == "__main__":
    asyncio.run(main())
