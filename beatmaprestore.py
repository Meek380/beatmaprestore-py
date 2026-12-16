# Importing libraries
# pyrefly: ignore[missing-import]
import osu # imports the ossapi module
import os # imports the os module

# defining variables
og_dir = os.getcwd() # set variable 'og_dir' to the value of the current working directory
if os.path.isdir('osu! Restored Beatmaps') == False: #if ./osu!\ Restored\ Beatmaps/ doesn't exist:
    os.mkdir('osu! Restored Beatmaps') # make ./osu!\ Restored\ Beatmaps/
if os.path.isdir(os.environ['HOME']+'/.cache/beatmaprestore') == False: #if ~/.cache/beatmaprestore doesn't exist:
    os.mkdir(os.environ['HOME']+'/.cache/beatmaprestore') # make ~/.cache/beatmaprestore
    os.chdir(os.environ['HOME']+'/.cache/beatmaprestore') # go to ~/.cache/beatmaprestore 
    os.system('touch saved-beatmaps.info') # create the file 'saved-beatmaps.info'
    os.system('touch usr.info') # create the file 'usr.info'
f1 = open('usr.info', 'r+') # open usr.info with r/w permissions
data = f1.readlines() # set variable 'data' to the contents of usr.info
userinfo = [] # initializes variable 'userinfo'
if data == []: # if variable 'data' is empty (and therefore so is usr.info):
    uid_in = int(input('Enter osu! user id: ')) # ask the user to input their osu! user id, and set variable 'uid_in' to their input
    cid_in = int(input('Enter osu! OAuth client id: ')) # ask the user to input their osu! OAuth client id, and set variable 'cid_in' to their input
    csc_in = input('Enter osu! OAuth client secret: ') # ask the user to input their osu! OAuth client secret, and set variable 'csc_in' to their input
    f1.writelines([f'{uid_in}\n',f'{cid_in}\n',f'{csc_in}\n'])  # writes the values of 'uid_in', 'cid_in', and 'csc_in', on sequential lines, to usr.info
    usrdata = {'user_id': int(uid_in), 'client_id': int(cid_in), 'client_secret': csc_in} # creates dict 'usrdata' to set the previous variables to more universal names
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
f1 = open('saved-beatmaps.info', 'r+') # opens file 'saved-beatmaps.info' with r/w permissions
    