import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
options = webdriver.ChromeOptions()
options.add_argument("--headless")   # Scraping happens behind the scenes (not shown going through each website)
options.add_argument("--window-size=1920,1080")   # Web scraper uses this window size
driver = webdriver.Chrome(options)
import numpy as np

squad = []   # Squad to be printed to file

class Player:   # Player class!
    def __init__(self, name, pos, num, signed, height, born, nation, gp, mp, goals, assists):
        self.name = name   # Name
        self.pos = pos   # Position
        self.num = int(num)   # Jersey number
        self.signed = signed   # Date signed
        try:
            height = height[0:3]   # Cuts off "cm" from height
            self.height = int (height)   # Height (cm)
        except:
            self.height = 0   # Sets default height to 0 cm
        self.born = born   # Date of birth
        self.nation = nation   # Nationality
        self.gp = int(gp)   # Number of games played (this season)
        try:
            self.mp = int(mp)   # Minutes played
        except:
            iComma = mp.index(",")
            self.mp = int(mp[:iComma] + mp[iComma + 1:])   # if there is a comma in the number, delete the comma
        self.assists = int(assists)   # Number of assists (this season)
        self.goals = int(goals)   # Number of goals scored (this season)
        self.attributes = [self.name, self.pos, self.num, self.signed, self.height, self.born, self.nation, self.gp, self.mp, self.goals, self.assists]

    def __str__(self):   # toString returns name, position, and jersey number
        return f"Player: {self.name}\nPosition: {self.pos}\nNumber: {self.num}\n"

def scrape():   # Scrape websites for West Ham players and save data
    link = "https://www.whufc.com/en/teams/mens-team/mads-hermansen"   # Starting link
    scrape = requests.get(link)   # Gets website
    currentNumber = ""   # Number of current player
    while currentNumber != "66":   # Scrapes until hitting the last player (not on loan, not a coach)
        soup = BeautifulSoup(scrape.content, "html.parser")   # Makes BeautifulSoup object
        mainInfo = soup.find("div", class_="profileHero_mainInfo__p4f3J")   # Finds summary info about a player
        number = mainInfo.find("div", "profileHero_playerNumber__O1Q2x").text   # Finds player number
        fNameLoc = mainInfo.find("div", class_="profileHero_firstName__xLp59")   # Finds location of player first name
        fName = ""
        if (fNameLoc != None):   # Formats player first name if they have one (accounts for players without first name)
            fName = fNameLoc.text + " "
        name = fName + mainInfo.find("div", class_="profileHero_lastName__vqwzU").text   # Sets up player name with first name and finds and adds last name
        position = mainInfo.find("span", class_="profileHero_position__S51lz").text   # Finds position
        sideInfo = soup.find_all("div", class_="v3-basicStat-module__tokens___rxHUI v3-basicStat__tokens v3-basicStat-module__basicStat___p3jGM v3-basicStat__basicStat")   # Finds location of side info
        dob = "None found"
        nation = "None found"
        height = "None found"
        signed = "None found"
        for info in sideInfo:
            if str(info).find("Date of Birth") != -1:
                dob = info.find("span", class_="v3-basicStat-module__information___PwbDG v3-basicStat__information").text   # Sets date of birth if found
            if str(info).find("Country of Birth") != -1:
                nation = info.find("span", class_="v3-basicStat-module__information___PwbDG v3-basicStat__information").text   # Sets nationality if found
            if str(info).find("Height") != -1:
                height = info.find("span", class_="v3-basicStat-module__information___PwbDG v3-basicStat__information").text   # Sets height if found
            if str(info).find("Date Signed") != -1:
                signed = info.find("span", class_="v3-basicStat-module__information___PwbDG v3-basicStat__information").text   # Sets date signed if found
        stats = [0, 0, 0, 0]   # Statistics to be scraped - [games played, minutes played, goals, assists]
        driver.get(link)
        driver.implicitly_wait(5)
        if name == "Mads Hermansen":
            driver.find_element(By.CSS_SELECTOR, ".onetrust-close-btn-handler.ot-close-icon.banner-close-button").click()   # Closes tab requesting cookies, which only happens for the first website
        try:
            toClick = driver.find_element(By.CSS_SELECTOR, '[title="Statistics"]')   # Checks for a "Statistics" tab on player website
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", toClick)   # Scrolls to Statistics button
            driver.find_element(By.CSS_SELECTOR, '[title="Statistics"]').click()   # Clicks Statistics button
            driver.implicitly_wait(5)
            driver.find_element(By.CSS_SELECTOR, ".v3-accordion-module__labelIcon___RYWYr.v3-accordion__labelIcon").click()   # Clicks "Key Stats" dropdown
            keyStatLabels = driver.find_elements(By.CLASS_NAME, "playerStatsRequest_statLabel__axl4L")   # Finds labels for stats
            keyStats = driver.find_elements(By.CLASS_NAME, "playerStatsRequest_statValue__9lv3l")   # Finds values for stats
            for stat in keyStatLabels[:]:
                if len(stat.text) == 0:
                    keyStatLabels.remove(stat)   # Removes stat label if empty
            for stat in keyStats[:]:
                if len(stat.text) == 0:
                    keyStats.remove(stat)   # Removes stat if empty
            for i in range(0, len(keyStatLabels)):
                if keyStatLabels[i].text == "Games Played":
                    stats[0] = keyStats[i].text   # If games played is found, apply to stats list
                if keyStatLabels[i].text == "Minutes Played":
                    stats[1] = keyStats[i].text   # If minutes played is found, apply to stats list
                if keyStatLabels[i].text == "Goals":
                    stats[2] = keyStats[i].text   # If goals is found, apply to stats list
                if keyStatLabels[i].text == "Assists":
                    stats[3] = keyStats[i].text   # If assists is found, apply to stats list
        except NoSuchElementException:
            pass   # If there is no stats tab, skip scraping for stats
        currentNumber = number   # Updates currentNumber to check which player scraper is on
        player = Player(name, position, number, signed, height, dob, nation, stats[0], stats[1], stats[2], stats[3])   # Makes new Player object with data
        squad.append(player)   # Adds player to squad
        print(name + " scraped")   # Gives update
        nextPlayer = soup.find("span", string="Next Player")   # Looks for "Next Player" prompt in corner of website
        parent = nextPlayer.parent
        parent2 = parent.parent
        linkEnd = parent2["href"]   # Finds link embedded in website html
        link = "https://www.whufc.com" + str(linkEnd)   # Formats link
        scrape = requests.get(link)   # Updates website needing to be scraped

