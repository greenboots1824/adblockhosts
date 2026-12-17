#!/usr/bin/env python3
import os
import time

def calcTime(filepath):
    ctimeFile = os.path.getctime(filepath)
    actualTime = time.time()

    return ctimeFile - actualTime

def main():
    pass

if __name__ == "__main__":
    main()
