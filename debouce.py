import threading as Thread
import time

def debouce(time:float):
    def decorator(fn):
        lock = Thread.Lock()
        timer = None
        last_args = None
        last_kwargs = None
        def wrapper(*args, **kwargs):
            nonlocal timer, last_args, last_kwargs
            with lock:
                last_args, last_kwargs = args, kwargs
                def call():
                    nonlocal last_args, last_kwargs, timer
                    fn(*last_args,**last_kwargs)
                    timer = None
                if timer == None:
                    timer = Thread.Timer(time, call)
                    timer.daemon = True
                    timer.start()
        return wrapper
    return decorator


@debouce(3)
def fprint(i):
        print(i)
        time.sleep(0.3)

for i in "Hello world":
    fprint(i)
time.sleep(6)
