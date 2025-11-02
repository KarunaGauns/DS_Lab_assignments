import datetime
currentDateTime=datetime.datetime.now()
print(currentDateTime)


monthName={
    '01':'January',
    '02':'February',
    '03':'March',
    '04':'April',
    '05':'May',
    '06':'June',
    '07':'July',
    '08':'August',
    '09':'September',
    '10':'October',
    '11':'November',
    '12':'December'
}

def getMonthName(datetime):
    datetime_str=str(datetime)
    print("-",datetime_str)
    month=datetime_str.split('_')
    month=month(1)
    print('-',month)
    return monthName(month)
print(getMonthName(currentDateTime))

def getDate(dt):
    month=getMonthName(dt)
    date=(str(dt).split('')[0]).split('-')[2]
    datesuffix="th"
    if int(int(date)/10)!=1:
        if int(date)%10==1:
            datesuffix='st'
        elif int(date)%10==2:
            datesuffix='nd'
        elif int(date)%10==3:
            datesuffix='rd'
    return(date+datesuffix+""+month)
print(getDate(currentDateTime))


   