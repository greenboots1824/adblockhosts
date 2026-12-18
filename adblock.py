#!/usr/bin/env python3
import os
import time
import argparse

def checkCache(filepath):
    # Note that the number below is in MINUTES
    # Feel free to modify it!
    timeExpire = 15

    TTL = timeExpire * 60

    ctimeFile = os.path.getctime(filepath)
    actualTime = time.time()

    calcResult = actualTime - ctimeFile 

    print(f"TTL: {TTL}\ncalcResult: {calcResult}")

    if calcResult > TTL:
        return True
    else:
        return False

def parseArgs():
    parser = argparse.ArgumentParser()

    optionSelect = parser.add_mutually_exclusive_group(required=True)

    optionSelect.add_argument('-a', '--activate',
                              action='store_true')

    optionSelect.add_argument('-d', '--deactivate',
                              action='store_true')

    optionSelect.add_argument('-u', '--update',
                              action='store_true')

    return parser.parse_args()

def main():
    parseArgs()

if __name__ == "__main__":
    main()
