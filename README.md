# Concurrency in Python Experiment

โปรเจกต์ขนาดเล็กนี้สร้างขึ้นเพื่อทดลองและทำความเข้าใจการทำงานของ `Threading`, `Asyncio` และ `Process Pool` ในภาษา Python

## รายละเอียดโปรแกรม
โปรแกรมจำลองการทำงานที่ต้องใช้เวลารอ (เช่น การดาวน์โหลดไฟล์ หรือ I/O bound) โดยกำหนดให้แต่ละงานใช้เวลา 1 วินาที จำนวน 5 งาน และใช้ 3 เทคนิคในการจัดการให้งานทำงานพร้อมกัน:

1. **Threading:** เหมาะกับงานจำพวก I/O Bound ทำให้หลายๆ thread สลับกันทำงานได้โดยไม่ต้องรอให้งานใดงานหนึ่งเสร็จก่อน
2. **Asyncio:** ใช้ Event Loop ในการจัดการงานที่เป็น I/O Bound แบบ single-thread แต่ทำงานแบบ non-blocking
3. **Process Pool (`ProcessPoolExecutor`):** เหมาะกับงาน CPU Bound โดยการแตก process ใหม่เพื่อหลบเลี่ยง GIL (Global Interpreter Lock) ของ Python

## วิธีการรันโปรแกรม
รันคำสั่งด้านล่างใน Terminal:
```bash
python main.py