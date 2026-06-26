import random

hands = ["グー","チョキ","パー"]


print("じゃんけんゲームを開始します！")

while True:
    try:
        user_hand = int(input("あなたの手を入力してください。[0：グー,1：チョキ,2：パー]"))
        break
    except ValueError:
        print("数字を入力して下さい")
        continue
        

computer_hand = random.randint(0,2)

print("あなた："+hands[user_hand])
print("コンピューター："+hands[computer_hand])

if user_hand == 0 and computer_hand == 1:
    print("あなたの勝ちです！")
elif user_hand == 0 and computer_hand == 2:
    print("あなたの負けです")
elif user_hand == 1 and computer_hand == 0:    
    print("あなたの負けです")
elif user_hand == 1 and computer_hand == 2:
    print("あなたの勝ちです！")
elif user_hand == 2 and computer_hand == 0:
    print("あなたの勝ちです！")
elif user_hand == 2 and computer_hand == 1:
    print("あなたの負けです")
else:
    print("あいこです！！")    

