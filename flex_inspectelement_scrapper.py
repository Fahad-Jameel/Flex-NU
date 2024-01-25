import requests
from bs4 import BeautifulSoup
import utils.transport
import utils.session
url="https://flexstudent.nu.edu.pk/Login"
r = requests.get(url)
htmlContent = r.content
soup = BeautifulSoup(htmlContent, 'html.parser')

print(soup)



