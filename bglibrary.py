# Version 1.2
import time
import random
import matplotlib.pyplot as plt

_display_enabled = False
_fig = None
_ax = None
_bars = None

def enable_display():
    global _display_enabled, _fig, _ax, _bars
    _display_enabled = True
    plt.ion()
    _fig, _ax = plt.subplots()
    _ax.set_ylabel('Values')
    _ax.set_title('Sorting')
    _bars = None

def disable_display():
    global _display_enabled
    _display_enabled = False
    plt.close('all')

def createrandomintlist(length, min, max):
    randomlist = []
    starttime = time.time()
    for i in range(length):
        randomlist.append(random.randint(min, max))
    endtime = time.time()
    duration = endtime - starttime
    print("Creation took", duration)
    return randomlist

def createrandomfloatlist(length, min, max, roundvalue):
    randomlist = []
    starttime = time.time()
    for i in range(length):
        randomlist.append(round(random.uniform(min, max), roundvalue))
    endtime = time.time()
    duration = endtime - starttime
    print("Creation took", duration)
    return randomlist

def bubblesort(unsortedlist, displayed=False):
    starttime = time.time()
    totalframes = 0
    if displayed:
        enable_display()
    for i in range(len(unsortedlist)):
        swapped = False
        if displayed:
                displayvalues(unsortedlist)
                totalframes += 1
        for n in range(0, len(unsortedlist) - i - 1):
            if unsortedlist[n] > unsortedlist[n + 1]:
                unsortedlist[n], unsortedlist[n + 1] = unsortedlist[n + 1], unsortedlist[n]
                swapped = True
        if not swapped:
            break
    if displayed:
        disable_display()
    sortedlist = unsortedlist
    endtime = time.time()
    duration = endtime - starttime
    print("Sort took", duration)
    print ("Total frames", totalframes)
    return sortedlist

def linearsearch(list, searchterm):
    found = False
    starttime = time.time()
    for i in range(len(list)):
        if searchterm == list[i] and not found:
            print("Found")
            found = True
            location = i + 1
            endtime = time.time()
            duration = endtime - starttime
            print("Search took", duration)
            return location - 1
        elif i == len(list) - 1 and not found:
            endtime = time.time()
            duration = endtime - starttime
            print("Search took", duration)
            return "Not Found"

def findifodd(number):
    result = number % 2
    if result == 1:
        return False
    else:
        return True

def displayvalues(x):
    starttime = time.time()
    global _bars
    if not _display_enabled:
        return
    x_values = range(len(x))
    if _bars is None:
        _bars = _ax.bar(x_values, x)
    else:
        for bar, height in zip(_bars, x):
            bar.set_height(height)
    plt.draw()
    plt.pause(0.0001)
    endtime = time.time()
    print ("Frame took", endtime - starttime, " to render")

def flip():
    toss = random.randint(1, 2)
    if toss == 1:
        return "Heads"
    else:
        return "Tails"

def chainchecker(inputlist):
    starttime = time.time()
    chain = 1
    longest = 0
    for i in range(len(inputlist) - 1):
        if inputlist[i] == inputlist[i + 1]:
            chain = chain + 1
        else:
            if chain > longest:
                longest = chain
                value = inputlist[chain]
            chain = 1
    endtime = time.time()
    print ("Took", endtime - starttime, " to check chain")
    return longest, value

def createsequentiallist(start, count):
    starttime = time.time()
    list = []
    for i in range (count-1):
        list.append(i + start)
    endtime = time.time()
    print ("Took", endtime - starttime, " to create list")
    return list

def binarysearch(list, searchterm):
    low = 0
    high = len(list) - 1
    starttime = time.time()
    while low <= high:
        mid = (low + high) // 2
        check = list[mid]

        if check == searchterm:
            endtime = time.time()
            print ("Took", endtime - starttime, " to find")
            return mid
        elif check < searchterm:
            low = mid + 1
        else:
            high = mid - 1
    endtime = time.time()
    print ("Took", endtime - starttime, " to find")
    return -1

def stringtoint(list):
    letters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
    newlist = []
    starttime = time.time()
    for i in range(len(list)):
        totalvalue = 0
        for x in range(len(list[i])):
            word = list[i]
            for y in range(len(letters)):
                if letters[y] == word[x]:
                    totalvalue = totalvalue + y + 1
                    break
        newlist.append(totalvalue)
    endtime = time.time()
    print ("Took", endtime - starttime, " to create values")
    return newlist

def stringsort(list):
    intlist = stringtoint(list)
    starttime = time.time()
    sortedlist = bubblesort(intlist.copy(), False)
    newpositions = [0] * len(list)
    for x in range(len(list)):
        for y in range(len(sortedlist)):
            if intlist[x] == sortedlist[y]:
                newpositions[x] = y
                break
    endtime = time.time()
    print("Took", endtime - starttime, "to sort, and generate index")
    return sortedlist, newpositions

def randomiselist(list, displayed = False):
    if displayed:
        enable_display()
    for i in range(len(list)):
        x = random.randint(1, len(list) - 1)
        temp1 = list[i]
        temp2 = list[x]
        list[i] = temp2
        list[x] = temp1
        if displayed:
            displayvalues(list)
    if displayed:
        disable_display()
    return list

def reverselist(list):
    for i in range(len(list) - 1):
        temp1 = list[i]
        temp2location = i - len(list)
        temp2 = list[temp2location]
        list[i] = temp2
        list[temp2location] = temp1
        return list

def insertionsort(unsortedlist, displayed=False):
    starttime = time.time()
    totalframes = 0
    if displayed:
        enable_display()
    for i in range(1, len(unsortedlist)):
        key = unsortedlist[i]
        j = i - 1
        while j >= 0 and key < unsortedlist[j]:
            unsortedlist[j + 1] = unsortedlist[j]
            j -= 1
        unsortedlist[j + 1] = key
        if displayed:
            displayvalues(unsortedlist)
            totalframes += 1
    if displayed:
        disable_display()
    sortedlist = unsortedlist
    endtime = time.time()
    duration = endtime - starttime
    print("Sort took", duration)
    print("Total frames", totalframes)
    return sortedlist