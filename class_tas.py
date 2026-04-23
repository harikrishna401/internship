##import csv
###writing to csv
##data =[['name','age'],
##      ['aliced','25'],
##      ['bob','30']]
##
##with open ('output.csv',mode='w',newline='') as f:
##      csv_write =csv.writer(f)
##      for row in data:
##       csv_write.writerow(row)

with open ('output.csv',mode='r')as f:
      csv_write =csv.reader(f)
      for row in csv_reader:
       print(row)
