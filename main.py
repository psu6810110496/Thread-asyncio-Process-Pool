import time
import asyncio
import threading
from concurrent.futures import ProcessPoolExecutor

# -----------------------------------------
# ฟังก์ชันจำลองการทำงาน
# -----------------------------------------
def simulate_download(task_id):
    print(f"Task {task_id}: เริ่มดาวน์โหลด...")
    time.sleep(1)
    return f"Task {task_id}: เสร็จสิ้น"

async def async_simulate_download(task_id):
    print(f"Async Task {task_id}: เริ่มดาวน์โหลด...")
    await asyncio.sleep(1)
    return f"Async Task {task_id}: เสร็จสิ้น"

# -----------------------------------------
# 1. Threading
# -----------------------------------------
def run_with_threads():
    print("\n--- เริ่มต้นทำงานด้วย Threading ---")
    threads = []
    for i in range(1, 6):
        t = threading.Thread(target=simulate_download, args=(i,))
        threads.append(t)
        t.start()
    
    for t in threads:
        t.join()

# -----------------------------------------
# 2. Asyncio
# -----------------------------------------
async def run_with_asyncio():
    print("\n--- เริ่มต้นทำงานด้วย Asyncio ---")
    tasks = [async_simulate_download(i) for i in range(1, 6)]
    results = await asyncio.gather(*tasks)
    for res in results:
        print(res)

# -----------------------------------------
# 3. Process Pool
# -----------------------------------------
def run_with_process_pool():
    print("\n--- เริ่มต้นทำงานด้วย Process Pool ---")
    with ProcessPoolExecutor(max_workers=5) as executor:
        results = executor.map(simulate_download, range(1, 6))
        for res in results:
            print(res)

# -----------------------------------------
# Main Execution
# -----------------------------------------
if __name__ == "__main__":
    start_time = time.time()
    
    run_with_threads()
    
    asyncio.run(run_with_asyncio()) 
    
    run_with_process_pool()
    
    print(f"\nเวลาทำงานรวมทั้งหมด: {time.time() - start_time:.2f} วินาที")