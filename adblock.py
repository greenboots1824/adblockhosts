#!/usr/bin/env python3
from pathlib import Path

import os
import platform
import time
import argparse
import json
import requests
import sys

def checkCache(filepath):
    # Note that the number below is in MINUTES
    # Feel free to modify it!
    timeExpire = 15

    TTL = timeExpire * 60

    ctimeFile = os.path.getctime(filepath)
    actualTime = time.time()

    calcResult = actualTime - ctimeFile 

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

def getEtc():
    try:
        systemHost = platform.system()

        match systemHost:
            case 'Windows':
                etcPath = Path(f'{os.environ['SYSTEMROOT']}/System32/Drivers/etc')
            case 'Linux':
                etcPath = Path('/etc')
            case _: # Unknown
                print("[modifyHosts] unknown OS")
                sys.exit(1)

        return etcPath
 
    except Exception as error:
        print("[modifyHosts] An error occurred:", error)
        sys.exit(1)

def fetchSource(listSources):
    tempFolder = Path(__file__).resolve().parent
    tempFile = (tempFolder / "cacheFileAdBlocker.txt")

    # Be sure that the cache is cleaned
    Path.unlink(missing_ok=True)

    try:
        for source in listSources:
            response = requests.get(source)
            response.raise_for_status()

            if response.status == 200:
                with open(tempFile, 'a') as file:
                    file.write(response.text + '\n')

    except Exception as error:
        print("[fetchSource] An error occurred:", error)
        sys.exit(1)

def main():
    optionArgs = parseArgs()

    etcPath = getEtc()

if __name__ == "__main__":
    main()
