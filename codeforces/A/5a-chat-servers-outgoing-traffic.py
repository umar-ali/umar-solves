import sys

def solve(commands:list[str]) -> int:
    curr_members = set()
    total_traffic = 0

    for c in commands:
        if c.startswith("+"):
            curr_members.add(c.lstrip('+'))
        elif c.startswith('-'):
            curr_members.remove(c.lstrip('-'))
        elif c.find(':') > 0 and c.find(':') < len(c):
            msg = c[c.find(':')+1:]
            total_traffic += (len(curr_members) * len(msg))
        print(curr_members, total_traffic)
    return total_traffic





if __name__ == "__main__":
    #commands = sys.stdin.read().splitlines()
    n = int(input())
    commands = []
    while n > 0:
        commands.append(input())
        n -= 1
    print(solve(commands))

