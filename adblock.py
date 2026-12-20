#!/usr/bin/env python3
from pathlib import Path

import os
import platform
import time
import argparse
import json
import urllib.request
import sys
import hashlib

baseDir = Path(__file__).resolve().parent

# FetchSource variables
tempFolder = baseDir # The cache path is the same of the program :^
tempFile = (tempFolder / "cacheFileAdBlocker.txt")

def checkCache(filepath):
    # Note that the number below is in MINUTES
    # Feel free to modify it!
    timeExpire = 15
    TTL = timeExpire * 60

    try:
        ctimeFile = os.path.getctime(filepath)
        actualTime = time.time()

        calcResult = actualTime - ctimeFile 

        if calcResult > TTL:
            return True
        else:
            return False

    except FileNotFoundError:
        return None

def parseArgs():
    parser = argparse.ArgumentParser()
    optionSelect = parser.add_mutually_exclusive_group(required=True)

    optionSelect.add_argument('-a', '--activate',
                              action='store_true')
    optionSelect.add_argument('-d', '--deactivate',
                              action='store_true')
    optionSelect.add_argument('-u', '--update',
                              action='store_true')
    optionSelect.add_argument('-c', '--clean',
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
    cacheStatus = checkCache(tempFile)
    sourcesTotal = len(listSources)

    if cacheStatus is True:
        print("[*] Cleaning the old cache...", end='')
        tempFile.unlink(missing_ok=True) # Be sure the cache is cleaned
        print("OK!")
    elif cacheStatus is None:
        print("[!] The cache file wasn't found...")
        print("[*] Creating a new cache file...")
    else:
        print("[*] Cache will be used!")
        return None

    try:
        for num, source in enumerate(listSources, start=1):
            print(f"[*] Fetching {num}/{sourcesTotal}...", end='')
            with urllib.request.urlopen(source) as response:
                statusCode = response.status

                match statusCode:
                    case 200:
                        contentUrl = response.read().decode('utf-8')

                        with open(tempFile, 'a', encoding='utf-8') as file:
                            file.write(contentUrl + '\n')

                        print("OK!")
                    case _:
                        print("ERROR!")
                        print("[fetchSource] it wasn't possible fetch the source:", statusCode)
                        print("Fetching the next...")

                        continue

    except Exception as error:
        print("[fetchSource] An error occurred:", error)
        sys.exit(1) 

def getUrlList():
    fileName = 'mirrors.json' # Default name
    fileSources = (baseDir / fileName)

    try:
        print(f"[*] Opening {fileSources.name}...")
        with open(fileSources, 'r') as file:
            print("[*] Getting the URLs...", end='')
            dataJson = list(set(json.load(file)['hosts']))
            print("OK!")

        if not dataJson:
            print("[E] It doesn't has any mirror")
            sys.exit(1)

        return dataJson
    except Exception as error:
        print("An error occurred at getUrlList:", error)
        sys.exit(1)

def getHash(filePath):
    try:
        with open(filePath, 'rb') as file:
            digest = hashlib.file_digest(file, "sha256")

        return digest.hexdigest()
    except Exception as error:
        print("[getHash] An error occurred:", error)
        sys.exit(1)

def main():
    optArgs = parseArgs()
    etcPath = getEtc()

    hostsFile = etcPath / 'hosts'
    hostsTemp = etcPath / 'hosts.backup'

    if optArgs.activate:
        pass
    elif optArgs.deactivate:
        pass
    elif optArgs.update:
        pass
    elif optArgs.clean:
        if tempFile.exists():
            print("[*] Cleaning the cache...", end='')
            tempFile.unlink(missing_ok=True)
            print("OK!")
        else:
            print("[!] The cache file doesn't exists")

if __name__ == "__main__":
    main()
