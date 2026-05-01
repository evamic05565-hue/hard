#the import is a function use for date
import datetime
#help to give intruction to all for the date
mic = datetime.date.today()
print(mic)
#make you input day seperate idividual
print(mic.day)
print(mic.year)
print(mic.month)

#the STRFTIME that can help specialize our date into any form
#import datetime
## STRFTIMEis a string from time and the % input day etc.
#print(eric.strftime("%d %b ,%y"))

import datetime

user_Input = input("Please enter your birthday")
birthday = datetime.datetime.strptime(user_Input,"%y/%d/%m")
print(birthday)