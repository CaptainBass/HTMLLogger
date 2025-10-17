import requests
from bs4 import BeautifulSoup
import time
import logging

iSecToUpdate = 60 #one second to fetch data again
strURL = "http://10.0.0.103/"
strDivID = "totalHashRate" #Enter value of div which should be fetched from html side
strMsg = "Total Hashrate: " #message to log with value

logging.basicConfig(level=logging.INFO, filename="HTTPDiv.log", format='%(asctime)s %(message)s')

if __name__ == '__main__' :

    iCountToBreak = 5

    while 1:
        r = requests.get(strURL)
        soup = BeautifulSoup(r.text, "html.parser")
        soup_div = soup.find("div", id=strDivID)

        if soup_div: #not empty objects -> True
            divText= soup_div.get_text(strip=True)
            print(strMsg + divText)
            logging.info(strMsg + divText)
        else:
            print("Element nicht gefunden!")
            iCountToBreak -= 1
            if iCountToBreak == 0: break
        time.sleep(iSecToUpdate)