# Importing libraries
# pyrefly: ignore[missing-import]
import osu
import os

# defining variables
os.system('touch .bmr.info')
f1 = open('.bmr.info', 'r+')
data = f1.readlines()
userinfo = []
if data == []:
    uid_in = int(input('Enter osu! user id: '))
    cid_in = int(input('Enter osu! OAuth client id: '))
    csc_in = input('Enter osu! OAuth client secret: ')
    f1 = open('.bmr.info', 'w')
    f1.writelines([f'{uid_in}\n',f'{cid_in}\n',f'{csc_in}\n'])
    usrdata = {'user_id': int(uid_in), 'client_id': int(cid_in), 'client_secret': csc_in}
else:
    for line in data:
        userinfo.append(line)
    #print(userinfo) #For debug purposes; will leak your info on camera lmao
    usrdata= {'user_id': userinfo[0], 'client_id': userinfo[1], 'client_secret': userinfo[2]}
f1.close
bm_lim = int(input('Number of beatmaps to search: '))
redirect_url = "http://127.0.0.1:8080"

# Getting client authorization
client = osu.Client.from_credentials(usrdata['client_id'], usrdata['client_secret'], redirect_url, osu.Scope.identify(), lazily_authenticate = True)
score = client.get_user_scores(usrdata['user_id'], osu.UserScoreType.BEST, include_fails=True,limit=bm_lim)

# Getting info from osu!API
bm_added = []
bm_save = []

index = 0
for items in score:
    bmstore = {'bm_id': str(score[index].beatmap_id), 'bm_title': score[index].beatmapset.title}
    if not any(item for item in bm_added if item == bmstore['bm_title']):
        url = f"https://mirror.nekoha.moe/b/{bmstore['bm_id']}"
        print(bmstore['bm_title'])
        os.system(f"curl -OJ {url}")
        bm_added.append(bmstore['bm_title'])
        bm = {'id': bmstore['bm_id'], 'title': bmstore['bm_title']}
        bm_save.append(f'{bm}\n')
        index = index + 1