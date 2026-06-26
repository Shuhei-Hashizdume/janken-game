import random
def get_user_hand():
    while True:
        try: 
            user_hand = int(input("あなたの手を入力してください。[0：グー,1：チョキ,2：パー]"))
        except ValueError:
            print("数字を入力してください！")
            continue
        if not 0<= user_hand <=2:
            print("0~2の数字を入力してくだい!")
            continue
        break 
    return user_hand   

def get_computer_hand():
    return random.randint(0,2)

def judge(user_hand,computer_hand):
    if user_hand == computer_hand:
        return "あいこです！！"
    elif (
        (user_hand == 0 and computer_hand == 1) 
        or (user_hand == 1 and computer_hand == 2 )
        or (user_hand == 2 and computer_hand == 0 )):
        return "あなたの勝ちです！"
    else:
        return "あなたの負けです！"   



