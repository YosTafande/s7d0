import sys
import requests

args = sys.argv
default = 0

# Main Helper functions
def make_request(model , prompt):
    return prompt

def lts(lists):
    return " ".join(lists)


# App LooP
try :
    if "--ask" == args[1]:
        print(make_request(default , lts(args[2:])))
    elif "--help" == args[1]:
        print("""
        s7d0 V0
        no working commands yet
        """)
    else :
        print(make_request(default , lts(args[1:])))
except:
    print("You Forgot The Command or Prompt")
