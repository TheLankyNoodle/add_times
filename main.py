#!/usr/bin/env python3
import sys

def calc_time(hours, minutes, seconds):
    time = hours
    time += minutes * (1/60)
    time += seconds * (1/60/60)
    return time

def parse_input(string):
    components = string.split(':')
    for i in range(len(components)):
        components[i] = int(components[i])

    if len(components) == 1:
        #assume only minutes exist
        return (0, components[0], 0)
    elif len(components) == 2:
        #assume hours and minutes
        return (components[0], components[1], 0)
    elif len(components) == 3:
        #hours, minutes, seconds
        return (components[0], components[1], components[2])
    else:
        raise Exception(f"Something has gone wrong while trying to parse {string}")

def main():
    current_total_hours = 0.0

    for i in sys.argv[1:]:
        hours, minutes, seconds = parse_input(i)
        current_total_hours += calc_time(hours, minutes, seconds)
    print(current_total_hours)
    return current_total_hours

main()

