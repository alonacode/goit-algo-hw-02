from queue import Queue
import time
import random

queue = Queue()


def generate_request(req_id):
    """Генерує нову заявку та додає її до черги"""
    request = f"Заявка №{req_id}"
    queue.put(request)
    print(f"✅ Створено {request}")

def process_request():
    """Обробляє заявку, якщо черга не порожня"""
    if not queue.empty():
        request = queue.get()
        print(f"⚙️ Обробляється {request}")
        time.sleep(1)
        print(f"✔️ {request} оброблено")
    else:
        print("⚠️ Черга порожня, немає заявок для обробки.")


def main():
    print("Система обробки заявок запущена (Ctrl+C для виходу)")
    try:
        req_id = 1
        while True:
            if random.choice([True, False]):
                generate_request(req_id)
                req_id += 1
            process_request()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n⏹ Програму зупинено користувачем.")


if __name__ == "__main__":
    main()
