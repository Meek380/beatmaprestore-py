# beatmaprestore-py

### <ins>This is only tested on MacOS. No clue if it'll work on Linux or not.</ins>

This would've had a GUI built from Tkinter, but apparently my version of MacOS (15.8.3) is too low to run Tkinter. Because of that, this will stay in the CLI for a while (likely forever).

## Dependencies! Yippee!

**<ins>Python</ins>**, obviously. If you don't have python and are trying to use this, well...you might be stupid. I don't mean to be rude (well, mostly), but this repo is literally called **beatmaprestore-<ins>py</ins>**.

If you SOMEHOW don't have Python, you can get it [here](https://www.python.org/downloads/)

The main dependency is **<ins>ossapi</ins>**.
Enter the following command into terminal to install it:
```
pip3 install ossapi
```
If you're on MacOS, you'll want to get the rename utility from MacPorts. To do this, enter the following command into the terminal:
```
sudo port install rename
```
If you don't have MacPorts, see the install instructions on the [MacPorts Website](https://www.macports.org/install.php)

## What's this OAuth thing?

OAuth is the API security thing that osu! uses. 

Also, I was going to make it store previously requested data so it doesn't have to call the osu!api so much, but it seems like that's beyond my current skill level. Maybe someday it'll happen, but not today. :(

## Obligatory license information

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