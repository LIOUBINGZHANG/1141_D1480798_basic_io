email = input("請輸入您的電子郵件信箱：")
parts = email.split("@") #使用Split函數將字串切割成兩部分

user_id = parts[0] 
domain = parts[1]  

id,host = email.split("@") #也可以直接這樣寫 
#在python中=左邊可以放多個變數
