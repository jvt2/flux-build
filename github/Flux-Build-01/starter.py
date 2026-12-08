import json,urllib.request
def decide(case):
    # Replace with local inference and policy checks. No decisions are posted here.
    return {'action':'escalate','reason':'Starter only. Review required.'}
if __name__=='__main__':
    for i in range(20):
        with urllib.request.urlopen(f'http://127.0.0.1:8048/cases/D{i:03}') as response:
            case=json.load(response)
        print(case['id'],decide(case))
