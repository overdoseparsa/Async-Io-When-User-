import asyncio
from asyncio.tasks import eager_task_factory
import time
from tracemalloc import start

async def say_after(delay, what):
    print('starting ', what)
    await asyncio.sleep(delay) # io
    print(what , 'delay', delay)



async def start_sending_email(email):
    print('starting sending email', email)
    await asyncio.sleep(7)
    print('email sent' , email)

#     await say_after(1, 'hello')
#     await say_after(2, 'world')

#     print(f"finished at {time.strftime('%X')}")

# async def main():
#     task_1 = asyncio.create_task(say_after(4, 'A')) # A task is created to run the say_after coroutine with a delay of 1 second and the string 'A'
#     task_2 = asyncio.create_task(say_after(2, 'B')) # Another task is created to run the say_after coroutine with a delay of 2 seconds and the string 'B'
#     task_3 = asyncio.create_task(start_sending_email('hello@example.com'))
#     print(f"started at {time.strftime('%X')}")
#     await task_1
#     await task_2
#     await task_3
#     print(f"finished at {time.strftime('%X')}")


async def main():
    async with asyncio.TaskGroup() as tg :
        task_1 = tg.create_task(say_after(4, 'A'))
        task_2 = tg.create_task(say_after(2, 'B'))
        task_3 = tg.create_task(start_sending_email('hello@example.com'))

        print(f"started at {time.strftime('%X')}")


    print(f"finished at {time.strftime('%X')}")



if __name__ == '__main__':
    asyncio.run(main())
