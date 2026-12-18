#!/usr/bin/env python3
import os
import time
import argparse

def calcTime(filepath):
    # TTL = Time To Live
    
    # Formula:
    # x * 60
    # X is the time in minutes

    TTL = 15 * 60 # By default, TTL is 15 minutes

    ctimeFile = os.path.getctime(filepath)
    actualTime = time.time()

    calcResult = actualTime - ctimeFile 

    print(f"TTL: {TTL}\ncalcResult: {calcResult}")

    if calcResult > TTL:
        return True
    else:
        return False

#def parseArgs():
#    parser = argparse.ArgumentParser()
#
#    parser.add_argument('-a')
#    parser.add_argument('-d')
#    parser.add_argument('-u')
#
#    return parser.parse_args()

def main():
    #parseArgs()

    import sys

    checkCache = calcTime(sys.argv[1])

    print(checkCache)

if __name__ == "__main__":
    main()
