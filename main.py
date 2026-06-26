
import game
hands = ["グー","チョキ","パー"]

print("じゃんけんゲームを開始します！")
user_hand = game.get_user_hand()
computer_hand = game.get_computer_hand()

print(f"あなた：{hands[user_hand]}")
print(f"コンピューター：{hands[computer_hand]}")
print (game.judge(user_hand,computer_hand))


