# Python is hybrid
python มีการผสมระหว่าง compiler และ interpreter โดยมีส่วนประสำคัญคือ intermediate language

ใน python ส่วนของ compiler จะทำหน้าที่แปลงชุดคำสั่ง high level language ไปเป็น intermediate language หลังจากนั้นจะทำการแปลง intermediate language ไปเป็น machine language ด้วย interpreter

โดยใน python จะมีการแปลงดังนี้

    [main.py] ---> (compiler) ---> [python bytecode] ---> (interpreter) ---> [machine]

โดยในส่วนของ python bytecode จะถูกสร้างขึ้นในรูปแบบไฟล์นามสกุล `.pyc` แต่เราไม่สามารถมองเห็นได้

โดยสาเหตุที่มีการออกแบบมาแบบนี้เพราะเราต้องการให้ python เป็นอิสระจากระบบปฏิบัติการและสามารถพกพาได้
สิ่งนี้เรียกว่า `platform independent`