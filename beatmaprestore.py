'''
This program intents to assist users in identifying and redownloading previously played osu! beatmaps.
Copyright (C) 2026  Meek380

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
'''

# Importing libraries
# pyrefly: ignore[missing-import]
import osu # imports the ossapi module
import os # imports the os module

# defining variables
og_dir = os.getcwd() # set variable 'og_dir' to the value of the current working directory
if os.path.isdir('Restored Beatmaps') == False: #if ./Restored\ Beatmaps/ doesn't exist:
    os.mkdir('Restored Beatmaps') # make ./Restored\ Beatmaps/
    print('beatmaprestore-py Copyright (C) 2026 Meek380\nThis program comes with ABSOLUTELY NO WARRANTY\nThis is free software, and you are welcome to redistribute it\nunder certain conditions.\nSee https://www.gnu.org/licenses/gpl-3.0.html\nor read the license file for more details.')
if os.path.isdir(os.environ['HOME']+'/.local/share/beatmaprestore') == False: #if ~/.local/share/beatmaprestore doesn't exist:
    os.mkdir(os.environ['HOME']+'/.local/share/beatmaprestore') # make ~/.local/share/beatmaprestore
os.chdir(os.environ['HOME']+'/.local/share/beatmaprestore') # go to ~/.cache/beatmaprestore 
os.system('touch usr.info') # create the file 'usr.info'
f1 = open('usr.info', 'r+') # open usr.info with r/w permissions
data = f1.readlines() # set variable 'data' to the contents of usr.info
userinfo = [] # initializes variable 'userinfo'
if data == []: # if variable 'data' is empty (and therefore so is usr.info):
    uid_in = int(input('Enter your osu! user id: ')) # sets variable 'uid_in' to the integer equivalent of the user's input (which should be their osu! user id)
    f1.writelines([f'{uid_in}\n',f'77204\n',f'ztBAOAFsdYUXX7g7ywAMEkbrJCNSjOefs53AxwiI\n'])  # writes the values of 'uid_in', 'cid_in', and 'csc_in', on sequential lines, to usr.info
    usrdata = {'user_id': int(uid_in), 'client_id': 77204, 'client_secret': 'ztBAOAFsdYUXX7g7ywAMEkbrJCNSjOefs53AxwiI'} # creates dict 'usrdata' to set the previous variables to more universal names
else: # if 'data' is NOT empty (and therefore usr.info already has contents in it):
    for line in data: # for the amount of lines in the file usr.info
        userinfo.append(line) # add the contents of each line in usr.info to list 'userinfo' (no way! really?)
    #print(userinfo) # for debug purposes; will leak your info on camera lmao <----- Hey! Remove this in the final build!
    usrdata= {'user_id': userinfo[0],   'client_id': userinfo[1], 'client_secret': userinfo[2]} # creates dict 'usrdata' to set the contents of userinfo to variables
f1.close # closes the file 'usr.info'
bm_lim = int(input('Number of beatmaps to search: ')) # asks user to input the number of beatmaps they want to search and sets variable 'bm_lim' to their input
redirect_url = "http://127.0.0.1:8080" # sets variable 'redirect_url' to the redirect url used for the OAuth stuff (don't worry, you won't have to open any browsers for this) <-- might be redundant

# Getting client authorization
client = osu.Client.from_credentials(usrdata['client_id'], usrdata['client_secret'], redirect_url, osu.Scope.identify(), lazily_authenticate = True) # creates a client for the osu!api
score = client.get_user_scores(usrdata['user_id'], osu.UserScoreType.BEST, include_fails=True,limit=bm_lim) # gets the previously specified number of user scores from the osu!api, sorted by best

# Getting info from osu!API
bm_added = [] # initializes list 'bm_added'
bm_save = [] # initializes list 'bm_save'

index = 0 # sets variable 'index' to 0 (zero)
os.chdir(og_dir+'/Restored Beatmaps') # go to ./Restored\ Beatmaps/
for items in score: # loop for the amount of user scores requested from the osu!api <----- Couldn't this be changed to 'for i in range(bm_lim)'? <----- I think so, but it works as it is
    bmstore = {'bm_id': str(score[index].beatmap_id), 'bm_title': score[index].beatmapset.title} # creates dict 'bm_store' to set the beatmap id and title to variables
    if not any(item for item in bm_added if item == bmstore['bm_title']): # if the current beatmaps title is not in bm_added (prevents useless repition):
        url = f"https://mirror.nekoha.moe/b/{bmstore['bm_id']}" # set variable 'url' to the url which the beatmap will be downloaded from
        print(bmstore['bm_title']) # prints the title of beatmap to console
        os.system(f"curl -OJ {url}") # downloads the beatmap from the previously defined url
        bm_added.append(bmstore['bm_title']) # adds the beatmap's title to the list 'bm_added'
        bm = {'id': bmstore['bm_id'], 'title': bmstore['bm_title']} # creates dict 'bm' (running out of names here) to define 'bm_id' and 'bm_title' as 'id' and 'title'
        bm_save.append(f'{bm}\n') # adds value of dict 'bm' to list 'bm_save'
        index = index + 1 # increments index by 1 (one)
os.system("rename.pl -f -a '.osz' ./*") #