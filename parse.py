#!/usr/bin/env python3

import csv
import datetime
import sys

FORM = ('https://drive.google.com/open?'
        'id=1KvFM5DONJigVhOlmDpafNTDDRNTYVdolaYYzfrHkOWI')

# The form exports its answers in the order its questions are currently
# arranged in, and that order has changed before, so address the columns by
# name instead of by position.
DATE = 'Timestamp'
NAME = 'Name of Site/Organization'
TYPE = 'Site Classification'
PLACE = 'Site Location'
OS = 'What OS distribution are you using?'
NODES = 'System Size (total # of nodes)'
MAIL = 'Email address of contact person'

# Submissions that describe no OpenHPC installation, each given by the date it
# was submitted on and the name it was submitted under.
BOGUS = {
    ('2022/07/18', 'Adama Science and Technology University'),
    ('2023/12/24', 'University of Tehran'),
    ('2025/08/02', 'Regimen'),
    ('2026/02/28', 'Vin'),
    ('2026/09/14', 'a1gHT - CYCeSaSeSyCiZyZeSyESyC'),
}

# "FAST National University Faisalabad Campus" answered the node count question
# with the name of a city, so its "# of Nodes" cell stays empty.
UNANSWERED_SIZE = {
    ('2025/11/04', 'FAST National University Faisalabad Campus'),
}


def day(timestamp):
    # Some rows carry a time of day after the date, others do not.
    return datetime.datetime.strptime(
        timestamp.split(' ')[0], '%m/%d/%Y').strftime('%Y/%m/%d')


def cell(text):
    return '**<sub> ' + ' '.join(text.split()) + ' </sub>**'


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'registry.csv'
    with open(path, encoding='utf-8') as responses:
        rows = list(csv.DictReader(responses))

    print('### OpenHPC Users')
    print()
    print('Are you using elements of OpenHPC and would you like to see your '
          'site/organization listed on this page? If so, a self-registration '
          'form is available [here](%s).' % FORM)
    print()
    print('***')
    print()
    print('| Date | Site/Organization | Type | Location | OS | # of Nodes |')
    print('| ---:  | --- | :---: | :---: | :---: | :---: |')

    registered = set()
    for row in sorted(rows, key=lambda entry: day(entry[DATE])):
        listed = (day(row[DATE]), row[NAME].strip())
        if listed in BOGUS:
            continue

        # A site that registers a second cluster states a different node count
        # for it, so a repeated count from the same address is the same system
        # entered twice. A submission without an address cannot be compared
        # this way and is always listed.
        contact = (row[MAIL].strip().lower(), row[NODES].strip().lower())
        if contact[0]:
            if contact in registered:
                continue
            registered.add(contact)

        nodes = '' if listed in UNANSWERED_SIZE else row[NODES]
        print(' | '.join([cell(listed[0]), cell(row[NAME]), cell(row[TYPE]),
                          cell(row[PLACE]), cell(row[OS]),
                          cell(nodes)]) + ' |')


if __name__ == '__main__':
    main()