def write():   # Write data to a file
    data = open("WestHamData.txt", "w", encoding="utf-8")   # Open "West Ham Data.txt" in write mode (creates file if needed)
    textToWrite = "Name\tPosition\tNumber\tNationality\tGames Played\tGoals\tAssists\n"   # Data to be written to the file
    data.write(textToWrite)   # Writes header on file
    for player in squad:
        textToWrite = (player.name + "\t" + player.pos + "\t" + str(player.num) + "\t" + player.nation + "\t" + str(player.gp) + "\t" + str(player.goals) + "\t" + str(player.assists) + "\n").replace("\u200b", "")   # Gathers data to be written about a player
        data.write(textToWrite)   # Writes data
    data.close()   # Closes writer

def analyze():   # Basic statistical analysis
    squadAsAnArray = []
    for i in range(0, len(squad)):
        row = []
        row.append(squad[i].name)
        row.append(squad[i].gp)
        row.append(squad[i].mp)
        row.append(squad[i].goals)
        row.append(squad[i].assists)
        squadAsAnArray.append(row)   # Makes player name and stats into a new array
    initialSquadArray = np.array(squadAsAnArray)   # Makes numpy array with relevant data
    gamesPlayed = initialSquadArray[:,1].astype(float)   # Makes numpy array with games played to float
    minutesPlayed = initialSquadArray[:,2].astype(float)   # Makes numpy array with minutes played to float
    minsPerGame = np.divide(minutesPlayed, gamesPlayed, out=np.zeros_like(minutesPlayed), where=gamesPlayed != 0)   # Makes numpy array with minutes per game if players have played at least 1 game
    squadArray = np.column_stack((initialSquadArray, minsPerGame))   # Makes new array with minutes per game column
    fullGamesOnly = squadArray[np.isclose(squadArray[:,5].astype(float), 90)]   # Finds players with only full games played
    goals = initialSquadArray[:,3].astype(float)   # Makes numpy array with goals as float
    assists = initialSquadArray[:,4].astype(float)   # Makes numpy array with assists as float
    topGoals = np.max(goals)   # Finds max goals scored
    topAssists = np.max(assists)   # Finds max assists
    topScorer = squadArray[goals == topGoals]   # Finds player(s) with most goals scored
    topAssister = squadArray[assists == topAssists]   # Finds player(s) with most assists
    anyTimePlayed = squadArray[squadArray[:,2].astype(float) > 0]   # Makes numpy array of players with at least 1 minute played
    goalsPerMin = anyTimePlayed[:,3].astype(float) / anyTimePlayed[:,2].astype(float)   # Makes numpy array for goals per minute
    maxRatio = np.max(goalsPerMin)   # Finds max goals per minute ratio
    anyTimePlayedWithRatio = np.column_stack((anyTimePlayed, goalsPerMin))   # Adds ratio to numpy array
    bestRatio = anyTimePlayedWithRatio[np.isclose(anyTimePlayedWithRatio[:,6].astype(float), maxRatio)]   # Finds player(s) with best minutes to goals ratio
    print("Players with 90 minutes played per game:", fullGamesOnly[:,0])
    print(f"{topScorer[:,0]} - {topGoals} goals")
    print(f"{topAssister[:,0]} - {topAssists} assists")
    print(f"{bestRatio[:,0]} - {1/maxRatio} minutes per goal (on average)")

def main():
    print()
    scrape()
    driver.quit()   # Closes web driver
    print("\nDone scraping")
    try:
        write()
        print("\nDone writing\n")
    except:
        pass   # Skips writing to a file when certain characters cause problems when written to a file
    analyze()
    print()

if __name__ == "__main__":
    main()
