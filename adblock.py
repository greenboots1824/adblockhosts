#!/usr/bin/env python3
import os
import time
import argparse

def calcTime(filepath):
    # TTL = Time To Live

    ctimeFile = os.path.getctime(filepath)
    actualTime = time.time()

    return ctimeFile - actualTime

def parseArgs():
    parser = argparse.ArgumentParser()

    parser.add_argument('-a')
    parser.add_argument('-d')
    parser.add_argument('-u')

    return parser.parse_args()

def main():
    parseArgs()

if __name__ == "__main__":
    main()
