# Compiler vs Interpreter

### Translation Methods
วิธีการแปลจาก high level เป็น low level มี 2 วิธีการหลัก ๆ
- Compiler
- Interpreter

#### Compiler
มีการแปลแค่ครั้งเดียว โดยจะแปลจากภาษาที่คนเข้าใจไปเป็นภาษาที่เครื่องเข้าใจ และเมื่อต้องการเรียกใช้งาน สามารถเรียกใช้งานคำสั่งที่ถูกแปลไปแล้วได้ทันทีโดยไม่ต้องทำการแปลใหม่

- **One time transaletion** แปลเพียงครั้งเดียว
- **File in Machine Code** ไฟล์สำหรับใช้งานจะอยู่ในรูปแบบ machine code
- **Execute after translation** สามารถเรียกใช้งานได้หลังจากการแปลเสร็จสมบูรณ์
- **Independent Execution** ไฟล์ที่แปลเป็น machine code แล้วสามารถเรียกใช้งานได้โดยไม่จำเป็นต้องมี compiler
- **If error, no compilation** หากมีข้อผิดพลาด จะไม่มีการแปลเกิดขึ้น

#### Interpreter
มีการแปลใหม่ทีละบรรทัดทุกครั้งที่ต้องการให้คำสั่งทำงาน

- **'N' Time translation** แปลทุกครั้งที่ต้องการเรียกใช้งาน
- **File still in source code** ไฟล์สำหรับใช้งานจะยังคงเป็นไฟล์ source code
- **Execute while translation** เรียกใช้งานคำสีางระหว่างการแปล
- **Execution on Runtime Env.** จะต้องมีสภาพแวดล้อมที่เหมาะสมกับการเรียกใช้งาน (เช่น จะต้องมี python compiler อยู่ตลอด)
- **Partial Execution till error** ทำงานจนกว่าจะเจอคำสั่งที่เกิดข้อผิดพลาด