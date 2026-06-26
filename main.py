import random

hands = ["グー","チョキ","パー"]


print("じゃんけんゲームを開始します！")

while True:
    try:
        user_hand = int(input("あなたの手を入力してください。[0：グー,1：チョキ,2：パー]"))
    except ValueError:
        print("数字を入力して下さい")
        continue
    if user_hand < 0 or 2 < user_hand:
        print("0~2の数字を入力してくだい!")
        continue
    break    
computer_hand = random.randint(0,2)

print(f"あなた：{hands[user_hand]}")
print(f"コンピューター：{hands[computer_hand]}")

if user_hand == computer_hand:
    print("あいこです！！")
elif user_hand == 0 and computer_hand == 1:
    print("あなたの勝ちです！")
elif user_hand == 1 and computer_hand == 2:    
    print("あなたの勝ちです！")
elif user_hand == 2 and computer_hand == 0:
    print("あなたの勝ちです！")
else:
    print("あなたの負けです！")    

