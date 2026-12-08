#importing modules
from pathlib import Path

#creating a new CSV file to write in
newfile = open("sts2_data.csv", "w", encoding="utf-8")
#creating a header row to delineate columns
newfile.write("run_id,build,character,ascension,act_1,gamemode,killed_by,run_time,was_abandoned,win,avg_turns,floors,max_hp_final\n")
newfile.close()

#defining the history folder as a directory
base_path = Path.home() / "AppData" / "Roaming" / "SlayTheSpire2" / "steam"
steam_id_folder = next(base_path.iterdir())
filepath = steam_id_folder / "profile1" / "saves" / "history"
directory_path = Path(filepath)

#defining functions for finding data
def find_run_id(src):
    src.seek(0)
    for line in src.readlines():
        if "start_time" in line:
            start = line.index(':')
            end = line.index(',')
            return line[start+2:end]
def find_build(src):
    src.seek(0)
    for line in src.readlines():
        if "build_id" in line:
            start = line.index(':')
            end = line.index(',')
            return line[start+3:end-1]
def find_character(src):
    src.seek(0)
    for line in src.readlines():
        if "character" in line:
            start = line.index('.')
            end = line.index(',')
            return line[start+1:end-1]
def find_ascension(src):
    src.seek(0)
    for line in src.readlines():
        if "ascension" in line:
            start = line.index(':')
            end = line.index(',')
            return line[start+2:end]
def find_act_1(src):
    src.seek(0)
    for line in src.readlines():
        if "ACT." in line:
            start = line.index('.')
            end = line.index(',')
            return line[start+1:end-1]
def find_gamemode(src):
    src.seek(0)
    for line in src.readlines():
        if "game_mode" in line:
            start = line.index(':')
            end = line.index(',')
            return line[start+3:end-1]
def find_killed_by(src):
    src.seek(0)
    for line in src.readlines():
        if "killed_by_encounter" in line:
            start = line.index('.')
            end = line.index(',')
            return line[start+1:end-1]
def find_run_time(src):
    src.seek(0)
    for line in src.readlines():
        if "run_time" in line:
            start = line.index(':')
            end = line.index(',')
            return int(line[start+2:end]) / 100
def find_was_abandoned(src):
    src.seek(0)
    for line in src.readlines():
        if "was_abandoned" in line:
            start = line.index(':')
            end = line.index(',')
            return line[start+2:end]
def find_win(src):
    src.seek(0)
    for line in src.readlines():
        if "win" in line:
            start = line.index(':')
            end = line.index('\n')
            return line[start+2:end]
def find_avg_turns(src):
    src.seek(0)
    turns = 0
    combats = 0
    for line in src.readlines():
        if "turns_taken" in line:
            start = line.index(':')
            end = line.index('\n')
            if int(line[start+2:end]) != 0:
                turns += int(line[start+2:end])
                combats += 1
    if combats != 0:
        avg_turns = turns / combats
        return avg_turns
def find_floors(src):
    src.seek(0)
    floors = 0
    for line in src.readlines():
        if "map_point_type" in line:
            floors += 1
    return floors
def find_max_hp_final(src):
    src.seek(0)
    max_hp = 0
    for line in src.readlines():
        if '"max_hp":' in line:
            start = line.index(':')
            end = line.index(',')
            max_hp = int(line[start+2:end])
    return max_hp
def find_relics(src):
    src.seek(0)
    relics = 0
    for line in src.readlines():
        if '"id": "relic' in line:
            relics += 1

#seting up file to read from and write to

for file_path in directory_path.iterdir():
    if file_path.is_file():
        if file_path.name[-3:] == "run":
            with open(file_path, 'r') as src, open('sts2_data.csv', 'a', encoding="utf-8") as dst:
                dst.write(
                    str(find_run_id(src)) + ',' +
                    str(find_build(src)) + ',' +
                    str(find_character(src)) + ',' +
                    str(find_ascension(src)) + ',' +
                    str(find_act_1(src)) + ',' +
                    str(find_gamemode(src)) + ',' +
                    str(find_killed_by(src)) + ',' +
                    str(find_run_time(src)) + ',' +
                    str(find_was_abandoned(src)) + ',' +
                    str(find_win(src)) + ',' +
                    str(find_avg_turns(src)) + ',' +
                    str(find_floors(src)) + ',' +
                    str(find_max_hp_final(src)) + ',' +
                    str(find_relics(src)) + '\n'
                    )
