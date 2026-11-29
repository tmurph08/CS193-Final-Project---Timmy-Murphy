# West Ham Web Scraper

This is a web scraper for my favorite soccer team, West Ham United, that gathers statistics for each player and saves them

## The Problem

I want to have a convenient place to analyze the statistics of the soccer players from my favorite soccer team (West Ham United). I could look up the stats and save them to a spreadsheet myself, but that would be time-consuming, and when the stats get updated, I would have to redo the entire process again.

## How It Works

The program creates a class to store player info, then sends out two different web scrapers, which each have different purposes, to scrape data from the West Ham website (whufc.com). The scrapers then send back the data to the program to be stored in the Player class, which is then written to a file in .tsv format. The file can then be copied and pasted into google sheets for easy data analysis. Some data analysis is already done in the program, and the results are printed to the terminal.

![System diagram]([docs/SystemDiagram.png])

## Tech Stack

- **Language:** Python
- **Libraries:** BeautifulSoup, Selenium, NumPy
- **External tools:** Google sheets (for data analysis)

## Setup

Step-by-step: how does someone who just cloned your repo get it
running?

```bash
git clone https://github.com/tmurph08/CS193-Final-Project---Timmy-Murphy
cd CS193-Final-Project---Timmy-Murphy
py pip install requests
py pip install beautifulsoup4
py pip install selenium
py pip install numpy
```

## Usage

```bash
cd CS193-Final-Project---Timmy-Murphy
py "Timothy Murphy - CS193 Final Project.py"
```
To view contents of WestHamData.txt:
```bash
cat WestHamData.txt
```
Output (as of 11/28/2026)
```bash
CS193-Final-Project---Timmy-Murphy> py "Timothy Murphy - CS193 Final Project.py"

Mads Hermansen scraped
Alphonse Areola scraped
Finlay Herrick scraped
Kyle Walker-Peters scraped
Maximilian Kilman scraped
Morato scraped
Konstantinos Mavropanos scraped
Adama Boiro scraped
Ollie Scarles scraped
Joël Veltman scraped
Airidas Golambeckis scraped
Ezra Mayers scraped
Edson ​Álvarez scraped
Arne Engels scraped
Divine Mukasa scraped
Mohamadou Kanté scraped
Keiber Lamadrid scraped
Soungoutou Magassa scraped
Tomáš Souček scraped
Lewis Orford scraped
Joël Piroe scraped
Manor Solomon scraped
Taty Castellanos scraped
Pablo scraped
Jarrod Bowen scraped
Maxwel ​⁠Cornet scraped
Edvin Austbø scraped
Joshua Ajala scraped

Done scraping

Done writing

Players with 90 minutes played per game: ['Mads Hermansen' 'Finlay Herrick' 'Maximilian Kilman']
['Konstantinos Mavropanos' 'Jarrod Bowen'] - 7.0 goals
['Jarrod Bowen'] - 7.0 assists
['Tomáš Souček'] - 87.66666666666666 minutes per goal (on average)

CS193-Final-Project---Timmy-Murphy> cat WestHamData.txt
Name    Position        Number  Nationality     Games Played    Goals   Assists
Mads Hermansen  Goalkeeper      1       Denmark 16      0       0
Alphonse Areola Goalkeeper      23      France  0       0       0
Finlay Herrick  Goalkeeper      49      England 2       0       0
Kyle Walker-Peters      Defender        2       England 11      1       2
Maximilian Kilman       Defender        3       England 16      2       0
Morato  Defender        5       Brazil  12      0       1
Konstantinos Mavropanos Defender        15      Greece  16      7       0
Adama Boiro     Defender        18      Senegal 1       0       0
Ollie Scarles   Defender        30      England 10      0       0
JoÃ«l Veltman   Defender        34      Netherlands     14      0       1
Airidas Golambeckis     Defender        58      England 3       0       0
Ezra Mayers     Defender        63      England 4       0       0
Edson Ãlvarez   Midfielder      4       Mexico  3       0       0
Arne Engels     Midfielder      7       Belgium 17      1       4
Divine Mukasa   Midfielder      14      England 16      4       1
Mohamadou Kante        Midfielder      17      France  16      3       2
Keiber Lamadrid Midfielder      21      Venezuela       1       0       0
Soungoutou Magassa      Midfielder      27      France  4       0       0
Tomas SouÄek  Midfielder      28      Czechia 10      3       0
Lewis Orford    Midfielder      61      England 9       0       0
Joel Piroe     Forward 9       Netherlands     17      4       2
Manor Solomon   Forward 10      Israel  17      2       2
Taty Castellanos        Forward 11      Argentina       17      1       4
Pablo   Forward 19      Portugal        10      1       1
Jarrod Bowen    Forward 20      England 18      7       7
Maxwel Cornet Forward 22      Cote dIvoire  0       0       0
Edvin Austbo   Forward 35      Norway  14      2       2
Joshua Ajala    Forward 66      None found      1       0       0
```

## Roadmap

- [x] Scrapes West Ham player websites and saves data
- [x] Uploads data to a file
- [ ] One-page website for summary stats
- [ ] Program works for more teams, not just West Ham
- [x] Statistical analysis in Python, not Google Sheets

## Demo
[Video Walkthrough](https://youtu.be/ejCpHOV_M-c)

## Author

Timmy Murphy, [GitHub](https://github.com/tmurph08)
