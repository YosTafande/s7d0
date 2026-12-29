import sys
import requests

args = sys.argv
default = 0

# Main function Helpers
def make_request(model , prompt):
    return prompt

def lts(lists):
    return " ".join(lists)


# App LooP
try :
    if "--ask" == args[1]:
        print(make_request(default , lts(args[2:])))
    else :
        print("Unknown Command")
except:
    print("You Forgot The Command and Prompt")

# currently i'm testing outputs no features yet trying to use simple libs