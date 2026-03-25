import pandas as pd

def outputs(username,password, logged_in,auto_p,auto_u):
    print("\n DataFrame of user data: ")
    info = pd.DataFrame(
        {'user': [username],
         'password': [password],
         'logged_in?': [logged_in]
         }
    )

    res = info.copy()
    res.index = ["user_1_info"]
    print(res)

outputs("a",1,True,False,False)