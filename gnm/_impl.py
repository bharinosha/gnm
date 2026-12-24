import sys
def main():
    print("gnm ready — use: python -m gnm --help")
    if sys.argv[1:]: print("args:", " ".join(sys.argv[1:]))
