import datetime

time_sample = datetime.time(13,20,1,20)
print(time_sample.hour, time_sample.minute, time_sample.second, time_sample.microsecond)
print(time_sample)
today = datetime.date.today()
print(today, today.year, today.month, today.day)
print(today.ctime())

from datetime import datetime

ctime = datetime.now()
print(ctime)
ctime = ctime.replace(year=2001)
print(ctime)

from datetime import date

date1 = date(2024,11,22)
date2 = date(2020,9,10)
print(type(date1))
result = date1 - date2
print(type(result))
print(result.days)
datetime1 = datetime(2024,11,22,22,5)
datetime2 = datetime(2023,11,22,22,5)
diff = datetime1 - datetime2
print(diff, diff.seconds, diff.total_seconds())
