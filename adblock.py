#!/usr/bin/env python3
import os
import time
import argparse

def calcTime(filepath):
    # Formula:
    # x * 60
    # X is the time in minutes

    timeExpire = 15
    TTL = timeExpire * 60 # By default, TTL is 15 minutes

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

    parser.add_argument('-a')
    parser.add_argument('-d')
    parser.add_argument('-u')

    return parser.parse_args()

def main():
    pass

if __name__ == "__main__":
    main()
