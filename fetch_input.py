# Go to any day in AOC and click the link that shows the input for that day
# Follow the instructions here https://github.com/wimglenn/advent-of-code-wim/issues/1
# and locate the cookie part of the header that start with "session=..."
# copy that into a .txt file called token.txt (don't include ; if the ... part ends with it)
# placed in the same folder as this file, then just run this file after with inputs: year day,
# e.g.: 2026 1
# This will create a subfolder AOC-2026/'Day 1' and add a file called input.txt to this folder
# as well as a template file called day1.py

def fetch_function(year, day):
    year_folder = f"AOC-{year}"
    if not os.path.isdir(year_folder):
        os.mkdir(year_folder)
    day_folder_name = f"{year_folder}/Day {day}"
    if not os.path.isdir(day_folder_name):
        os.mkdir(day_folder_name)
    directory_items = os.listdir(day_folder_name)
    day_file = f'Day{day}.py'
    if day_file not in directory_items:
        shutil.copyfile('day_template.py', os.path.join(day_folder_name, day_file))
    
    try:
        with open(os.path.join(day_folder_name, 'input.txt')) as f:
            if len(f.read())==0:
                fetch_input_bool = True
            else:
                fetch_input_bool = False
    except:
        fetch_input_bool = True
    if fetch_input_bool:
        url = f"https://adventofcode.com/{year}/day/{day}/input"
        req = requests.get(url=url, cookies={cookie_token_list[0]:cookie_token_list[1]})
        with open(os.path.join(day_folder_name, 'input.txt'), 'w') as f:
            f.write(req.text)
        print(f'Input fetched into file: Day {day_folder_name}/input.txt')


if __name__=='__main__':
    import os
    import requests
    import sys
    import shutil
    fmt_info = "'Input should be: year day, e.g.: 2026 01'"
    if len(sys.argv) == 3:
        try:
            year = int(sys.argv[1])
            day = int(sys.argv[2])
            os.chdir(os.path.dirname(__file__))
            try:
                with open('token.txt') as f:
                    cookie_token_list = f.read().split('=')
            except:
                print('Something went wrong when reading token.txt :(')        
            fetch_function(year, day)
        except:
            print(fmt_info)
    else:
        print(fmt_info)