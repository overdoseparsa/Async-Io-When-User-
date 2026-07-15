import asyncio




async def nested():
    print('call nested')
    return 42

async def io_process():
    print('call io_process')
    await asyncio.sleep(3)
    print('done io_process')

async def write_to_file():
    print('call write_to_file')
    await asyncio.sleep(1)
    print('done write_to_file ')



async def http_request():
    print('call http_request')
    await asyncio.sleep(2)
    print('done http_request')



async def get_socket():
    print('call get_socket')
    await asyncio.sleep(1)
    print('done get_socket')


async def file_input():
    print('call file_input')
    await asyncio.sleep(1)
    raise Exception('Test Error ')
    print('done file_input')


async def main():
    # Schedule nested() to run soon concurrently
    # with "main()".

    print('start gather')
    await asyncio.gather(
        http_request(),
        get_socket(),
        file_input(),
    )
    print('finish gather')


    print('start task group')
    async with asyncio.TaskGroup() as tg:
        task = tg.create_task(nested())
        task2 = tg.create_task(io_process())
        task3 = tg.create_task(write_to_file())
    print('finish task group')



if __name__ == "__main__":
    asyncio.run(main())
