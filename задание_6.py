team_one, team_two = map(int, input().split(":"))

if team_one > team_two:
    print(1)
elif team_one < team_two:
    print(2)
elif team_one == team_two:
    print(0)