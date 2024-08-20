#!/usr/bin/env python3

import csv

with open('registry.csv') as csvDataFile:
    csvReader = csv.reader(csvDataFile)
    print("### OpenHPC Users")
    print("")
    print("Are you using elements of OpenHPC and would you like to see your site/organization listed on this page? If so, a self-registration form is available [here](https://drive.google.com/open?id=1KvFM5DONJigVhOlmDpafNTDDRNTYVdolaYYzfrHkOWI).")
    print("")
    print("***")
    print("")
    print("| Date | Site/Organization | Type | Location | OS | # of Nodes |")
    print("| ---:  | --- | :---: | :---: | :---: | :---: |")
    next(csvReader,None)
    bd='**<sub>'
    ed='</sub>**'
    for row in csvReader:
#        print(row[0],'|',row[1],'|',row[2],'|',row[4],'|',row[5],'|',row[6],'|')
##        print('<tr>')
##        print('   <td>',row[0],'</td>')
##        print('   <td style="text-align:left">',row[1],'</td>')
##        print('   <td>',row[2],'</td>')
##        print('   <td>',row[4],'</td>')
##        print('   <td>',row[5],'</td>')
##        print('   <td>',row[6],'</td>')
##        print('</tr>')
        print(bd,row[0].split(' ')[0],ed,'|',bd,row[1],ed,'|',bd,row[5],ed,'|',bd,row[6],ed,'|',bd,row[2],ed,'|',bd,row[7],ed,'|')


        
